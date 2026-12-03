"""Conceptual storm-replay generator (SPECS.md §4.1).

Archived ERA5 hourly rainfall is uniformly allocated across its 60 synthetic
generator minutes (``r_t = R_h / 60``), so hourly totals are preserved. The
allocated forcing drives the simulated reference depth only; the forecasting
features in ``features.py`` deliberately receive only *completed* hours.
"""

from __future__ import annotations

import hashlib
import random
from collections.abc import Sequence

MINUTES_PER_HOUR = 60


def scenario_noise(scenario_key: str, section_code: str, minute_index: int, sigma: float) -> float:
    """Deterministic Gaussian observation noise keyed by scenario/section/minute.

    Keying by the archived scenario (rather than the run) makes every restart
    of the same scenario reproduce identical observations.
    """
    digest = hashlib.sha256(
        f"{scenario_key}:{section_code}:{minute_index}".encode("utf-8")
    ).digest()
    seed = int.from_bytes(digest[:8], "big")
    return random.Random(seed).gauss(0.0, sigma)



def split_hourly_rainfall(hourly_mm: Sequence[float]) -> list[float]:
    """Uniformly allocate each archived hourly total across 60 minutes."""
    minutes: list[float] = []
    for total in hourly_mm:
        per_minute = max(0.0, float(total or 0.0)) / MINUTES_PER_HOUR
        minutes.extend([per_minute] * MINUTES_PER_HOUR)
    return minutes


def simulate_depths(
    rainfall_mm_per_minute: Sequence[float],
    runoff_coeff: float,
    drainage_rate: float,
    delta: float,
    initial_depth: float = 0.0,
) -> list[float]:
    """Water balance: d_t = max(0, d_{t-1} + c*r_t - lambda*d_{t-1} - delta)."""
    depths: list[float] = []
    previous = max(0.0, initial_depth)
    for rain in rainfall_mm_per_minute:
        depth = previous + runoff_coeff * rain - drainage_rate * previous - delta
        depth = max(0.0, depth)
        depths.append(depth)
        previous = depth
    return depths


def add_measurement_noise(
    depths: Sequence[float], sigma: float, seed: int
) -> list[float]:
    """Light, reproducible simulated sensor noise on top of the reference depth."""
    rng = random.Random(seed)
    return [max(0.0, depth + rng.gauss(0.0, sigma)) for depth in depths]
