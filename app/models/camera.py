import uuid
from datetime import datetime

from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql import func

from app.models.base import Base


class Camera(Base):
    __tablename__ = "d_camera"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    camera_class_cd: Mapped[int] = mapped_column(nullable=False)
    camera_class: Mapped[str] = mapped_column(nullable=False)
    camera_id: Mapped[str] = mapped_column(nullable=False, unique=True)
    model: Mapped[str] = mapped_column(nullable=False)
    camera_name: Mapped[str] = mapped_column(nullable=False)
    camera_place: Mapped[str] = mapped_column(nullable=False)
    camera_place_cd: Mapped[int] = mapped_column(nullable=False)
    serial_number: Mapped[str] = mapped_column(nullable=False)
    camera_type_cd: Mapped[int] = mapped_column(nullable=False)
    camera_type: Mapped[str] = mapped_column(nullable=False)
    camera_latitude: Mapped[float] = mapped_column(nullable=False)
    camera_longitude: Mapped[float] = mapped_column(nullable=False)
    archive: Mapped[bool] = mapped_column(nullable=False, default=False)
    azimuth: Mapped[int] = mapped_column(nullable=False)
    process_dttm: Mapped[datetime] = mapped_column(
        nullable=False, server_default=func.now()
    )

    videos = relationship("Video", back_populates="camera")
