"""BantayBaha FastAPI application factory."""

from __future__ import annotations

from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import sessionmaker

from app.api import admin, auth, benchmarks, health, reports, road_sections, runs
from app.config import REPO_ROOT, Settings
from app.db.base import Base
from app.db.seed import seed_road_sections
from app.db.session import build_engine, session_scope
from app.services.forecasting import NeuralForecaster
from app.services.scenarios import seed_scenarios


@asynccontextmanager
async def _lifespan(app: FastAPI):
    yield
    for task in list(app.state.replay_tasks.values()):
        task.cancel()


def create_app(database_url: str | None = None) -> FastAPI:
    settings = Settings()
    if database_url:
        settings.database_url = database_url

    app = FastAPI(title=settings.app_name, version="0.1.0", lifespan=_lifespan)
    app.state.settings = settings
    app.state.replay_tasks = {}
    app.state.neural = NeuralForecaster(settings.model_path)

    engine = build_engine(settings.database_url)
    Base.metadata.create_all(engine)
    app.state.engine = engine
    app.state.session_factory = sessionmaker(bind=engine, expire_on_commit=False)

    with session_scope(app) as session:
        seed_road_sections(session)
        seed_scenarios(session, settings.data_dir_path)

    origins = [origin.strip() for origin in settings.cors_origins.split(",") if origin]
    app.add_middleware(
        CORSMiddleware,
        allow_origins=origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.include_router(health.router)
    app.include_router(auth.router)
    app.include_router(road_sections.router)
    app.include_router(runs.router)
    app.include_router(reports.router)
    app.include_router(admin.router)
    app.include_router(benchmarks.router)

    _mount_frontend(app)
    return app


def _mount_frontend(app: FastAPI) -> None:
    """Serve the built SPA from the same origin when it exists (Q60)."""
    dist = REPO_ROOT / "frontend" / "dist"
    if not dist.exists():
        return

    assets = dist / "assets"
    if assets.exists():
        app.mount("/assets", StaticFiles(directory=assets), name="assets")

    @app.get("/{full_path:path}", include_in_schema=False)
    def spa(full_path: str):  # pragma: no cover - exercised in integration only
        if full_path.startswith("api/"):
            raise HTTPException(status_code=404, detail="Not Found")
        candidate = (dist / full_path).resolve()
        if full_path and candidate.is_file() and dist.resolve() in candidate.parents:
            return FileResponse(candidate)
        return FileResponse(dist / "index.html")
