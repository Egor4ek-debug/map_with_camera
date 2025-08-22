from typing import List

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.interfaces.camera import ICameraRepository
from app.models import Camera
from app.schemas.camera import CameraFilter


class CameraRepository(ICameraRepository):
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_all_cameras_with_filters_from_db(
        self, filters: CameraFilter
    ) -> List[Camera]:

        stmt = select(Camera).options(selectinload(Camera.videos))

        if filters.model:
            stmt = stmt.where(Camera.model.ilike(f"%{filters.model}%"))
        if filters.camera_type:
            stmt = stmt.where(Camera.camera_type.ilike(f"%{filters.camera_type}%"))
        if filters.camera_class:
            stmt = stmt.where(Camera.camera_class.ilike(f"%{filters.camera_class}%"))
        if filters.camera_name:
            stmt = stmt.where(Camera.camera_name.ilike(f"%{filters.camera_name}%"))

        result = await self.session.execute(stmt)
        return list(result.scalars().all())
