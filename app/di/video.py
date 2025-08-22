from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.db import get_session
from app.interfaces.video import IVideoRepository, IVideoService
from app.repositories.video import VideoRepository
from app.services.video import VideoService


def get_video_repository(session: AsyncSession = Depends(get_session)) -> IVideoRepository:
    return VideoRepository(session=session)


def get_video_service(
        video_repo: IVideoRepository = Depends(get_video_repository),
) -> IVideoService:
    return VideoService(video_repo=video_repo)
