"""The seven normalized tables defined in SPECS.md §5.

Every reading, forecast and report is scoped by ``run_id`` and
``road_section_id`` so that restarting a replay never overwrites history and
numerical forecasts stay independent from community reports.
"""

from __future__ import annotations

from datetime import datetime, timezone

from sqlalchemy import (
    BigInteger,
    Boolean,
    DateTime,
    Float,
    ForeignKey,
    Integer,
    String,
    Text,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base

# SQLite cannot autoincrement a BIGINT primary key; PostgreSQL uses BIGINT.
BigIntPK = BigInteger().with_variant(Integer, "sqlite")


def utcnow() -> datetime:
    return datetime.now(timezone.utc)


class User(Base):
    __tablename__ = "users"

    user_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    username: Mapped[str] = mapped_column(String(64), unique=True, nullable=False)
    password_hash: Mapped[str] = mapped_column(String(255), nullable=False)
    display_name: Mapped[str | None] = mapped_column(String(120), nullable=True)
    role: Mapped[str] = mapped_column(String(20), nullable=False, default="reporter")
    is_active: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, default=utcnow
    )


class RoadSection(Base):
    __tablename__ = "road_sections"

    road_section_id: Mapped[int] = mapped_column(
        Integer, primary_key=True, autoincrement=True
    )
    code: Mapped[str] = mapped_column(String(8), unique=True, nullable=False)
    name: Mapped[str] = mapped_column(String(160), nullable=False)
    barangay: Mapped[str] = mapped_column(
        String(120), nullable=False, default="Barangay Marulas"
    )
    runoff_coeff: Mapped[float] = mapped_column(Float, nullable=False)
    drainage_rate: Mapped[float] = mapped_column(Float, nullable=False)
    geometry_json: Mapped[str] = mapped_column(Text, nullable=False)


class Scenario(Base):
    __tablename__ = "scenarios"

    scenario_id: Mapped[int] = mapped_column(
        Integer, primary_key=True, autoincrement=True
    )
    name: Mapped[str] = mapped_column(String(160), nullable=False)
    storm_source: Mapped[str] = mapped_column(String(255), nullable=False)
    start_time: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False
    )
    end_time: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    rainfall_metadata_json: Mapped[str] = mapped_column(Text, nullable=False)


class ReplayRun(Base):
    __tablename__ = "replay_runs"

    run_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    scenario_id: Mapped[int] = mapped_column(
        ForeignKey("scenarios.scenario_id"), nullable=False, index=True
    )
    status: Mapped[str] = mapped_column(String(20), nullable=False, default="idle")
    current_scenario_time: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False
    )
    started_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, default=utcnow
    )

    scenario: Mapped[Scenario] = relationship()


class WaterLevelReading(Base):
    __tablename__ = "water_level_readings"

    reading_id: Mapped[int] = mapped_column(
        BigIntPK, primary_key=True, autoincrement=True
    )
    run_id: Mapped[int] = mapped_column(
        ForeignKey("replay_runs.run_id"), nullable=False, index=True
    )
    road_section_id: Mapped[int] = mapped_column(
        ForeignKey("road_sections.road_section_id"), nullable=False, index=True
    )
    scenario_time: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, index=True
    )
    rainfall_mm: Mapped[float] = mapped_column(Float, nullable=False)
    reference_depth_cm: Mapped[float] = mapped_column(Float, nullable=False)
    raw_depth_cm: Mapped[float] = mapped_column(Float, nullable=False)
    filtered_depth_cm: Mapped[float | None] = mapped_column(Float, nullable=True)


class Forecast(Base):
    __tablename__ = "forecasts"

    forecast_id: Mapped[int] = mapped_column(
        BigIntPK, primary_key=True, autoincrement=True
    )
    run_id: Mapped[int] = mapped_column(
        ForeignKey("replay_runs.run_id"), nullable=False, index=True
    )
    road_section_id: Mapped[int] = mapped_column(
        ForeignKey("road_sections.road_section_id"), nullable=False, index=True
    )
    issue_time: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, index=True
    )
    horizon_min: Mapped[int] = mapped_column(Integer, nullable=False)
    model_name: Mapped[str] = mapped_column(String(32), nullable=False)
    q10_cm: Mapped[float | None] = mapped_column(Float, nullable=True)
    q50_cm: Mapped[float] = mapped_column(Float, nullable=False)
    q90_cm: Mapped[float | None] = mapped_column(Float, nullable=True)


class CommunityReport(Base):
    __tablename__ = "community_reports"

    report_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    run_id: Mapped[int] = mapped_column(
        ForeignKey("replay_runs.run_id"), nullable=False, index=True
    )
    road_section_id: Mapped[int] = mapped_column(
        ForeignKey("road_sections.road_section_id"), nullable=False, index=True
    )
    author_user_id: Mapped[int] = mapped_column(
        ForeignKey("users.user_id"), nullable=False, index=True
    )
    vehicle_class: Mapped[str] = mapped_column(String(40), nullable=False)
    passability_status: Mapped[str] = mapped_column(String(40), nullable=False)
    moderation_status: Mapped[str] = mapped_column(
        String(20), nullable=False, default="pending", index=True
    )
    moderation_reason: Mapped[str | None] = mapped_column(Text, nullable=True)
    observed_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False
    )
    reviewed_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True), nullable=True
    )

    author: Mapped[User] = relationship()
    road_section: Mapped[RoadSection] = relationship()


ALL_TABLES = [
    User,
    RoadSection,
    Scenario,
    ReplayRun,
    WaterLevelReading,
    Forecast,
    CommunityReport,
]
