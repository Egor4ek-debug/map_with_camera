from typing import Sequence

from sqlalchemy import and_, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.interfaces.video import IVideoRepository
from app.models import Camera, Video
from app.schemas.geojson import VideoGeoData
from app.schemas.video import VideoFilterDTO


class VideoRepository(IVideoRepository):
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create_video(self, video: Video) -> None:
        self.session.add(video)
        await self.session.commit()

    async def filter(self, filters: VideoFilterDTO) -> list[Video]:
        stmt = select(Video)
        conditions = []

        if filters.user_id:
            conditions.append(Video.user_id == filters.user_id)
        if filters.camera_id:
            conditions.append(Video.camera_id == filters.camera_id)
        if filters.status:
            conditions.append(Video.status == filters.status)
        if filters.created_from:
            conditions.append(Video.created_at >= filters.created_from)
        if filters.created_to:
            conditions.append(Video.created_at <= filters.created_to)

        if conditions:
            stmt = stmt.where(and_(*conditions))

        result = await self.session.execute(stmt)
        return list(result.scalars().all())

    async def get_videos_with_location(self) -> Sequence[VideoGeoData]:
        stmt = select(
            Video.id,
            Video.preview_path,
            Camera.camera_latitude,
            Camera.camera_longitude,
        ).join(Camera, Video.camera_id == Camera.id)
        rows = (await self.session.execute(stmt)).all()

        return [
            VideoGeoData(
                id=row.id,
                preview_path=row.preview_path,
                latitude=row.camera_latitude,
                longitude=row.camera_longitude,
            )
            for row in rows
        ]
