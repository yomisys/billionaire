"""
Seed the database: creates tables, one cohort, the 8 curriculum modules with
their assignments, and bootstrap admin/mentor/demo-learner accounts.

Run from backend/: python scripts/seed.py
"""

import asyncio
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from sqlalchemy import select

from app.database import AsyncSessionLocal, init_db
from app.config import settings
from app.curriculum_data import MODULES
from app.models.user import User, UserRole
from app.models.cohort import Cohort
from app.models.module import Module
from app.models.assignment import Assignment
from app.utils.auth import get_password_hash


async def seed_cohort(db) -> Cohort:
    result = await db.execute(select(Cohort).where(Cohort.name == settings.COHORT_NAME))
    cohort = result.scalar_one_or_none()
    if cohort:
        print(f"Cohort '{cohort.name}' already exists (id={cohort.id})")
        return cohort

    cohort = Cohort(
        name=settings.COHORT_NAME,
        start_date=date.today(),
        live_call_weekday=settings.COHORT_LIVE_CALL_WEEKDAY,
        live_call_time=settings.COHORT_LIVE_CALL_TIME,
    )
    db.add(cohort)
    await db.commit()
    await db.refresh(cohort)
    print(f"Created cohort '{cohort.name}' (id={cohort.id}), starting {cohort.start_date}")
    return cohort


async def seed_modules(db) -> None:
    for m in MODULES:
        result = await db.execute(select(Module).where(Module.number == m["number"]))
        existing = result.scalar_one_or_none()
        if existing:
            print(f"Module {m['number']} '{m['title']}' already exists — skipping")
            continue

        module = Module(
            number=m["number"],
            slug=m["slug"],
            title=m["title"],
            faculty=m["faculty"],
            lede=m["lede"],
            week_start=m["week_start"],
            week_end=m["week_end"],
            videos=m["videos"],
            core_lessons=m["core_lessons"],
            naija_context=m["naija_context"],
        )
        db.add(module)
        await db.flush()  # assigns module.id

        a = m["assignment"]
        assignment = Assignment(
            module_id=module.id,
            prompt=a["prompt"],
            due_note=a["due_note"],
            due_week=a["due_week"],
        )
        db.add(assignment)
        print(f"Created module {m['number']}: {m['title']}")

    await db.commit()


async def seed_bootstrap_accounts(db, cohort: Cohort) -> None:
    async def ensure_user(email: str, password: str, name: str, role: UserRole, cohort_id) -> None:
        result = await db.execute(select(User).where(User.email == email))
        if result.scalar_one_or_none():
            print(f"User {email} already exists — skipping")
            return
        user = User(
            email=email,
            name=name,
            hashed_password=get_password_hash(password),
            role=role,
            cohort_id=cohort_id,
            is_active=True,
        )
        db.add(user)
        print(f"Created {role.value} account: {email}")

    await ensure_user(settings.ADMIN_EMAIL, settings.ADMIN_PASSWORD, "Program Admin", UserRole.ADMIN, None)
    await ensure_user(settings.MENTOR_EMAIL, settings.MENTOR_PASSWORD, "Cohort Mentor", UserRole.MENTOR, cohort.id)
    await ensure_user(
        "demo.learner@billionairesyllabus.dev", "DemoLearner123", "Demo Learner", UserRole.LEARNER, cohort.id
    )
    await db.commit()


async def main():
    print(f"Seeding database at {settings.DATABASE_URL} ...")
    await init_db()

    async with AsyncSessionLocal() as db:
        cohort = await seed_cohort(db)
        await seed_modules(db)
        await seed_bootstrap_accounts(db, cohort)

    print("\nSeed complete.")
    print(f"  Admin login:  {settings.ADMIN_EMAIL} / {settings.ADMIN_PASSWORD}")
    print(f"  Mentor login: {settings.MENTOR_EMAIL} / {settings.MENTOR_PASSWORD}")
    print("  Demo learner: demo.learner@billionairesyllabus.dev / DemoLearner123")
    print("Change these passwords before any real deployment.")


if __name__ == "__main__":
    asyncio.run(main())
