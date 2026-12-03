"""Point baselines compared against the Quantile-GRU median (§4.3)."""

from __future__ import annotations

from collections.abc import Sequence

HORIZONS: tuple[int, ...] = (15, 30, 45, 60)


def persistence_forecast(current_depth: float) -> dict[int, float]:
    return {horizon: current_depth for horizon in HORIZONS}


def linear_trend_forecast(
    current_depth: float, slope_per_min: float
) -> dict[int, float]:
    return {
        horizon: max(0.0, current_depth + slope_per_min * horizon)
        for horizon in HORIZONS
    }


def trailing_slope(series: Sequence[float], window: int) -> float:
    """Least-squares slope per minute over the trailing window."""
    if window < 2:
        raise ValueError("window must be >= 2")
    values = list(series)[-window:]
    n = len(values)
    if n < 2:
        raise ValueError("at least two points are required")

    mean_x = (n - 1) / 2.0
    mean_y = sum(values) / n
    numerator = sum((index - mean_x) * (value - mean_y) for index, value in enumerate(values))
    denominator = sum((index - mean_x) ** 2 for index in range(n))
    return numerator / denominator
