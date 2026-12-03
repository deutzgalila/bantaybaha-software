"""Replay-run lookup helpers shared by public endpoints."""

from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db.models import ReplayRun

ACTIVE_STATUSES = ("idle", "running", "paused")


def find_active_run(db: Session) -> ReplayRun | None:
    """Return the most recent non-completed run, if any."""
    return db.scalars(
        select(ReplayRun)
        .where(ReplayRun.status.in_(ACTIVE_STATUSES))
        .order_by(ReplayRun.run_id.desc())
        .limit(1)
    ).first()


def visible_run(db: Session) -> ReplayRun | None:
    """Public map view: the active run, else the most recently completed run."""
    active = find_active_run(db)
    if active is not None:
        return active
    return db.scalars(
        select(ReplayRun).order_by(ReplayRun.run_id.desc()).limit(1)
    ).first()


def latest_run(db: Session) -> ReplayRun | None:
    return db.scalars(
        select(ReplayRun).order_by(ReplayRun.run_id.desc()).limit(1)
    ).first()
