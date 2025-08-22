from datetime import datetime
from typing import Optional
from uuid import UUID

from pydantic import UUID4, BaseModel, Field


class VideoUploadInput(BaseModel):
    camera_id: UUID4 = Field(description="ID camera which connect video")


class VideoFilterDTO(BaseModel):
    user_id: Optional[UUID] = None
    camera_id: Optional[UUID] = None
    status: Optional[str] = None
    created_from: Optional[datetime] = None
    created_to: Optional[datetime] = None
