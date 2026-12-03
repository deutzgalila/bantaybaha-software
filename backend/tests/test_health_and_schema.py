"""Phase 1 acceptance: health endpoint, exact 7-table schema, seeded road sections."""

from __future__ import annotations

import json

from sqlalchemy import inspect

EXPECTED_TABLES = {
    "users",
    "road_sections",
    "scenarios",
    "replay_runs",
    "water_level_readings",
    "forecasts",
    "community_reports",
}

EXPECTED_COLUMNS = {
    "users": {
        "user_id",
        "username",
        "password_hash",
        "display_name",
        "role",
        "is_active",
        "created_at",
    },
    "road_sections": {
        "road_section_id",
        "code",
        "name",
        "barangay",
        "runoff_coeff",
        "drainage_rate",
        "geometry_json",
    },
    "scenarios": {
        "scenario_id",
        "name",
        "storm_source",
        "start_time",
        "end_time",
        "rainfall_metadata_json",
    },
    "replay_runs": {
        "run_id",
        "scenario_id",
        "status",
        "current_scenario_time",
        "started_at",
    },
    "water_level_readings": {
        "reading_id",
        "run_id",
        "road_section_id",
        "scenario_time",
        "rainfall_mm",
        "reference_depth_cm",
        "raw_depth_cm",
        "filtered_depth_cm",
    },
    "forecasts": {
        "forecast_id",
        "run_id",
        "road_section_id",
        "issue_time",
        "horizon_min",
        "model_name",
        "q10_cm",
        "q50_cm",
        "q90_cm",
    },
    "community_reports": {
        "report_id",
        "run_id",
        "road_section_id",
        "author_user_id",
        "vehicle_class",
        "passability_status",
        "moderation_status",
        "moderation_reason",
        "observed_at",
        "reviewed_at",
    },
}


def test_health_returns_ok(client):
    response = client.get("/api/health")
    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "ok"
    assert body["database"] == "ok"


def test_database_has_exactly_the_seven_specified_tables(app):
    from app.db.models import Base
    from app.db.session import get_engine

    engine = get_engine(app)
    tables = set(inspect(engine).get_table_names())
    assert tables == EXPECTED_TABLES
    for table, columns in EXPECTED_COLUMNS.items():
        actual = {column["name"] for column in inspect(engine).get_columns(table)}
        missing = columns - actual
        assert not missing, f"{table} missing columns: {sorted(missing)}"
    assert {
        "users",
        "road_sections",
        "scenarios",
        "replay_runs",
        "water_level_readings",
        "forecasts",
        "community_reports",
    } == set(Base.metadata.tables)


def test_readings_and_forecasts_are_isolated_by_run_and_road_section(app):
    from sqlalchemy import inspect

    from app.db.session import get_engine

    engine = get_engine(app)
    reading_fks = {
        fk["referred_table"]
        for fk in inspect(engine).get_foreign_keys("water_level_readings")
    }
    forecast_fks = {
        fk["referred_table"]
        for fk in inspect(engine).get_foreign_keys("forecasts")
    }
    assert {"replay_runs", "road_sections"} <= reading_fks
    assert {"replay_runs", "road_sections"} <= forecast_fks


def test_road_sections_endpoint_returns_two_marulas_corridors(client):
    response = client.get("/api/road-sections")
    assert response.status_code == 200
    sections = response.json()
    assert len(sections) == 2
    assert [s["code"] for s in sections] == ["A", "B"]
    for section in sections:
        assert section["barangay"] == "Barangay Marulas"
        geometry = json.loads(section["geometry_json"])
        assert geometry["type"] == "LineString"
        assert len(geometry["coordinates"]) >= 2
        for lon, lat in geometry["coordinates"]:
            assert 120.9 < lon < 121.05
            assert 14.6 < lat < 14.75
        # No active replay yet: depth is unknown, never a fabricated zero.
        assert section["current_depth_cm"] is None
        assert section["passability"]["color"] == "gray"
        assert section["passability"]["status"] == "unavailable"
