from __future__ import annotations

from typing import Optional
from pydantic import BaseModel, ConfigDict


class VideoOut(BaseModel):
    title: str
    url: str
    presenter: str


class CoreLessonOut(BaseModel):
    title: str
    body: str


class AssignmentOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    prompt: str
    due_note: str
    due_week: int


class ModuleSummary(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    number: int
    slug: str
    title: str
    week_start: int
    week_end: int


class ModuleDetail(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    number: int
    slug: str
    title: str
    faculty: str
    lede: str
    week_start: int
    week_end: int
    videos: list[VideoOut]
    core_lessons: list[CoreLessonOut]
    naija_context: list[str]
    assignment: Optional[AssignmentOut] = None


class ModuleProgressUpdate(BaseModel):
    videos_watched: Optional[list[int]] = None
    call_attended: Optional[bool] = None


class ModuleProgressOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    module_id: int
    videos_watched: list[int]
    call_attended: bool
