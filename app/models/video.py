import uuid
from datetime import UTC, datetime

from sqlalchemy import TIMESTAMP, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base


class Video(Base):
    __tablename__ = "video"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    user_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("user.id"), nullable=False)
    camera_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("d_camera.id"), nullable=False
    )

    original_filename: Mapped[str]
    s3_path: Mapped[str]
    status: Mapped[str] = mapped_column(default="pending")
    preview_path: Mapped[str | None] = mapped_column(nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        TIMESTAMP(timezone=True), default=datetime.now(UTC), nullable=False
    )

    user = relationship("User", back_populates="videos")
    camera = relationship("Camera", back_populates="videos")
