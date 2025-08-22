from typing import List, Protocol

from app.models import Camera
from app.schemas.camera import CameraFeatureCollection, CameraFilter


class ICameraService(Protocol):
    async def get_all(self, filters: CameraFilter) -> CameraFeatureCollection: ...


class ICameraRepository(Protocol):
    async def get_all_cameras_with_filters_from_db(
        self, filters: CameraFilter
    ) -> List[Camera]: ...
