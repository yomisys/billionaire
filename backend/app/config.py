"""
Application Configuration
Loads environment variables and provides configuration settings
"""

from __future__ import annotations
from functools import lru_cache
from typing import Optional
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables"""

    # Application
    APP_NAME: str = "The Billion-Dollar Syllabus"
    APP_ENV: str = "development"
    APP_DEBUG: bool = True
    API_VERSION: str = "v1"

    # Database — SQLite by default for zero-setup local dev; point
    # DATABASE_URL at Postgres (postgresql+asyncpg://...) for production.
    DATABASE_URL: str = "sqlite+aiosqlite:///./billionaire_syllabus.db"

    # JWT Authentication
    JWT_SECRET_KEY: str = "dev-only-secret-change-in-production"
    JWT_ALGORITHM: str = "HS256"
    JWT_EXPIRATION_MINUTES: int = 10080  # 7 days

    # Security
    RATE_LIMIT_PER_MINUTE: int = 60
    # Browsers treat localhost and 127.0.0.1 as distinct origins even on the
    # same machine, so both forms are listed — a request from whichever one
    # isn't here gets silently CORS-blocked (backend still returns 200, but
    # the browser refuses to hand the response to JS, which reads as "login
    # broken" with no useful error).
    CORS_ORIGINS: str = "http://localhost:5173,http://127.0.0.1:5173,http://localhost:3000,http://127.0.0.1:3000"

    FRONTEND_URL: str = "http://localhost:5173"

    # Cohort defaults — used by the seed script
    COHORT_NAME: str = "Cohort 1"
    COHORT_LIVE_CALL_WEEKDAY: str = "Wednesday"
    COHORT_LIVE_CALL_TIME: str = "19:00 WAT"

    # Bootstrap accounts (seed script only — change immediately after seeding).
    # Not .local/.test/.example/.invalid: email-validator (used by pydantic's
    # EmailStr, which the login schema requires) rejects those as reserved
    # special-use TLDs, so the login endpoint would 422 on the very accounts
    # the seed script just created.
    ADMIN_EMAIL: str = "admin@billionairesyllabus.dev"
    ADMIN_PASSWORD: str = "change_this_password"
    MENTOR_EMAIL: str = "mentor@billionairesyllabus.dev"
    MENTOR_PASSWORD: str = "change_this_password"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=True,
        extra="ignore",
    )

    @property
    def cors_origins_list(self) -> list[str]:
        return [origin.strip() for origin in self.CORS_ORIGINS.split(",")]


@lru_cache()
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
