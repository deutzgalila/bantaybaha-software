"""Small API test helpers shared across phases."""

from __future__ import annotations

from app.db.models import User
from app.db.session import session_scope
from app.services.security import hash_password

DEFAULT_PASSWORD = "staff-password-9"


def make_user(app, username: str, role: str, password: str = DEFAULT_PASSWORD) -> int:
    with session_scope(app) as session:
        user = User(
            username=username,
            password_hash=hash_password(password),
            display_name=username.title(),
            role=role,
            is_active=True,
        )
        session.add(user)
        session.flush()
        return user.user_id


def login(client, username: str, password: str = DEFAULT_PASSWORD) -> str:
    response = client.post(
        "/api/auth/login", json={"username": username, "password": password}
    )
    assert response.status_code == 200, response.text
    return response.json()["access_token"]


def auth(token: str) -> dict[str, str]:
    return {"Authorization": f"Bearer {token}"}
