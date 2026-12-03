"""Causal two-stage filter and warm-up policy (SPECS.md §4.2)."""

from __future__ import annotations

import statistics
from collections import deque
from collections.abc import Sequence


def filter_readings(
    raw_readings: Sequence[float], window: int, alpha: float
) -> list[float]:
    """Trailing median (causal, partial window during warm-up) then SES.

    A single exponential-smoothing state is initialised from the first
    median value, so no future values can influence an earlier estimate.
    """
    if window < 1:
        raise ValueError("window must be >= 1")
    if not 0 < alpha <= 1:
        raise ValueError("alpha must be in (0, 1]")

    filtered: list[float] = []
    buffer: deque[float] = deque(maxlen=window)
    previous: float | None = None
    for value in raw_readings:
        buffer.append(float(value))
        median = statistics.median(buffer)
        if previous is None:
            previous = median
        else:
            previous = alpha * median + (1.0 - alpha) * previous
        filtered.append(previous)
    return filtered


def forecast_is_available(steps: int, warmup_steps: int = 120) -> bool:
    """A full two-hour history is required; never zero-pad a short window."""
    return steps >= warmup_steps


def should_issue_forecast(
    steps: int, warmup_steps: int = 120, interval: int = 5
) -> bool:
    """Issue every ``interval`` scenario minutes once warm-up is complete."""
    return steps >= warmup_steps and steps % interval == 0
