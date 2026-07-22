from __future__ import annotations

"""Learner-facing assignment submission — submit an artifact per module and
view the mentor's review once it lands.
"""

from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.models.user import User
from app.models.module import Module
from app.models.assignment import Assignment, Submission, MentorReview
from app.schemas.assignment import SubmissionCreate, SubmissionOut
from app.utils.auth import get_current_user

router = APIRouter(prefix="/api/v1", tags=["Assignments"])


async def _get_assignment_or_404(slug: str, db: AsyncSession) -> Assignment:
    result = await db.execute(select(Module).where(Module.slug == slug))
    module = result.scalar_one_or_none()
    if not module:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Module not found")

    result = await db.execute(select(Assignment).where(Assignment.module_id == module.id))
    assignment = result.scalar_one_or_none()
    if not assignment:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="This module has no assignment")
    return assignment


async def _to_submission_out(submission: Submission, db: AsyncSession) -> SubmissionOut:
    """Builds the response explicitly rather than letting pydantic traverse
    the ORM `.review` relationship — under async SQLAlchemy that lazy-load
    can't be awaited during response serialization and blows up with an
    opaque ResponseValidationError.
    """
    review_result = await db.execute(select(MentorReview).where(MentorReview.submission_id == submission.id))
    review = review_result.scalar_one_or_none()
    return SubmissionOut(
        id=submission.id,
        assignment_id=submission.assignment_id,
        user_id=submission.user_id,
        content=submission.content,
        artifact_url=submission.artifact_url,
        status=submission.status,
        submitted_at=submission.submitted_at,
        review=review,
    )


@router.get("/modules/{slug}/submission", response_model=Optional[SubmissionOut])
async def get_my_submission(
    slug: str,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    assignment = await _get_assignment_or_404(slug, db)
    result = await db.execute(
        select(Submission).where(
            Submission.assignment_id == assignment.id, Submission.user_id == current_user.id
        )
    )
    submission = result.scalar_one_or_none()
    if not submission:
        return None
    return await _to_submission_out(submission, db)


@router.post("/modules/{slug}/submission", response_model=SubmissionOut, status_code=status.HTTP_201_CREATED)
async def submit_assignment(
    slug: str,
    submission_data: SubmissionCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Create or update the learner's submission for this module's assignment.

    Re-submitting before review is allowed (edits the draft in place);
    re-submitting after a mentor has reviewed is rejected — the review
    was written against a specific artifact.
    """
    assignment = await _get_assignment_or_404(slug, db)
    result = await db.execute(
        select(Submission).where(
            Submission.assignment_id == assignment.id, Submission.user_id == current_user.id
        )
    )
    existing = result.scalar_one_or_none()

    if existing:
        if existing.status.value == "reviewed":
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="This submission has already been reviewed and can no longer be edited",
            )
        existing.content = submission_data.content
        existing.artifact_url = submission_data.artifact_url
        await db.commit()
        await db.refresh(existing)
        return await _to_submission_out(existing, db)

    submission = Submission(
        assignment_id=assignment.id,
        user_id=current_user.id,
        content=submission_data.content,
        artifact_url=submission_data.artifact_url,
    )
    db.add(submission)
    await db.commit()
    await db.refresh(submission)
    return await _to_submission_out(submission, db)


@router.get("/submissions/me", response_model=list[SubmissionOut])
async def list_my_submissions(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(select(Submission).where(Submission.user_id == current_user.id))
    submissions = result.scalars().all()
    return [await _to_submission_out(s, db) for s in submissions]
