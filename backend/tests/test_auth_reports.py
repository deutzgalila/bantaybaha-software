"""Phase 2 acceptance: JWT auth, every RBAC cell, moderated report visibility."""

from __future__ import annotations

from datetime import datetime, timedelta, timezone

import pytest
from sqlalchemy import select

from app.db.models import User
from app.db.session import session_scope
from app.services.security import hash_password


def register(client, username="maria", password="correct-horse-9"):
    response = client.post(
        "/api/auth/register",
        json={"username": username, "password": password, "display_name": "Maria"},
    )
    assert response.status_code == 201, response.text
    return response.json()


def auth(token: str) -> dict[str, str]:
    return {"Authorization": f"Bearer {token}"}


def make_user(app, username: str, role: str, password: str = "staff-password-9") -> None:
    with session_scope(app) as session:
        session.add(
            User(
                username=username,
                password_hash=hash_password(password),
                display_name=username.title(),
                role=role,
                is_active=True,
            )
        )


def login(client, username: str, password: str = "staff-password-9") -> str:
    response = client.post(
        "/api/auth/login", json={"username": username, "password": password}
    )
    assert response.status_code == 200, response.text
    return response.json()["access_token"]


def seed_roles(app):
    make_user(app, "rita_reporter", "reporter")
    make_user(app, "rex_researcher", "researcher")
    make_user(app, "ada_admin", "admin")


def create_run(app) -> int:
    """Insert a minimal scenario + active run for report tests."""
    from app.db.models import ReplayRun, Scenario

    with session_scope(app) as session:
        scenario = Scenario(
            name="Test storm",
            storm_source="fixture",
            start_time=datetime(2024, 7, 20, tzinfo=timezone.utc),
            end_time=datetime(2024, 7, 21, tzinfo=timezone.utc),
            rainfall_metadata_json="{}",
        )
        session.add(scenario)
        session.flush()
        run = ReplayRun(
            scenario_id=scenario.scenario_id,
            status="paused",
            current_scenario_time=datetime(2024, 7, 20, 6, tzinfo=timezone.utc),
        )
        session.add(run)
        session.flush()
        return run.run_id


# --------------------------------------------------------------------- auth


def test_register_hashes_password_and_returns_reporter_token(client, app):
    body = register(client)
    assert body["user"]["role"] == "reporter"
    assert body["user"]["username"] == "maria"
    assert body["token_type"] == "bearer"
    assert body["access_token"]

    with session_scope(app) as session:
        user = session.scalar(select(User).where(User.username == "maria"))
        assert user is not None
        assert user.password_hash != "correct-horse-9"
        assert "correct-horse-9" not in user.password_hash


def test_duplicate_username_rejected(client):
    register(client)
    response = client.post(
        "/api/auth/register",
        json={"username": "maria", "password": "another-password-9"},
    )
    assert response.status_code == 409


def test_register_rejects_short_password_and_bad_username(client):
    assert (
        client.post(
            "/api/auth/register", json={"username": "bob", "password": "short"}
        ).status_code
        == 422
    )
    assert (
        client.post(
            "/api/auth/register",
            json={"username": "no spaces", "password": "long-enough-9"},
        ).status_code
        == 422
    )


def test_register_rejects_passwords_over_bcrypt_byte_limit(client):
    response = client.post(
        "/api/auth/register",
        json={"username": "bytes", "password": "é" * 40},
    )
    assert response.status_code == 422


def test_login_rejects_wrong_password(client):
    register(client)
    response = client.post(
        "/api/auth/login", json={"username": "maria", "password": "wrong-password"}
    )
    assert response.status_code == 401


def test_me_requires_token_and_returns_profile(client, app):
    seed_roles(app)
    token = login(client, "rita_reporter")
    assert client.get("/api/auth/me").status_code == 401
    response = client.get("/api/auth/me", headers=auth(token))
    assert response.status_code == 200
    assert response.json()["username"] == "rita_reporter"
    assert response.json()["role"] == "reporter"


# ------------------------------------------------------- public map endpoints


def test_guest_can_view_public_map_and_approved_reports(client, app):
    create_run(app)
    assert client.get("/api/road-sections").status_code == 200
    assert client.get("/api/runs/active").status_code == 200
    assert client.get("/api/reports?status=approved").status_code == 200


# ------------------------------------------------------------ reports matrix


def test_guest_cannot_submit_report(client, app):
    create_run(app)
    response = client.post(
        "/api/reports",
        json={
            "road_section_id": 1,
            "vehicle_class": "sedan",
            "passability_status": "caution",
        },
    )
    assert response.status_code == 401


def test_only_reporter_can_submit_and_it_starts_pending(client, app):
    seed_roles(app)
    run_id = create_run(app)
    payload = {
        "road_section_id": 1,
        "vehicle_class": "motorcycle",
        "passability_status": "caution",
    }
    for username, expected in (
        ("rex_researcher", 403),
        ("ada_admin", 403),
    ):
        response = client.post(
            "/api/reports", json=payload, headers=auth(login(client, username))
        )
        assert response.status_code == expected, username

    response = client.post(
        "/api/reports", json=payload, headers=auth(login(client, "rita_reporter"))
    )
    assert response.status_code == 201
    body = response.json()
    assert body["moderation_status"] == "pending"
    assert body["run_id"] == run_id


def test_pending_report_is_absent_from_public_feed_and_username_hidden(client, app):
    seed_roles(app)
    create_run(app)
    token = login(client, "rita_reporter")
    created = client.post(
        "/api/reports",
        json={
            "road_section_id": 1,
            "vehicle_class": "sedan",
            "passability_status": "impassable",
        },
        headers=auth(token),
    ).json()

    public = client.get("/api/reports?status=approved")
    assert public.status_code == 200
    assert public.json() == []

    admin_token = login(client, "ada_admin")
    pending = client.get("/api/admin/reports/pending", headers=auth(admin_token))
    assert pending.status_code == 200
    assert [r["report_id"] for r in pending.json()] == [created["report_id"]]

    review = client.patch(
        f"/api/admin/reports/{created['report_id']}/review",
        json={"decision": "approved"},
        headers=auth(admin_token),
    )
    assert review.status_code == 200

    approved = client.get("/api/reports?status=approved")
    assert approved.status_code == 200
    reports = approved.json()
    assert len(reports) == 1
    assert "username" not in reports[0]
    assert "rita_reporter" not in str(approved.json())
    assert reports[0]["author_display"] == "Rita_Reporter"
    # Scenario timestamps are UTC instants, never naive local strings.
    assert reports[0]["observed_at"].endswith(("Z", "+00:00"))


def test_moderation_requires_admin_and_a_reason_is_preserved(client, app):
    seed_roles(app)
    create_run(app)
    reporter_token = login(client, "rita_reporter")
    report = client.post(
        "/api/reports",
        json={
            "road_section_id": 1,
            "vehicle_class": "truck",
            "passability_status": "passable",
        },
        headers=auth(reporter_token),
    ).json()

    for username in (None, "rita_reporter", "rex_researcher"):
        headers = auth(login(client, username)) if username else {}
        response = client.patch(
            f"/api/admin/reports/{report['report_id']}/review",
            json={"decision": "rejected"},
            headers=headers,
        )
        assert response.status_code in (401, 403)

    admin_token = login(client, "ada_admin")
    response = client.patch(
        f"/api/admin/reports/{report['report_id']}/review",
        json={"decision": "rejected", "moderation_reason": "Duplicate submission"},
        headers=auth(admin_token),
    )
    assert response.status_code == 200
    assert response.json()["moderation_status"] == "rejected"
    assert response.json()["moderation_reason"] == "Duplicate submission"
    assert client.get("/api/reports?status=approved").json() == []


def test_author_can_withdraw_own_report_but_not_someone_elses(client, app):
    seed_roles(app)
    create_run(app)
    make_user(app, "other_reporter", "reporter")
    token = login(client, "rita_reporter")
    report = client.post(
        "/api/reports",
        json={
            "road_section_id": 2,
            "vehicle_class": "suv_van",
            "passability_status": "caution",
        },
        headers=auth(token),
    ).json()

    stranger = login(client, "other_reporter")
    assert (
        client.patch(
            f"/api/reports/{report['report_id']}/withdraw", headers=auth(stranger)
        ).status_code
        == 403
    )

    response = client.patch(
        f"/api/reports/{report['report_id']}/withdraw", headers=auth(token)
    )
    assert response.status_code == 200
    assert response.json()["moderation_status"] == "withdrawn"


def test_reporter_sees_own_reports_with_statuses(client, app):
    seed_roles(app)
    create_run(app)
    token = login(client, "rita_reporter")
    client.post(
        "/api/reports",
        json={
            "road_section_id": 1,
            "vehicle_class": "sedan",
            "passability_status": "passable",
        },
        headers=auth(token),
    )
    response = client.get("/api/reports/mine", headers=auth(token))
    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["moderation_status"] == "pending"


# ---------------------------------------------------------------- admin matrix


def test_role_management_is_admin_only_and_last_admin_is_protected(client, app):
    seed_roles(app)
    assert client.patch("/api/admin/users/1/role", json={"role": "admin"}).status_code == 401

    researcher_token = login(client, "rex_researcher")
    assert (
        client.patch(
            "/api/admin/users/1/role",
            json={"role": "admin"},
            headers=auth(researcher_token),
        ).status_code
        == 403
    )

    admin_token = login(client, "ada_admin")
    users = client.get("/api/admin/users", headers=auth(admin_token))
    assert users.status_code == 200
    assert {u["username"] for u in users.json()} >= {
        "rita_reporter",
        "rex_researcher",
        "ada_admin",
    }

    admin_id = next(u["user_id"] for u in users.json() if u["username"] == "ada_admin")
    demote_self = client.patch(
        f"/api/admin/users/{admin_id}/role",
        json={"role": "reporter"},
        headers=auth(admin_token),
    )
    assert demote_self.status_code == 409

    researcher_id = next(
        u["user_id"] for u in users.json() if u["username"] == "rex_researcher"
    )
    promoted = client.patch(
        f"/api/admin/users/{researcher_id}/role",
        json={"role": "admin"},
        headers=auth(admin_token),
    )
    assert promoted.status_code == 200
    assert promoted.json()["role"] == "admin"
