from uuid import UUID

from fastapi import APIRouter, Depends, File, UploadFile
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.db import get_session
from app.di.user import get_current_user
from app.di.video import get_video_service
from app.interfaces.video import IVideoService
from app.models import User
from app.repositories.video import VideoRepository
from app.schemas.geojson import GeoJSONFeatureCollection
from app.schemas.video import VideoFilterDTO
from app.services.video import VideoService

router = APIRouter(tags=["Video"])


@router.post("/upload_video")
async def upload_video(
    camera_id: UUID,
    file: UploadFile = File(...),
    user: User = Depends(get_current_user),
    service: IVideoService = Depends(get_video_service),
):
    await service.upload_video(user=user, camera_id=camera_id, file=file)
    return {"detail": "Video accepted"}


@router.get("/videos")
async def list_videos(
    filters: VideoFilterDTO = Depends(),
    services: IVideoService = Depends(get_video_service),
):
    videos = await services.list_videos(filters)
    return videos


@router.get("/videos/geojson", response_model=GeoJSONFeatureCollection)
async def get_videos_geojson(session: AsyncSession = Depends(get_session)):
    video_repo = VideoRepository(session)
    video_service = VideoService(video_repo)
    return await video_service.get_video_geojson()
