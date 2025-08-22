from typing import List, Protocol, Sequence
from uuid import UUID

from fastapi import UploadFile

from app.models import User, Video
from app.schemas.geojson import GeoJSONFeatureCollection, VideoGeoData
from app.schemas.video import VideoFilterDTO


class IVideoService(Protocol):
    async def upload_video(
        self, user: User, camera_id: UUID, file: UploadFile
    ) -> None: ...

    async def list_videos(self, filters: VideoFilterDTO) -> List[Video]: ...

    async def get_video_geojson(self) -> GeoJSONFeatureCollection: ...


class IVideoRepository(Protocol):
    async def create_video(self, video: Video) -> None: ...

    async def filter(self, filters: VideoFilterDTO): ...

    async def get_videos_with_location(self) -> Sequence[VideoGeoData]: ...
