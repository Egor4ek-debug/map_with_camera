import asyncio
import os
import subprocess

from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine

from app.celery_worker import celery
from app.core.logger import setup_logger
from app.db.db import DATABASE_URL
from app.models import Video
from app.storage.minio import s3_client

logger = setup_logger(__name__)


@celery.task
def process_video_task(video_id: str, s3_path: str):
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    loop.run_until_complete(_process(video_id, s3_path))
    loop.close()


async def _process(video_id: str, s3_path: str):
    engine = create_async_engine(DATABASE_URL, echo=True)
    async_session = async_sessionmaker(bind=engine, expire_on_commit=False)

    async with async_session() as session:
        try:
            video = await session.get(Video, video_id)
            if not video:
                logger.exception(f"Video {video_id} not found")
                return

            video.status = "processing"
            await session.commit()
            local_path = f"/tmp/{video_id}.mp4"

            s3_client.download_file(
                os.environ["MINIO_BUCKET_NAME"], s3_path, local_path
            )
            logger.info(f"✅ Видео загружено в : {local_path}")

            output_path = f"/tmp/{video_id}.jpg"
            generate_thumbnail(local_path, output_path)
            logger.info(f"✅ Превью загружено в : {output_path}")

            preview_s3_path = f"previews/{video_id}.jpg"

            s3_client.upload_file(
                output_path, os.environ["MINIO_BUCKET_NAME"], preview_s3_path
            )
            logger.info(f"✅ Превью загружено в S3: {preview_s3_path}")

            video.status = "done"
            video.preview_path = preview_s3_path
            await session.commit()

        except SQLAlchemyError as e:
            await session.rollback()
            if video:
                video.status = "error"
                await session.commit()
            logger.exception(f"DB error: {e}")
        except Exception as e:
            await session.rollback()
            if video:
                video.status = "error"
                await session.commit()
            logger.exception(f"❌ Unexpected error: {e}")
        finally:
            os.remove(local_path)
            os.remove(output_path)
            await engine.dispose()


def generate_thumbnail(video_path: str, output_path: str):
    try:
        subprocess.run(
            [
                "ffmpeg",
                "-y",
                "-ss",
                "00:00:01",
                "-i",
                video_path,
                "-vframes:v",
                "1",
                "-q:v",
                "2",
                output_path,
            ],
            check=True,
        )
        logger.info(f"✅ Превью сохранено: {output_path}")
    except subprocess.CalledProcessError as e:
        logger.exception(f"FFmpeg failed: {e}")
