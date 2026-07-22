from __future__ import annotations

"""User model — learners, mentors, and admins."""

from datetime import datetime
from enum import Enum
from typing import List, Optional
from sqlalchemy import String, Boolean, DateTime, Enum as SQLEnum, ForeignKey, Index
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database import Base


class UserRole(str, Enum):
    LEARNER = "learner"
    MENTOR = "mentor"
    ADMIN = "admin"


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)

    email: Mapped[str] = mapped_column(String(255), unique=True, index=True, nullable=False)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    phone_number: Mapped[Optional[str]] = mapped_column(String(32))
    hashed_password: Mapped[str] = mapped_column(String(255), nullable=False)

    role: Mapped[UserRole] = mapped_column(
        SQLEnum(UserRole), default=UserRole.LEARNER, nullable=False, index=True
    )
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)

    cohort_id: Mapped[Optional[int]] = mapped_column(
        ForeignKey("cohorts.id", ondelete="SET NULL"), index=True
    )
    accountability_partner_id: Mapped[Optional[int]] = mapped_column(
        ForeignKey("users.id", ondelete="SET NULL")
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=datetime.utcnow, nullable=False
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False
    )
    last_active_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True))

    cohort: Mapped[Optional["Cohort"]] = relationship("Cohort", back_populates="members")
    submissions: Mapped[List["Submission"]] = relationship(
        "Submission", back_populates="user", cascade="all, delete-orphan",
        foreign_keys="Submission.user_id",
    )
    module_progress: Mapped[List["ModuleProgress"]] = relationship(
        "ModuleProgress", back_populates="user", cascade="all, delete-orphan"
    )

    __table_args__ = (
        Index("idx_user_role_cohort", "role", "cohort_id"),
    )

    def __repr__(self) -> str:
        return f"<User {self.email} ({self.role.value})>"

    @property
    def is_learner(self) -> bool:
        return self.role == UserRole.LEARNER

    @property
    def is_mentor(self) -> bool:
        return self.role == UserRole.MENTOR

    @property
    def is_admin(self) -> bool:
        return self.role == UserRole.ADMIN
