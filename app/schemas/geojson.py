from typing import Dict, List
from uuid import UUID

from pydantic import BaseModel


class VideoGeoData(BaseModel):
    id: UUID
    preview_path: str
    latitude: float
    longitude: float


class GeoJSONFeature(BaseModel):
    type: str
    geometry: Dict
    properties: Dict


class GeoJSONFeatureCollection(BaseModel):
    type: str
    features: List[GeoJSONFeature]
