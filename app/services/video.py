import uuid

from botocore.exceptions import ClientError
from fastapi import HTTPException, UploadFile

from app.interfaces.video import IVideoRepository, IVideoService
from app.models import User, Video
from app.schemas.geojson import GeoJSONFeature, GeoJSONFeatureCollection
from app.schemas.video import VideoFilterDTO
from app.storage.minio import MINIO_BUCKET_NAME, s3_client
from app.tasks.video import process_video_task


class VideoService(IVideoService):
    def __init__(self, video_repo: IVideoRepository):
        self.video_repo = video_repo

    async def upload_video(
        self, user: User, camera_id: uuid.UUID, file: UploadFile
    ) -> None:
        if not file.filename.endswith(".mp4"):
            raise HTTPException(400, detail="Only .mp4 files are allowed")

        unique_id = str(uuid.uuid4())
        s3_key = f"videos/{unique_id}.mp4"
        file_content = await file.read()

        try:
            s3_client.head_bucket(Bucket=MINIO_BUCKET_NAME)
        except ClientError:
            s3_client.create_bucket(Bucket=MINIO_BUCKET_NAME)

        s3_client.put_object(
            Bucket=MINIO_BUCKET_NAME,
            Key=s3_key,
            Body=file_content,
            ContentType="video/mp4",
        )

        video = Video(
            user_id=user.id,
            camera_id=camera_id,
            original_filename=file.filename,
            s3_path=s3_key,
        )
        await self.video_repo.create_video(video)

        process_video_task.delay(str(video.id), s3_key)

    async def list_videos(self, filters: VideoFilterDTO) -> list[Video]:
        return await self.video_repo.filter(filters)

    async def get_video_geojson(self) -> GeoJSONFeatureCollection:
        videos = await self.video_repo.get_videos_with_location()

        features = [
            GeoJSONFeature(
                type="Feature",
                geometry={
                    "type": "Point",
                    "coordinates": [video.longitude, video.latitude],
                },
                properties={"id": str(video.id), "preview_path": video.preview_path},
            )
            for video in videos
        ]
        return GeoJSONFeatureCollection(type="FeatureCollection", features=features)
