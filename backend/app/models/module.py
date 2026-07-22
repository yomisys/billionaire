from __future__ import annotations

"""Module model — one of the 8 syllabus modules (each spans 1-3 weeks).

Videos, core lessons, and Nigerian-context notes are stored as JSON rather
than normalized into their own tables: they're authored once from the
curriculum source, never queried independently, and always rendered as a
single block per module.
"""

from datetime import datetime
from typing import List, Optional
from sqlalchemy import String, Integer, Text, JSON, DateTime, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database import Base


class Module(Base):
    __tablename__ = "modules"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)

    number: Mapped[int] = mapped_column(Integer, nullable=False, unique=True, comment="1-8")
    slug: Mapped[str] = mapped_column(String(100), unique=True, index=True, nullable=False)
    title: Mapped[str] = mapped_column(String(255), nullable=False)
    faculty: Mapped[str] = mapped_column(String(255), nullable=False)
    lede: Mapped[str] = mapped_column(Text, nullable=False)

    week_start: Mapped[int] = mapped_column(Integer, nullable=False)
    week_end: Mapped[int] = mapped_column(Integer, nullable=False)

    videos: Mapped[list] = mapped_column(
        JSON, nullable=False,
        comment='[{"title", "url", "presenter"}, ...]'
    )
    core_lessons: Mapped[list] = mapped_column(
        JSON, nullable=False,
        comment='[{"title", "body"}, ...]'
    )
    naija_context: Mapped[list] = mapped_column(
        JSON, nullable=False,
        comment="list of paragraph strings"
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=datetime.utcnow, nullable=False
    )

    assignment: Mapped[Optional["Assignment"]] = relationship(
        "Assignment", back_populates="module", uselist=False, cascade="all, delete-orphan"
    )
    progress_records: Mapped[List["ModuleProgress"]] = relationship(
        "ModuleProgress", back_populates="module", cascade="all, delete-orphan"
    )

    __table_args__ = (
        UniqueConstraint("number", name="uq_module_number"),
    )

    def __repr__(self) -> str:
        return f"<Module {self.number}: {self.title}>"
