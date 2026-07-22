from __future__ import annotations

from datetime import date, datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict


class CohortCreate(BaseModel):
    name: str
    start_date: date
    live_call_weekday: str = "Wednesday"
    live_call_time: str = "19:00 WAT"


class CohortOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    start_date: date
    live_call_weekday: str
    live_call_time: str


class PartnerOut(BaseModel):
    id: int
    name: str
    email: str


class MyCohortOut(BaseModel):
    cohort: Optional[CohortOut]
    current_week: Optional[int]
    accountability_partner: Optional[PartnerOut]


class AccountabilityPairCreate(BaseModel):
    user_a_id: int
    user_b_id: int


class UserSummary(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    email: str
    name: str
    role: str
    cohort_id: Optional[int]
    accountability_partner_id: Optional[int]
    created_at: datetime


class RoleUpdate(BaseModel):
    role: str
