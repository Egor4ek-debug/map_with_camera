from typing import List, Literal, Optional

from pydantic import BaseModel


class CameraProperties(BaseModel):
    camera_id: str
    has_video: bool


class CameraGeometry(BaseModel):
    type: Literal["Point"]
    coordinates: List[float]


class CameraFeature(BaseModel):
    type: Literal["Feature"]
    properties: CameraProperties
    geometry: CameraGeometry


class CameraFeatureCollection(BaseModel):
    type: Literal["FeatureCollection"]
    features: List[CameraFeature]


class CameraFilter(BaseModel):
    model: Optional[str] = None
    camera_type: Optional[str] = None
    camera_class: Optional[str] = None
    camera_name: Optional[str] = None
    min_video_count: Optional[int] = None
    max_video_count: Optional[int] = None
