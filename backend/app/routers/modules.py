from __future__ import annotations

"""Browse the 8-module curriculum and track per-learner module progress."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.models.user import User
from app.models.module import Module
from app.models.assignment import Assignment
from app.models.progress import ModuleProgress
from app.schemas.module import ModuleSummary, ModuleDetail, ModuleProgressUpdate, ModuleProgressOut
from app.utils.auth import get_current_user

router = APIRouter(prefix="/api/v1/modules", tags=["Modules"])


async def _get_module_or_404(slug: str, db: AsyncSession) -> Module:
    result = await db.execute(select(Module).where(Module.slug == slug))
    module = result.scalar_one_or_none()
    if not module:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Module not found")
    return module


@router.get("", response_model=list[ModuleSummary])
async def list_modules(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Module).order_by(Module.number))
    return result.scalars().all()


@router.get("/{slug}", response_model=ModuleDetail)
async def get_module(slug: str, db: AsyncSession = Depends(get_db)):
    module = await _get_module_or_404(slug, db)
    # Queried explicitly rather than via module.assignment: that relationship
    # lazy-loads under async SQLAlchemy, which can't be awaited mid-response-
    # serialization (see the same fix in routers/assignments.py).
    assignment_result = await db.execute(select(Assignment).where(Assignment.module_id == module.id))
    assignment = assignment_result.scalar_one_or_none()

    return ModuleDetail(
        id=module.id,
        number=module.number,
        slug=module.slug,
        title=module.title,
        faculty=module.faculty,
        lede=module.lede,
        week_start=module.week_start,
        week_end=module.week_end,
        videos=module.videos,
        core_lessons=module.core_lessons,
        naija_context=module.naija_context,
        assignment=assignment,
    )


@router.get("/{slug}/progress", response_model=ModuleProgressOut)
async def get_module_progress(
    slug: str,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    module = await _get_module_or_404(slug, db)
    result = await db.execute(
        select(ModuleProgress).where(
            ModuleProgress.user_id == current_user.id, ModuleProgress.module_id == module.id
        )
    )
    progress = result.scalar_one_or_none()
    if not progress:
        return ModuleProgressOut(module_id=module.id, videos_watched=[], call_attended=False)
    return progress


@router.put("/{slug}/progress", response_model=ModuleProgressOut)
async def update_module_progress(
    slug: str,
    update: ModuleProgressUpdate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    module = await _get_module_or_404(slug, db)
    result = await db.execute(
        select(ModuleProgress).where(
            ModuleProgress.user_id == current_user.id, ModuleProgress.module_id == module.id
        )
    )
    progress = result.scalar_one_or_none()
    if not progress:
        progress = ModuleProgress(user_id=current_user.id, module_id=module.id, videos_watched=[])
        db.add(progress)

    if update.videos_watched is not None:
        progress.videos_watched = sorted(set(update.videos_watched))
    if update.call_attended is not None:
        progress.call_attended = update.call_attended

    await db.commit()
    await db.refresh(progress)
    return progress
