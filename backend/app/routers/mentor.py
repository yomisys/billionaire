from __future__ import annotations

"""Mentor review queue — the actual product this program sells: written
feedback on real learner work, not the free video content.
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.models.user import User
from app.models.module import Module
from app.models.assignment import Assignment, Submission, MentorReview, SubmissionStatus
from app.schemas.assignment import SubmissionQueueItem, MentorReviewCreate, SubmissionOut
from app.utils.auth import get_current_mentor

router = APIRouter(prefix="/api/v1/mentor", tags=["Mentor"])


@router.get("/queue", response_model=list[SubmissionQueueItem])
async def get_review_queue(
    current_mentor: User = Depends(get_current_mentor),
    db: AsyncSession = Depends(get_db),
):
    """All pending (un-reviewed) submissions, oldest first."""
    result = await db.execute(
        select(Submission, User, Module)
        .join(User, Submission.user_id == User.id)
        .join(Assignment, Submission.assignment_id == Assignment.id)
        .join(Module, Assignment.module_id == Module.id)
        .where(Submission.status == SubmissionStatus.PENDING)
        .order_by(Submission.submitted_at)
    )
    rows = result.all()
    return [
        SubmissionQueueItem(
            id=submission.id,
            user_id=user.id,
            user_name=user.name,
            user_email=user.email,
            module_number=module.number,
            module_title=module.title,
            content=submission.content,
            artifact_url=submission.artifact_url,
            status=submission.status,
            submitted_at=submission.submitted_at,
        )
        for submission, user, module in rows
    ]


@router.post(
    "/submissions/{submission_id}/review",
    response_model=SubmissionOut,
    status_code=status.HTTP_201_CREATED,
)
async def review_submission(
    submission_id: int,
    review_data: MentorReviewCreate,
    current_mentor: User = Depends(get_current_mentor),
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(select(Submission).where(Submission.id == submission_id))
    submission = result.scalar_one_or_none()
    if not submission:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Submission not found")
    if submission.status == SubmissionStatus.REVIEWED:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Submission already reviewed")

    review = MentorReview(
        submission_id=submission.id,
        mentor_id=current_mentor.id,
        feedback=review_data.feedback,
    )
    db.add(review)
    submission.status = SubmissionStatus.REVIEWED

    await db.commit()
    result = await db.execute(select(Submission).where(Submission.id == submission_id))
    submission = result.scalar_one()
    review_result = await db.execute(select(MentorReview).where(MentorReview.submission_id == submission.id))
    submission_review = review_result.scalar_one_or_none()

    return SubmissionOut(
        id=submission.id,
        assignment_id=submission.assignment_id,
        user_id=submission.user_id,
        content=submission.content,
        artifact_url=submission.artifact_url,
        status=submission.status,
        submitted_at=submission.submitted_at,
        review=submission_review,
    )
