from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.db import get_session
from app.interfaces.camera import ICameraService
from app.repositories.camera import CameraRepository
from app.services.camera import CameraService


def get_camera_service(session: AsyncSession = Depends(get_session)) -> ICameraService:
    repo = CameraRepository(session=session)
    return CameraService(repo=repo)
