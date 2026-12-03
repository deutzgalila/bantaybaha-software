"""Pydantic request/response contracts."""

from __future__ import annotations

from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator

Role = Literal["guest", "reporter", "researcher", "admin"]
AssignableRole = Literal["reporter", "researcher", "admin"]
PassabilityStatus = Literal["passable", "caution", "impassable"]
VehicleClass = Literal["motorcycle", "sedan", "suv_van", "truck", "other"]


def _bcrypt_byte_limit(value: str) -> str:
    if len(value.encode("utf-8")) > 72:
        raise ValueError("password must be at most 72 UTF-8 bytes")
    return value


class UserCreate(BaseModel):
    username: str = Field(min_length=3, max_length=64, pattern=r"^[A-Za-z0-9_.-]+$")
    password: str = Field(min_length=8, max_length=72)
    display_name: str | None = Field(default=None, max_length=120)

    _password_bytes = field_validator("password")(_bcrypt_byte_limit)


class LoginRequest(BaseModel):
    username: str = Field(min_length=1, max_length=64)
    password: str = Field(min_length=1, max_length=72)

    _password_bytes = field_validator("password")(_bcrypt_byte_limit)


class UserOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    user_id: int
    username: str
    display_name: str | None
    role: Role
    is_active: bool


class TokenOut(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserOut


class ReportCreate(BaseModel):
    road_section_id: int
    vehicle_class: VehicleClass
    passability_status: PassabilityStatus
    observed_at: datetime | None = None


class ReportOut(BaseModel):
    report_id: int
    run_id: int
    road_section_id: int
    road_section_code: str | None = None
    vehicle_class: str
    passability_status: str
    moderation_status: str
    moderation_reason: str | None
    observed_at: datetime
    reviewed_at: datetime | None
    author_display: str


class ReviewRequest(BaseModel):
    decision: Literal["approved", "rejected"]
    moderation_reason: str | None = Field(default=None, max_length=500)


class RoleUpdate(BaseModel):
    role: AssignableRole


class RunCreate(BaseModel):
    scenario_id: int


class RunControl(BaseModel):
    action: Literal["play", "pause", "reset", "step"]
    minutes: int = Field(default=1, ge=1, le=600)
