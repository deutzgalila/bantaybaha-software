"""Archived storm scenario loading and seeding (SPECS.md §4.1, §8.1)."""

from __future__ import annotations

import csv
import json
from datetime import datetime, timedelta, timezone
from functools import lru_cache
from pathlib import Path

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db.models import Scenario
from app.services.hydrology import split_hourly_rainfall

STORM_SOURCE = "Open-Meteo Historical Weather API (ERA5 reanalysis)"


def as_utc(value: datetime) -> datetime:
    """Normalize stored timestamps to aware UTC (SQLite drops tzinfo)."""
    if value.tzinfo is None:
        return value.replace(tzinfo=timezone.utc)
    return value.astimezone(timezone.utc)


def parse_storm_time(value: str) -> datetime:
    """CSV timestamps are local +08:00; store canonical UTC internally."""
    parsed = datetime.fromisoformat(value)
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=timezone(timedelta(hours=8)))
    return parsed.astimezone(timezone.utc)


@lru_cache(maxsize=256)
def _read_csv(path_str: str, mtime: float) -> tuple[tuple[datetime, float], ...]:
    path = Path(path_str)
    rows: list[tuple[datetime, float]] = []
    with path.open(newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            rows.append((parse_storm_time(row["time"]), max(0.0, float(row["precipitation_mm"]))))
    return tuple(rows)


def read_hourly_series(path: Path) -> list[tuple[datetime, float]]:
    return list(_read_csv(str(path), path.stat().st_mtime))


def load_manifest(data_dir: Path) -> dict:
    path = Path(data_dir) / "manifest.json"
    if not path.exists():
        return {"events": []}
    return json.loads(path.read_text(encoding="utf-8"))


def seed_scenarios(session: Session, data_dir: Path) -> None:
    manifest = load_manifest(data_dir)
    existing = set(session.scalars(select(Scenario.name)).all())
    for event in manifest.get("events", []):
        if event["name"] in existing:
            continue
        start = parse_storm_time(event["start_time"])
        end = parse_storm_time(event["end_time"]) + timedelta(hours=1)
        metadata = {
            "slug": event["slug"],
            "file": event["file"],
            "hours": event["hours"],
            "total_mm": event["total_mm"],
            "peak_hourly_mm": event["peak_hourly_mm"],
            "latitude": manifest.get("latitude"),
            "longitude": manifest.get("longitude"),
            "source": manifest.get("source"),
            "retrieved_at": manifest.get("fetched_at"),
            "note": "Hourly totals uniformly allocated to synthetic minutes.",
        }
        session.add(
            Scenario(
                name=event["name"],
                storm_source=STORM_SOURCE,
                start_time=start,
                end_time=end,
                rainfall_metadata_json=json.dumps(metadata),
            )
        )
    session.commit()


def scenario_metadata(scenario: Scenario) -> dict:
    try:
        return json.loads(scenario.rainfall_metadata_json or "{}")
    except json.JSONDecodeError:
        return {}


def hourly_totals(scenario: Scenario, data_dir: Path) -> list[float]:
    metadata = scenario_metadata(scenario)
    filename = metadata.get("file")
    if not filename:
        return []
    path = Path(data_dir) / filename
    if not path.exists():
        return []
    return [value for _, value in read_hourly_series(path)]


def minute_rainfall(scenario: Scenario, data_dir: Path) -> list[float]:
    return split_hourly_rainfall(hourly_totals(scenario, data_dir))


def scenario_payload(scenario: Scenario) -> dict:
    metadata = scenario_metadata(scenario)
    start = as_utc(scenario.start_time)
    end = as_utc(scenario.end_time)
    return {
        "scenario_id": scenario.scenario_id,
        "name": scenario.name,
        "storm_source": scenario.storm_source,
        "start_time": start,
        "end_time": end,
        "duration_minutes": int((end - start).total_seconds() // 60),
        "total_mm": metadata.get("total_mm"),
        "peak_hourly_mm": metadata.get("peak_hourly_mm"),
        "slug": metadata.get("slug"),
        "latitude": metadata.get("latitude"),
        "longitude": metadata.get("longitude"),
    }
