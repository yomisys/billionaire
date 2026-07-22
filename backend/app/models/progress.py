from __future__ import annotations

"""ModuleProgress — tracks a learner's engagement with a module: which
videos they've marked watched and whether they attended the live call.
Assignment completion is derived from Submission, not duplicated here.
"""

from datetime import datetime
from sqlalchemy import Boolean, DateTime, ForeignKey, JSON, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database import Base


class ModuleProgress(Base):
    __tablename__ = "module_progress"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True
    )
    module_id: Mapped[int] = mapped_column(
        ForeignKey("modules.id", ondelete="CASCADE"), nullable=False, index=True
    )

    videos_watched: Mapped[list] = mapped_column(
        JSON, default=list, comment="list of watched video indices"
    )
    call_attended: Mapped[bool] = mapped_column(Boolean, default=False)

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False
    )

    user: Mapped["User"] = relationship("User", back_populates="module_progress")
    module: Mapped["Module"] = relationship("Module", back_populates="progress_records")

    __table_args__ = (
        UniqueConstraint("user_id", "module_id", name="uq_progress_user_module"),
    )

    def __repr__(self) -> str:
        return f"<ModuleProgress user={self.user_id} module={self.module_id}>"
