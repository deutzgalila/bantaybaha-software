"""Phase 3 acceptance: storm scenarios, deterministic replay, warm-up, run isolation."""

from __future__ import annotations

from sqlalchemy import func, select

from app.db.models import Forecast, ReplayRun, RoadSection, WaterLevelReading
from app.db.session import session_scope
from tests.helpers import auth, login, make_user


def setup_users(app):
    make_user(app, "rex", "researcher")
    make_user(app, "rita", "reporter")
    make_user(app, "ada", "admin")


def researcher_headers(client) -> dict[str, str]:
    return auth(login(client, "rex"))


def create_run(client, scenario_id: int | None = None) -> dict:
    scenarios = client.get("/api/scenarios", headers=researcher_headers(client))
    assert scenarios.status_code == 200, scenarios.text
    chosen = scenario_id or scenarios.json()[0]["scenario_id"]
    response = client.post(
        "/api/runs", json={"scenario_id": chosen}, headers=researcher_headers(client)
    )
    assert response.status_code == 201, response.text
    return response.json()


def control(client, run_id: int, action: str, **extra) -> dict:
    response = client.post(
        f"/api/runs/{run_id}/control",
        json={"action": action, **extra},
        headers=researcher_headers(client),
    )
    assert response.status_code == 200, response.text
    return response.json()


def section_ids(client) -> list[int]:
    return [s["road_section_id"] for s in client.get("/api/road-sections").json()]


# --------------------------------------------------------------- scenarios


def test_scenarios_are_researcher_only(client, app):
    setup_users(app)
    assert client.get("/api/scenarios").status_code == 401
    assert (
        client.get("/api/scenarios", headers=auth(login(client, "rita"))).status_code
        == 403
    )
    assert (
        client.get("/api/scenarios", headers=auth(login(client, "ada"))).status_code
        == 403
    )
    response = client.get("/api/scenarios", headers=researcher_headers(client))
    assert response.status_code == 200
    scenarios = response.json()
    assert len(scenarios) >= 5
    assert all(s["name"] and s["storm_source"] for s in scenarios)


def test_run_creation_is_researcher_only(client, app):
    setup_users(app)
    scenario_id = client.get("/api/scenarios", headers=researcher_headers(client)).json()[0][
        "scenario_id"
    ]
    payload = {"scenario_id": scenario_id}
    assert client.post("/api/runs", json=payload).status_code == 401
    assert (
        client.post("/api/runs", json=payload, headers=auth(login(client, "rita"))).status_code
        == 403
    )
    assert (
        client.post("/api/runs", json=payload, headers=auth(login(client, "ada"))).status_code
        == 403
    )


# ------------------------------------------------------------------ replay


def test_step_produces_readings_for_both_sections(client, app):
    setup_users(app)
    run = create_run(client)
    assert run["status"] == "idle"
    assert run["warmup"] is True
    assert run["minutes_replayed"] == 0

    run = control(client, run["run_id"], "step", minutes=1)
    assert run["minutes_replayed"] == 1
    for section_id in section_ids(client):
        readings = client.get(f"/api/road-sections/{section_id}/readings")
        assert readings.status_code == 200
        body = readings.json()
        assert len(body["readings"]) == 1
        assert body["readings"][0]["reference_depth_cm"] >= 0
        assert body["readings"][0]["filtered_depth_cm"] >= 0


def test_forecasts_are_unavailable_during_the_first_119_minutes(client, app):
    setup_users(app)
    run = create_run(client)
    control(client, run["run_id"], "step", minutes=119)
    active = client.get("/api/runs/active").json()["run"]
    assert active["warmup"] is True
    assert active["warmup_remaining_minutes"] == 1

    for section_id in section_ids(client):
        response = client.get(f"/api/road-sections/{section_id}/forecasts")
        body = response.json()
        assert body["available"] is False
        assert body["reason"] == "warmup"
        assert body["horizons"] == []


def test_forecasts_appear_at_minute_120_with_baselines(client, app):
    setup_users(app)
    run = create_run(client)
    control(client, run["run_id"], "step", minutes=120)
    active = client.get("/api/runs/active").json()["run"]
    assert active["warmup"] is False

    for section_id in section_ids(client):
        body = client.get(f"/api/road-sections/{section_id}/forecasts").json()
        assert body["available"] is True
        assert [h["horizon_min"] for h in body["horizons"]] == [15, 30, 45, 60]
        for horizon in body["horizons"]:
            persistence = horizon["models"]["persistence"]
            linear = horizon["models"]["linear_trend"]
            assert persistence is not None and persistence["q50"] >= 0
            assert linear is not None and linear["q50"] >= 0
            # Point baselines never receive invented intervals.
            assert persistence["q10"] is None
            assert persistence["q90"] is None
            # The committed verified artifact must drive real, ordered quantiles.
            gru = horizon["models"]["quantile_gru"]
            assert gru is not None
            assert 0 <= gru["q10"] <= gru["q50"] <= gru["q90"]


def test_restart_creates_a_new_run_and_preserves_prior_readings(client, app):
    setup_users(app)
    first = create_run(client)
    control(client, first["run_id"], "step", minutes=10)

    second = control(client, first["run_id"], "reset")
    assert second["run_id"] != first["run_id"]
    assert second["status"] == "paused"
    assert second["minutes_replayed"] == 0

    with session_scope(app) as session:
        old = session.get(ReplayRun, first["run_id"])
        assert old.status == "completed"
        old_count = session.scalar(
            select(func.count(WaterLevelReading.reading_id)).where(
                WaterLevelReading.run_id == first["run_id"]
            )
        )
        new_count = session.scalar(
            select(func.count(WaterLevelReading.reading_id)).where(
                WaterLevelReading.run_id == second["run_id"]
            )
        )
        assert old_count == 20  # 10 minutes x 2 sections survive untouched
        assert new_count == 0


def test_replay_is_deterministic_across_runs_of_the_same_scenario(client, app):
    setup_users(app)
    first = create_run(client)
    control(client, first["run_id"], "step", minutes=6)
    second = control(client, first["run_id"], "reset")
    control(client, second["run_id"], "step", minutes=6)

    with session_scope(app) as session:
        section_id = session.scalar(select(RoadSection.road_section_id).where(RoadSection.code == "A"))

        def series(run_id: int):
            rows = session.scalars(
                select(WaterLevelReading)
                .where(
                    WaterLevelReading.run_id == run_id,
                    WaterLevelReading.road_section_id == section_id,
                )
                .order_by(WaterLevelReading.scenario_time)
            ).all()
            return [(r.reference_depth_cm, r.raw_depth_cm, r.filtered_depth_cm) for r in rows]

        assert series(first["run_id"]) == series(second["run_id"])


def test_play_and_pause_control_status(client, app):
    setup_users(app)
    app.state.settings.replay_tick_seconds = 60.0
    run = create_run(client)
    played = control(client, run["run_id"], "play")
    assert played["status"] == "running"
    paused = control(client, run["run_id"], "pause")
    assert paused["status"] == "paused"


def test_only_one_replay_may_run_at_a_time(client, app):
    setup_users(app)
    app.state.settings.replay_tick_seconds = 60.0
    first = create_run(client)
    control(client, first["run_id"], "play")

    scenarios = client.get("/api/scenarios", headers=researcher_headers(client)).json()
    response = client.post(
        "/api/runs",
        json={"scenario_id": scenarios[1]["scenario_id"]},
        headers=researcher_headers(client),
    )
    assert response.status_code == 409
    control(client, first["run_id"], "pause")
    retry = client.post(
        "/api/runs",
        json={"scenario_id": scenarios[1]["scenario_id"]},
        headers=researcher_headers(client),
    )
    assert retry.status_code == 201


def test_forecast_rows_are_run_and_section_isolated(client, app):
    setup_users(app)
    run = create_run(client)
    control(client, run["run_id"], "step", minutes=120)
    with session_scope(app) as session:
        run_ids = set(session.scalars(select(Forecast.run_id)).all())
        assert run_ids == {run["run_id"]}
        models = set(session.scalars(select(Forecast.model_name)).all())
        assert {"persistence", "linear_trend"} <= models


def test_completed_run_remains_visible_but_accepts_no_new_reports(client, app):
    setup_users(app)
    run = create_run(client)
    control(client, run["run_id"], "step", minutes=2)

    with session_scope(app) as session:
        stored = session.get(ReplayRun, run["run_id"])
        stored.status = "completed"

    active = client.get("/api/runs/active").json()["run"]
    assert active["run_id"] == run["run_id"]
    assert active["status"] == "completed"
    assert client.get("/api/road-sections").json()[0]["current_depth_cm"] is not None

    response = client.post(
        "/api/reports",
        json={
            "road_section_id": 1,
            "vehicle_class": "sedan",
            "passability_status": "passable",
        },
        headers=auth(login(client, "rita")),
    )
    assert response.status_code == 409
