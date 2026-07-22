from app.routers.auth import router as auth_router
from app.routers.modules import router as modules_router
from app.routers.assignments import router as assignments_router
from app.routers.mentor import router as mentor_router
from app.routers.cohorts import router as cohorts_router
from app.routers.admin import router as admin_router

__all__ = [
    "auth_router",
    "modules_router",
    "assignments_router",
    "mentor_router",
    "cohorts_router",
    "admin_router",
]
