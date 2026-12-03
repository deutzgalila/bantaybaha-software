"""Replay run endpoints: scenarios, creation, and Researcher controls."""

from __future__ import annotations

import asyncio
import logging

from fastapi import APIRouter, Depends, HTTPException, Request, status
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.db.models import ReplayRun, Scenario, User, WaterLevelReading
from app.db.session import get_db, session_scope
from app.schemas import RunControl, RunCreate
from app.services.replay import advance_run, reset_run
from app.services.runs import find_active_run, visible_run
from app.services.scenarios import as_utc, scenario_payload
from app.services.security import require_roles

logger = logging.getLogger("bantaybaha.replay")
router = APIRouter(prefix="/api", tags=["replay"])


def run_payload(db: Session, run: ReplayRun, warmup_steps: int) -> dict:
    scenario = db.get(Scenario, run.scenario_id)
    minutes = db.scalar(
        select(func.count(func.distinct(WaterLevelReading.scenario_time))).where(
            WaterLevelReading.run_id == run.run_id
        )
    ) or 0
    return {
        "run_id": run.run_id,
        "scenario_id": run.scenario_id,
        "scenario_name": scenario.name if scenario else None,
        "storm_source": scenario.storm_source if scenario else None,
        "status": run.status,
        "current_scenario_time": as_utc(run.current_scenario_time),
        "started_at": as_utc(run.started_at),
        "scenario_start_time": as_utc(scenario.start_time) if scenario else None,
        "scenario_end_time": as_utc(scenario.end_time) if scenario else None,
        "minutes_replayed": int(minutes),
        "warmup": int(minutes) < warmup_steps,
        "warmup_remaining_minutes": max(0, warmup_steps - int(minutes)),
    }


@router.get("/scenarios")
def list_scenarios(
    user: User = Depends(require_roles("researcher")), db: Session = Depends(get_db)
) -> list[dict]:
    scenarios = db.scalars(select(Scenario).order_by(Scenario.start_time)).all()
    return [scenario_payload(scenario) for scenario in scenarios]


@router.get("/runs/active")
def active_run(request: Request, db: Session = Depends(get_db)) -> dict:
    settings = request.app.state.settings
    run = visible_run(db)
    if run is None:
        return {"run": None}
    return {"run": run_payload(db, run, settings.warmup_steps)}


@router.post("/runs", status_code=status.HTTP_201_CREATED)
def create_run(
    payload: RunCreate,
    request: Request,
    user: User = Depends(require_roles("researcher")),
    db: Session = Depends(get_db),
) -> dict:
    settings = request.app.state.settings
    scenario = db.get(Scenario, payload.scenario_id)
    if scenario is None:
        raise HTTPException(status_code=404, detail="Storm scenario not found")

    running = db.scalars(
        select(ReplayRun).where(ReplayRun.status == "running").limit(1)
    ).first()
    if running is not None:
        raise HTTPException(
            status_code=409,
            detail="A replay is already running — pause it before starting another",
        )

    run = ReplayRun(
        scenario_id=scenario.scenario_id,
        status="idle",
        current_scenario_time=as_utc(scenario.start_time),
    )
    db.add(run)
    db.commit()
    db.refresh(run)
    return run_payload(db, run, settings.warmup_steps)


def _cancel_task(request: Request, run_id: int) -> None:
    task = request.app.state.replay_tasks.pop(run_id, None)
    if task is not None:
        task.cancel()


def _schedule_play(request: Request, run_id: int) -> None:
    app = request.app
    settings = app.state.settings

    async def loop() -> None:
        while True:
            await asyncio.sleep(settings.replay_tick_seconds)
            try:
                with session_scope(app) as session:
                    run = session.get(ReplayRun, run_id)
                    if run is None or run.status != "running":
                        break
                    advance_run(
                        session, run, 1, settings, neural=app.state.neural
                    )
                    if run.status == "completed":
                        break
            except asyncio.CancelledError:
                raise
            except Exception:  # pragma: no cover - background safety net
                logger.exception("Replay loop failed for run %s", run_id)
                break

    existing = app.state.replay_tasks.pop(run_id, None)
    if existing is not None:
        existing.cancel()
    app.state.replay_tasks[run_id] = asyncio.create_task(loop())


@router.post("/runs/{run_id}/control")
async def control_run(
    run_id: int,
    payload: RunControl,
    request: Request,
    user: User = Depends(require_roles("researcher")),
    db: Session = Depends(get_db),
) -> dict:
    settings = request.app.state.settings
    run = db.get(ReplayRun, run_id)
    if run is None:
        raise HTTPException(status_code=404, detail="Replay run not found")

    if payload.action == "reset":
        _cancel_task(request, run_id)
        new_run = reset_run(db, run)
        return run_payload(db, new_run, settings.warmup_steps)

    if run.status == "completed":
        raise HTTPException(status_code=409, detail="This replay run has completed")

    if payload.action == "play":
        other_running = db.scalars(
            select(ReplayRun).where(
                ReplayRun.status == "running", ReplayRun.run_id != run.run_id
            )
        ).first()
        if other_running is not None:
            raise HTTPException(
                status_code=409, detail="Another replay run is already playing"
            )
        run.status = "running"
        db.commit()
        _schedule_play(request, run.run_id)
    elif payload.action == "pause":
        run.status = "paused"
        db.commit()
        _cancel_task(request, run_id)
    elif payload.action == "step":
        _cancel_task(request, run_id)
        advance_run(db, run, payload.minutes, settings, neural=request.app.state.neural)
        db.refresh(run)

    return run_payload(db, run, settings.warmup_steps)
