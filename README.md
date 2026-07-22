# The Billion-Dollar Syllabus

A 16-week, cohort-based wealth-building curriculum for Nigerian builders — 8
modules built from public lectures by Naval Ravikant, Warren Buffett, Sam
Altman, Alex Hormozi, Elon Musk, Jeff Bezos, and MrBeast, each paired with
Nigerian-market context, a graded assignment, and written mentor review.

Forked from the [MNAIR](../mnair) platform's engine (FastAPI + React,
JWT auth, SQLAlchemy) but with a different data model: MNAIR drips daily
lessons over WhatsApp/SMS/USSD in 5 languages; this program is web-first —
learners watch free YouTube videos on their own time, meet live once a week,
submit a real artifact, and get it reviewed in writing. There is no
SMS/WhatsApp/USSD channel here.

## Stack

- **Backend**: FastAPI + SQLAlchemy 2.0 (async) + SQLite by default (point
  `DATABASE_URL` at Postgres for production) + JWT auth
- **Frontend**: React + TypeScript + Vite + MUI

## Data model

- **Cohort** — a running of the 16-week program (start date, live-call schedule)
- **User** — learner / mentor / admin, belongs to a cohort
- **Module** — one of the 8 syllabus modules (videos, core lessons, Nigerian
  context, each stored as JSON — authored once, never queried independently)
- **Assignment** — one per module; **Submission** — a learner's artifact;
  **MentorReview** — the mentor's written feedback on a submission
- **AccountabilityPair** — two learners matched by an admin, same cohort
- **ModuleProgress** — which videos a learner has marked watched, per module

## Running locally

### Backend

```bash
cd backend
python -m venv venv
venv/Scripts/activate       # Windows; `source venv/bin/activate` on macOS/Linux
pip install -r requirements.txt
cp .env.example .env
python scripts/seed.py      # creates the cohort, 8 modules, and bootstrap accounts
uvicorn app.main:app --reload
```

API docs: http://localhost:8000/docs

Seeded accounts (**change these passwords before any real deployment**):

| Role    | Email                                | Password             |
|---------|---------------------------------------|-----------------------|
| Admin   | admin@billionairesyllabus.dev         | change_this_password |
| Mentor  | mentor@billionairesyllabus.dev        | change_this_password |
| Learner | demo.learner@billionairesyllabus.dev  | DemoLearner123        |

### Frontend

```bash
cd frontend
npm install
cp .env.example .env   # VITE_API_URL defaults to http://localhost:8000
npm run dev
```

App: http://localhost:5173

## Curriculum content

`backend/app/curriculum_data.py` is the single source of truth for the 8
modules (videos, core lessons, Nigerian-context notes, assignment prompts).
Edit it and re-run `scripts/seed.py` (it skips modules that already exist,
so drop the `.db` file first if you want a clean re-import of edited
content).

## What's intentionally not here

No WhatsApp/SMS/USSD delivery, no multi-language content, no Celery/Redis/
MinIO — this program has no daily drip content and no low-bandwidth
constraint, so none of that infrastructure earns its keep. If a future
version needs a channel MNAIR already solved (e.g. WhatsApp reminders for
Friday deadlines), port the relevant piece from `../mnair/backend/app/channels`
rather than rebuilding it.
