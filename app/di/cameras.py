from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.db import get_session
from app.interfaces.camera import ICameraService
from app.repositories.camera import CameraRepository
from app.services.camera import CameraService


def get_camera_repo(session: AsyncSession = Depends(get_session)) -> CameraRepository:
    return CameraRepository(session)


def get_camera_service(repo: CameraRepository = Depends(get_camera_repo)) -> ICameraService:
    return CameraService(repo)
