"""Public road-section endpoints: sections, minute history, forecast fan."""

from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, Query, Request
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.db.models import Forecast, ReplayRun, RoadSection, WaterLevelReading
from app.db.session import get_db
from app.services.classification import classify_depth
from app.services.runs import visible_run
from app.services.scenarios import as_utc

router = APIRouter(prefix="/api", tags=["public-map"])

HORIZONS = (15, 30, 45, 60)
MODELS = ("quantile_gru", "persistence", "linear_trend")


def _latest_readings(db: Session, run: ReplayRun | None) -> dict[int, float | None]:
    """One indexed lookup per corridor instead of scanning the whole run."""
    if run is None:
        return {}
    sections = db.scalars(select(RoadSection)).all()
    latest: dict[int, float | None] = {}
    for section in sections:
        row = db.scalars(
            select(WaterLevelReading)
            .where(
                WaterLevelReading.run_id == run.run_id,
                WaterLevelReading.road_section_id == section.road_section_id,
            )
            .order_by(
                WaterLevelReading.scenario_time.desc(),
                WaterLevelReading.reading_id.desc(),
            )
            .limit(1)
        ).first()
        latest[section.road_section_id] = row.filtered_depth_cm if row else None
    return latest


def _minutes(db: Session, run: ReplayRun) -> int:
    value = db.scalar(
        select(func.count(func.distinct(WaterLevelReading.scenario_time))).where(
            WaterLevelReading.run_id == run.run_id
        )
    )
    return int(value or 0)


@router.get("/road-sections")
def list_road_sections(db: Session = Depends(get_db)) -> list[dict]:
    sections = db.scalars(select(RoadSection).order_by(RoadSection.code)).all()
    run = visible_run(db)
    latest = _latest_readings(db, run)
    payload = []
    for section in sections:
        depth = latest.get(section.road_section_id)
        payload.append(
            {
                "road_section_id": section.road_section_id,
                "code": section.code,
                "name": section.name,
                "barangay": section.barangay,
                "runoff_coeff": section.runoff_coeff,
                "drainage_rate": section.drainage_rate,
                "geometry_json": section.geometry_json,
                "current_depth_cm": depth,
                "passability": classify_depth(depth),
                "active_run_id": run.run_id if run else None,
            }
        )
    return payload


@router.get("/road-sections/{section_id}/readings")
def section_readings(
    section_id: int,
    request: Request,
    limit: int = Query(default=240, ge=1, le=1440),
    db: Session = Depends(get_db),
) -> dict:
    settings = request.app.state.settings
    section = db.get(RoadSection, section_id)
    if section is None:
        raise HTTPException(status_code=404, detail="Road section not found")
    run = visible_run(db)
    if run is None:
        return {
            "run_id": None,
            "road_section_id": section_id,
            "warmup": True,
            "minutes_replayed": 0,
            "readings": [],
            "latest": None,
        }

    rows = db.scalars(
        select(WaterLevelReading)
        .where(
            WaterLevelReading.run_id == run.run_id,
            WaterLevelReading.road_section_id == section_id,
        )
        .order_by(WaterLevelReading.scenario_time.desc(), WaterLevelReading.reading_id.desc())
        .limit(limit)
    ).all()
    rows.reverse()
    minutes = _minutes(db, run)
    readings = [
        {
            "scenario_time": as_utc(row.scenario_time),
            "rainfall_mm": row.rainfall_mm,
            "reference_depth_cm": row.reference_depth_cm,
            "raw_depth_cm": row.raw_depth_cm,
            "filtered_depth_cm": row.filtered_depth_cm,
        }
        for row in rows
    ]
    latest = readings[-1] if readings else None
    return {
        "run_id": run.run_id,
        "road_section_id": section_id,
        "warmup": minutes < settings.warmup_steps,
        "minutes_replayed": minutes,
        "readings": readings,
        "latest": latest,
        "latest_passability": classify_depth(
            latest["filtered_depth_cm"] if latest else None
        ),
    }


@router.get("/road-sections/{section_id}/forecasts")
def section_forecasts(
    section_id: int,
    request: Request,
    db: Session = Depends(get_db),
) -> dict:
    settings = request.app.state.settings
    section = db.get(RoadSection, section_id)
    if section is None:
        raise HTTPException(status_code=404, detail="Road section not found")
    run = visible_run(db)
    if run is None:
        return {
            "run_id": None,
            "road_section_id": section_id,
            "available": False,
            "reason": "no_run",
            "horizons": [],
        }

    minutes = _minutes(db, run)
    base = {
        "run_id": run.run_id,
        "road_section_id": section_id,
        "available": False,
        "reason": "warmup",
        "warmup": True,
        "minutes_replayed": minutes,
        "warmup_remaining_minutes": max(0, settings.warmup_steps - minutes),
        "issue_time": None,
        "horizons": [],
    }
    if minutes < settings.warmup_steps:
        return base

    latest_issue = db.scalar(
        select(func.max(Forecast.issue_time)).where(
            Forecast.run_id == run.run_id,
            Forecast.road_section_id == section_id,
        )
    )
    if latest_issue is None:
        return {**base, "reason": "not_issued", "warmup": False}

    rows = db.scalars(
        select(Forecast).where(
            Forecast.run_id == run.run_id,
            Forecast.road_section_id == section_id,
            Forecast.issue_time == latest_issue,
        )
    ).all()
    by_model = {(row.model_name, row.horizon_min): row for row in rows}

    horizons = []
    for horizon in HORIZONS:
        models: dict[str, dict | None] = {}
        for model in MODELS:
            row = by_model.get((model, horizon))
            models[model] = (
                None
                if row is None
                else {"q10": row.q10_cm, "q50": row.q50_cm, "q90": row.q90_cm}
            )
        median = models["quantile_gru"] or models["persistence"]
        horizons.append(
            {
                "horizon_min": horizon,
                "models": models,
                "median_passability": classify_depth(
                    median["q50"] if median else None
                ),
            }
        )

    return {
        **base,
        "available": True,
        "reason": "ok",
        "warmup": False,
        "warmup_remaining_minutes": 0,
        "issue_time": as_utc(latest_issue),
        "horizons": horizons,
    }
