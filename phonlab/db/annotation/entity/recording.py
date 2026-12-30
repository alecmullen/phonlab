from sqlalchemy import JSON, Float, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from ...base.base_entity import BaseEntity
from .annotation_node import AnnotationNodeEntity
from .annotation_type import AnnotationTypeEntity
from .recording_channel import RecordingChannelEntity
from .recording_talker import RecordingTalkerEntity


class RecordingEntity(BaseEntity):
    """All file paths are relative to project dir"""

    __tablename__ = "recording"

    id: Mapped[int] = mapped_column(primary_key=True)
    file_stem: Mapped[str] = mapped_column(String(255), unique=True)

    audio_file: Mapped[str | None] = mapped_column(String(1024), nullable=True)
    annotation_file: Mapped[str | None] = mapped_column(String(1024), nullable=True)
    data_files: Mapped[dict[str, str] | None] = mapped_column(JSON, nullable=True)
    fields: Mapped[dict[str, str] | None] = mapped_column(JSON, nullable=True)
    video_file: Mapped[str | None] = mapped_column(String(1024), nullable=True)
    media_offset: Mapped[float | None] = mapped_column(Float, nullable=True)
    target_talker: Mapped[str | None] = mapped_column(String(255), nullable=True)

    nodes: Mapped[list[AnnotationNodeEntity]] = relationship(
        cascade="all, delete-orphan",
    )
    types: Mapped[list[AnnotationTypeEntity]] = relationship(
        cascade="all, delete-orphan", order_by=AnnotationTypeEntity.id
    )
    talkers: Mapped[list[RecordingTalkerEntity]] = relationship(
        cascade="all, delete-orphan", order_by=RecordingTalkerEntity.id
    )
    channel_files: Mapped[list[RecordingChannelEntity]] = relationship(
        cascade="all, delete-orphan",
        order_by=RecordingChannelEntity.id,
        # The table may not exist; its rows are deleted explicitly
        passive_deletes=True,
    )

    def __repr__(self) -> str:
        return f"RecordingEntity(id={self.id}, file_stem={self.file_stem})"


def set_recording_columns(existing: RecordingEntity, new: RecordingEntity):
    existing.audio_file = new.audio_file
    existing.annotation_file = new.annotation_file
    existing.data_files = dict(new.data_files or {})
    existing.fields = dict(new.fields or {})
    existing.video_file = new.video_file
    existing.media_offset = new.media_offset
    existing.target_talker = new.target_talker
