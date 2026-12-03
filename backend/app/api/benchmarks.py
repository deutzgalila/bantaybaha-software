"""Offline held-out benchmark results (read-only; no fabricated metrics)."""

from __future__ import annotations

import json

from fastapi import APIRouter, Depends, Request
from sqlalchemy.orm import Session

from app.db.models import User
from app.services.security import require_roles

router = APIRouter(prefix="/api", tags=["benchmarks"])


@router.get("/benchmarks")
def benchmarks(
    request: Request,
    user: User = Depends(require_roles("researcher")),
) -> dict:
    model_dir = request.app.state.settings.model_path
    path = model_dir / "benchmarks.json"
    if not path.exists():
        return {
            "available": False,
            "reason": "not_trained",
            "detail": "No verified benchmark artifact exists yet. Run the offline training command.",
            "horizons": {},
        }
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return {
            "available": False,
            "reason": "invalid_artifact",
            "detail": "Benchmark artifact could not be parsed.",
            "horizons": {},
        }
    payload["available"] = True
    return payload
