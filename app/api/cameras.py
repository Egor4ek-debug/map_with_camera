from fastapi import APIRouter, Depends

from app.di.cameras import get_camera_service
from app.interfaces.camera import ICameraService
from app.schemas.camera import CameraFeatureCollection, CameraFilter

router = APIRouter(tags=["Cameras"])


@router.get("/cameras", response_model=CameraFeatureCollection)
async def list_cameras(
    filters: CameraFilter = Depends(),
    service: ICameraService = Depends(get_camera_service),
):
    return await service.get_all(filters)
