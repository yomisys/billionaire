from __future__ import annotations

"""Cohort model — a running of the 16-week program."""

from datetime import datetime, date
from typing import List, Optional
from sqlalchemy import String, Date, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database import Base


class Cohort(Base):
    __tablename__ = "cohorts"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)

    start_date: Mapped[date] = mapped_column(Date, nullable=False)
    live_call_weekday: Mapped[str] = mapped_column(String(20), default="Wednesday")
    live_call_time: Mapped[str] = mapped_column(String(20), default="19:00 WAT")

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=datetime.utcnow, nullable=False
    )

    members: Mapped[List["User"]] = relationship("User", back_populates="cohort")
    accountability_pairs: Mapped[List["AccountabilityPair"]] = relationship(
        "AccountabilityPair", back_populates="cohort", cascade="all, delete-orphan"
    )

    def current_week(self, today: Optional[date] = None) -> int:
        """1-indexed program week, clamped to [1, 16]."""
        today = today or date.today()
        elapsed_days = (today - self.start_date).days
        week = (elapsed_days // 7) + 1
        return max(1, min(16, week))

    def __repr__(self) -> str:
        return f"<Cohort {self.name}>"
