from __future__ import annotations

from datetime import datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict, field_validator

from app.models.assignment import SubmissionStatus


class SubmissionCreate(BaseModel):
    content: str
    artifact_url: Optional[str] = None

    @field_validator("content")
    @classmethod
    def content_not_blank(cls, v: str) -> str:
        if not v.strip():
            raise ValueError("Submission content is required")
        return v.strip()


class MentorReviewOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    feedback: str
    created_at: datetime
    mentor_id: Optional[int]


class SubmissionOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    assignment_id: int
    user_id: int
    content: str
    artifact_url: Optional[str]
    status: SubmissionStatus
    submitted_at: datetime
    review: Optional[MentorReviewOut] = None


class SubmissionQueueItem(BaseModel):
    """Submission enriched with learner + module context, for the mentor queue."""
    id: int
    user_id: int
    user_name: str
    user_email: str
    module_number: int
    module_title: str
    content: str
    artifact_url: Optional[str]
    status: SubmissionStatus
    submitted_at: datetime


class MentorReviewCreate(BaseModel):
    feedback: str

    @field_validator("feedback")
    @classmethod
    def feedback_not_blank(cls, v: str) -> str:
        if not v.strip():
            raise ValueError("Feedback is required")
        return v.strip()
