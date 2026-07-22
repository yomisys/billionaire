from __future__ import annotations

"""Admin endpoints: manage cohorts, users, and accountability pairing."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.models.user import User, UserRole
from app.models.cohort import Cohort
from app.models.accountability import AccountabilityPair
from app.schemas.cohort import (
    CohortCreate,
    CohortOut,
    UserSummary,
    RoleUpdate,
    AccountabilityPairCreate,
)
from app.utils.auth import get_current_admin

router = APIRouter(prefix="/api/v1/admin", tags=["Admin"])

_VALID_ROLES = {r.value for r in UserRole}


@router.post("/cohorts", response_model=CohortOut, status_code=status.HTTP_201_CREATED)
async def create_cohort(
    data: CohortCreate,
    current_admin: User = Depends(get_current_admin),
    db: AsyncSession = Depends(get_db),
):
    cohort = Cohort(
        name=data.name,
        start_date=data.start_date,
        live_call_weekday=data.live_call_weekday,
        live_call_time=data.live_call_time,
    )
    db.add(cohort)
    await db.commit()
    await db.refresh(cohort)
    return cohort


@router.get("/users", response_model=list[UserSummary])
async def list_users(
    current_admin: User = Depends(get_current_admin),
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(select(User).order_by(User.created_at))
    return result.scalars().all()


@router.put("/users/{user_id}/role", response_model=UserSummary)
async def update_user_role(
    user_id: int,
    data: RoleUpdate,
    current_admin: User = Depends(get_current_admin),
    db: AsyncSession = Depends(get_db),
):
    if data.role not in _VALID_ROLES:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Role must be one of: {', '.join(sorted(_VALID_ROLES))}",
        )
    result = await db.execute(select(User).where(User.id == user_id))
    user = result.scalar_one_or_none()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

    user.role = UserRole(data.role)
    await db.commit()
    await db.refresh(user)
    return user


@router.post("/accountability-pairs", status_code=status.HTTP_201_CREATED)
async def create_accountability_pair(
    data: AccountabilityPairCreate,
    current_admin: User = Depends(get_current_admin),
    db: AsyncSession = Depends(get_db),
):
    if data.user_a_id == data.user_b_id:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Cannot pair a learner with themself")

    result = await db.execute(
        select(User).where(User.id.in_([data.user_a_id, data.user_b_id]))
    )
    users = {u.id: u for u in result.scalars().all()}
    if len(users) != 2:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="One or both users not found")

    user_a, user_b = users[data.user_a_id], users[data.user_b_id]
    if user_a.cohort_id != user_b.cohort_id or user_a.cohort_id is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Both users must belong to the same cohort",
        )

    pair = AccountabilityPair(cohort_id=user_a.cohort_id, user_a_id=user_a.id, user_b_id=user_b.id)
    db.add(pair)
    user_a.accountability_partner_id = user_b.id
    user_b.accountability_partner_id = user_a.id

    await db.commit()
    return {"cohort_id": pair.cohort_id, "user_a_id": user_a.id, "user_b_id": user_b.id}
