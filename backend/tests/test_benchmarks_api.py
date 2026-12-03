"""Phase 4 acceptance: benchmark endpoint never fabricates metrics."""

from __future__ import annotations

import json

from tests.helpers import auth, login, make_user


def setup(app):
    make_user(app, "rex", "researcher")
    make_user(app, "rita", "reporter")
    make_user(app, "ada", "admin")


def test_benchmarks_are_researcher_only(client, app):
    setup(app)
    assert client.get("/api/benchmarks").status_code == 401
    assert client.get("/api/benchmarks", headers=auth(login(client, "rita"))).status_code == 403
    assert client.get("/api/benchmarks", headers=auth(login(client, "ada"))).status_code == 403
    assert client.get("/api/benchmarks", headers=auth(login(client, "rex"))).status_code == 200


def test_missing_artifact_returns_explicit_unavailable_state(client, app, tmp_path):
    setup(app)
    app.state.settings.model_dir = tmp_path
    body = client.get("/api/benchmarks", headers=auth(login(client, "rex"))).json()
    assert body["available"] is False
    assert body["reason"] == "not_trained"
    assert body["horizons"] == {}
    assert "mae" not in json.dumps(body).lower()


def test_real_artifact_values_are_served_verbatim(client, app, tmp_path):
    setup(app)
    metrics = {
        "available": True,
        "generated_at": "2026-01-01T00:00:00+00:00",
        "horizons": {
            "section_A": {
                "15": {
                    "quantile_gru": {"mae_cm": 1.25, "rmse_cm": 2.0, "pinball_cm": 0.6, "coverage_80": 0.81, "n": 100},
                    "persistence": {"mae_cm": 2.0, "rmse_cm": 3.0, "pinball_cm": 1.0, "coverage_80": None, "n": 100},
                    "linear_trend": {"mae_cm": 2.2, "rmse_cm": 3.1, "pinball_cm": 1.1, "coverage_80": None, "n": 100},
                }
            }
        },
    }
    (tmp_path / "benchmarks.json").write_text(json.dumps(metrics), encoding="utf-8")
    app.state.settings.model_dir = tmp_path
    body = client.get("/api/benchmarks", headers=auth(login(client, "rex"))).json()
    assert body["available"] is True
    assert body["horizons"]["section_A"]["15"]["quantile_gru"]["mae_cm"] == 1.25


def test_quantile_gru_forecasts_are_absent_when_no_model_artifact(client, app, tmp_path):
    setup(app)
    app.state.neural = None
    app.state.settings.model_dir = tmp_path
    from tests.test_replay_api import control, create_run

    run = create_run(client)
    control(client, run["run_id"], "step", minutes=120)
    section_id = client.get("/api/road-sections").json()[0]["road_section_id"]
    body = client.get(f"/api/road-sections/{section_id}/forecasts").json()
    assert body["available"] is True
    assert all(h["models"]["quantile_gru"] is None for h in body["horizons"])
