from __future__ import annotations

"""Cohort self-service: current week, live-call schedule, accountability partner."""

from fastapi import APIRouter, Depends
from sqlalchemy import select, or_
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.models.user import User
from app.models.cohort import Cohort
from app.models.accountability import AccountabilityPair
from app.schemas.cohort import MyCohortOut, CohortOut, PartnerOut
from app.utils.auth import get_current_user

router = APIRouter(prefix="/api/v1/cohorts", tags=["Cohorts"])


@router.get("/me", response_model=MyCohortOut)
async def get_my_cohort(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    if not current_user.cohort_id:
        return MyCohortOut(cohort=None, current_week=None, accountability_partner=None)

    result = await db.execute(select(Cohort).where(Cohort.id == current_user.cohort_id))
    cohort = result.scalar_one_or_none()
    if not cohort:
        return MyCohortOut(cohort=None, current_week=None, accountability_partner=None)

    pair_result = await db.execute(
        select(AccountabilityPair).where(
            or_(
                AccountabilityPair.user_a_id == current_user.id,
                AccountabilityPair.user_b_id == current_user.id,
            )
        )
    )
    pair = pair_result.scalar_one_or_none()
    partner = None
    if pair:
        partner_id = pair.user_b_id if pair.user_a_id == current_user.id else pair.user_a_id
        partner_result = await db.execute(select(User).where(User.id == partner_id))
        partner_user = partner_result.scalar_one_or_none()
        if partner_user:
            partner = PartnerOut(id=partner_user.id, name=partner_user.name, email=partner_user.email)

    return MyCohortOut(
        cohort=CohortOut.model_validate(cohort),
        current_week=cohort.current_week(),
        accountability_partner=partner,
    )
