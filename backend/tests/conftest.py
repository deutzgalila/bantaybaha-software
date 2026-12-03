"""Shared pytest fixtures for the BantayBaha API."""

from __future__ import annotations

import os
import sys
from pathlib import Path

import pytest

BACKEND_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BACKEND_ROOT))


@pytest.fixture()
def app(tmp_path):
    """Build a fresh application instance backed by a throwaway SQLite file."""
    os.environ["DATA_DIR"] = str(BACKEND_ROOT.parent / "data" / "storms")
    os.environ["JWT_SECRET_KEY"] = "test-secret-key-not-for-production-use-32b"
    from app.main import create_app

    application = create_app(database_url=f"sqlite:///{tmp_path / 'test.db'}")
    yield application


@pytest.fixture()
def client(app):
    from fastapi.testclient import TestClient

    with TestClient(app) as test_client:
        yield test_client
