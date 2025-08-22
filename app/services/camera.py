from app.interfaces.camera import ICameraRepository, ICameraService
from app.redis.client import redis_client
from app.repositories.camera import CameraRepository
from app.schemas.camera import (
    CameraFeature,
    CameraFeatureCollection,
    CameraFilter,
    CameraGeometry,
    CameraProperties,
)


class CameraService(ICameraService):
    def __init__(self, repo: ICameraRepository):
        self.repo = repo

    async def get_all(self, filters: CameraFilter) -> CameraFeatureCollection:
        is_cacheable = not any(
            [
                filters.model,
                filters.camera_type,
                filters.camera_class,
                filters.camera_name,
                filters.min_video_count,
                filters.max_video_count,
            ]
        )

        if is_cacheable:
            cached = await redis_client.get("cameras:geojson")
            if cached:
                return CameraFeatureCollection.model_validate_json(cached)

        cameras = await CameraRepository.get_all_cameras_with_filters_from_db(filters)

        filtered = []
        for camera in cameras:
            video_count = len(camera.videos)

            if (
                filters.min_video_count is not None
                and video_count < filters.min_video_count
            ):
                continue
            if (
                filters.max_video_count is not None
                and video_count > filters.max_video_count
            ):
                continue

            feature = CameraFeature(
                type="Feature",
                properties=CameraProperties(
                    camera_id=camera.camera_id, has_video=video_count > 0
                ),
                geometry=CameraGeometry(
                    type="Point",
                    coordinates=[camera.camera_longitude, camera.camera_latitude],
                ),
            )
            filtered.append(feature)

        geojson = CameraFeatureCollection(type="FeatureCollection", features=filtered)

        if is_cacheable:
            await redis_client.set(
                "cameras:geojson", geojson.model_dump_json(), ex=3600
            )
        return geojson
