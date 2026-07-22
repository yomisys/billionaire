from __future__ import annotations

"""Assignment, Submission, and MentorReview models.

Each module has exactly one assignment. Learners submit an artifact (text,
and/or a link to it — a doc, a shipped product, an offer). Mentors review
submissions in writing; that review is the deliverable the program actually
sells, not the video content.
"""

from datetime import datetime
from enum import Enum
from typing import Optional
from sqlalchemy import String, Integer, Text, DateTime, ForeignKey, Enum as SQLEnum, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database import Base


class SubmissionStatus(str, Enum):
    PENDING = "pending"
    REVIEWED = "reviewed"


class Assignment(Base):
    __tablename__ = "assignments"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    module_id: Mapped[int] = mapped_column(
        ForeignKey("modules.id", ondelete="CASCADE"), unique=True, nullable=False
    )

    prompt: Mapped[str] = mapped_column(Text, nullable=False)
    due_note: Mapped[str] = mapped_column(
        String(255), nullable=False, comment='e.g. "Due Friday, week 2"'
    )
    due_week: Mapped[int] = mapped_column(Integer, nullable=False)

    module: Mapped["Module"] = relationship("Module", back_populates="assignment")
    submissions: Mapped[list["Submission"]] = relationship(
        "Submission", back_populates="assignment", cascade="all, delete-orphan"
    )

    def __repr__(self) -> str:
        return f"<Assignment for module {self.module_id}>"


class Submission(Base):
    __tablename__ = "submissions"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    assignment_id: Mapped[int] = mapped_column(
        ForeignKey("assignments.id", ondelete="CASCADE"), nullable=False, index=True
    )
    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True
    )

    content: Mapped[str] = mapped_column(Text, nullable=False, comment="Written artifact text")
    artifact_url: Mapped[Optional[str]] = mapped_column(
        String(500), comment="Optional link to a doc/offer/shipped thing"
    )
    status: Mapped[SubmissionStatus] = mapped_column(
        SQLEnum(SubmissionStatus), default=SubmissionStatus.PENDING, nullable=False, index=True
    )

    submitted_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=datetime.utcnow, nullable=False
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False
    )

    assignment: Mapped["Assignment"] = relationship("Assignment", back_populates="submissions")
    user: Mapped["User"] = relationship("User", back_populates="submissions", foreign_keys=[user_id])
    review: Mapped[Optional["MentorReview"]] = relationship(
        "MentorReview", back_populates="submission", uselist=False, cascade="all, delete-orphan"
    )

    __table_args__ = (
        UniqueConstraint("assignment_id", "user_id", name="uq_submission_assignment_user"),
    )

    def __repr__(self) -> str:
        return f"<Submission user={self.user_id} assignment={self.assignment_id} status={self.status.value}>"


class MentorReview(Base):
    __tablename__ = "mentor_reviews"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    submission_id: Mapped[int] = mapped_column(
        ForeignKey("submissions.id", ondelete="CASCADE"), unique=True, nullable=False
    )
    mentor_id: Mapped[int] = mapped_column(
        ForeignKey("users.id", ondelete="SET NULL"), nullable=True
    )

    feedback: Mapped[str] = mapped_column(Text, nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=datetime.utcnow, nullable=False
    )

    submission: Mapped["Submission"] = relationship("Submission", back_populates="review")

    def __repr__(self) -> str:
        return f"<MentorReview submission={self.submission_id}>"
