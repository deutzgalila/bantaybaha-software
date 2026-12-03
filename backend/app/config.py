"""Application settings loaded from environment / .env (never committed)."""

from __future__ import annotations

from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

REPO_ROOT = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=(".env", "../.env"),
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_name: str = "BantayBaha API"
    database_url: str = "sqlite:///./bantaybaha.db"

    jwt_secret_key: str = "dev-insecure-secret-change-before-any-deployment"
    jwt_algorithm: str = "HS256"
    jwt_expire_minutes: int = 60

    data_dir: Path = REPO_ROOT / "data" / "storms"
    model_dir: Path = REPO_ROOT / "ml" / "artifacts"

    # Replay / processing defaults (documented conceptual parameters).
    replay_tick_seconds: float = 0.4
    sensor_noise_sigma_cm: float = 0.6
    filter_window: int = 5
    filter_alpha: float = 0.3
    warmup_steps: int = 120
    forecast_interval_minutes: int = 5
    linear_trend_window: int = 15

    cors_origins: str = "http://localhost:5173,http://localhost:4173"

    @property
    def data_dir_path(self) -> Path:
        return Path(self.data_dir)

    @property
    def model_path(self) -> Path:
        return Path(self.model_dir)


@lru_cache
def get_settings() -> Settings:
    return Settings()
