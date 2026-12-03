"""Dataset construction shared by offline training and the live pipeline.

Targets are simulated reference depths; predictors see only filtered
observation history and *completed* archived hourly rainfall. Whole storms are
partitioned before any window is formed, so no window from one storm can leak
into another split.
"""

from __future__ import annotations

from collections.abc import Sequence

import numpy as np

from app.services.filtering import filter_readings
from app.services.hydrology import (
    add_measurement_noise,
    simulate_depths,
    split_hourly_rainfall,
)

WINDOW = 120
HORIZONS: tuple[int, ...] = (15, 30, 45, 60)
QUANTILES: tuple[float, ...] = (0.10, 0.50, 0.90)
ISSUE_INTERVAL = 5


def completed_hour_rate(rainfall_minutes: Sequence[float], minute_index: int) -> float:
    """Per-minute rate of the most recent *completed* hour (0 in hour 0)."""
    hour = minute_index // 60
    if hour <= 0:
        return 0.0
    previous_hour_start = (hour - 1) * 60
    if previous_hour_start >= len(rainfall_minutes):
        return 0.0
    return float(rainfall_minutes[previous_hour_start])


def build_feature_matrix(
    filtered_a: Sequence[float],
    filtered_b: Sequence[float],
    rainfall_minutes: Sequence[float],
    issue_index: int,
    window: int = WINDOW,
) -> np.ndarray:
    if issue_index < window - 1:
        raise ValueError("a full two-hour window is required")
    if len(filtered_a) <= issue_index or len(filtered_b) <= issue_index:
        raise ValueError("filtered history does not cover the issue index")

    start = issue_index - window + 1
    depth_a = np.asarray(filtered_a[start : issue_index + 1], dtype=np.float32)
    depth_b = np.asarray(filtered_b[start : issue_index + 1], dtype=np.float32)
    rain = np.asarray(
        [
            completed_hour_rate(rainfall_minutes, minute)
            for minute in range(start, issue_index + 1)
        ],
        dtype=np.float32,
    )
    return np.stack([depth_a, depth_b, rain], axis=1)


def fit_channel_stats(matrices: Sequence[np.ndarray]) -> dict[str, list[float]]:
    stacked = np.concatenate([matrix.reshape(-1, matrix.shape[-1]) for matrix in matrices], axis=0)
    mean = stacked.mean(axis=0)
    std = stacked.std(axis=0)
    std = np.where(std < 1e-6, 1.0, std)
    return {"mean": mean.tolist(), "std": std.tolist()}


def normalize(matrix: np.ndarray, stats: dict[str, list[float]]) -> np.ndarray:
    mean = np.asarray(stats["mean"], dtype=np.float32)
    std = np.asarray(stats["std"], dtype=np.float32)
    return (matrix - mean) / std


def simulate_observations(
    hourly_totals: Sequence[float],
    section_code: str,
    runoff_coeff: float,
    drainage_rate: float,
    delta: float,
    sigma: float = 0.6,
    seed: int = 7,
) -> dict[str, list[float]]:
    rainfall = split_hourly_rainfall(hourly_totals)
    reference = simulate_depths(rainfall, runoff_coeff, drainage_rate, delta)
    raw = add_measurement_noise(reference, sigma=sigma, seed=seed)
    filtered = filter_readings(raw, window=5, alpha=0.3)
    return {
        "rainfall_minutes": rainfall,
        "reference": reference,
        "raw": raw,
        "filtered": filtered,
    }


def build_windows(
    reference_a: Sequence[float],
    reference_b: Sequence[float],
    filtered_a: Sequence[float],
    filtered_b: Sequence[float],
    rainfall_minutes: Sequence[float],
    issue_interval: int = ISSUE_INTERVAL,
    window: int = WINDOW,
) -> tuple[np.ndarray, np.ndarray, list[int]]:
    features: list[np.ndarray] = []
    targets: list[np.ndarray] = []
    indices: list[int] = []
    total = len(reference_a)
    for issue_index in range(window - 1, total, issue_interval):
        if issue_index + max(HORIZONS) >= total:
            break
        features.append(
            build_feature_matrix(
                filtered_a, filtered_b, rainfall_minutes, issue_index, window
            )
        )
        target = np.zeros((2, len(HORIZONS), len(QUANTILES)), dtype=np.float32)
        for section_index, reference in enumerate((reference_a, reference_b)):
            for horizon_index, horizon in enumerate(HORIZONS):
                value = float(reference[issue_index + horizon])
                target[section_index, horizon_index, :] = value
        targets.append(target)
        indices.append(issue_index)
    if not features:
        return (
            np.empty((0, window, 3), dtype=np.float32),
            np.empty((0, 2, len(HORIZONS), len(QUANTILES)), dtype=np.float32),
            [],
        )
    return np.stack(features), np.stack(targets), indices


def partition_events(events: Sequence[str]) -> dict[str, list[str]]:
    """Whole-storm split: 3-4 train, 1 validation, 1-2 held-out test.

    Events are ordered by the caller so that the protected test storms come
    last; no window from one storm can appear in another split.
    """
    events = list(events)
    if len(events) < 5:
        raise ValueError("at least five whole storm events are required")
    test_count = 2 if len(events) >= 6 else 1
    validation = events[-test_count - 1]
    return {
        "train": events[: -test_count - 1],
        "validation": [validation],
        "test": events[-test_count:],
    }
