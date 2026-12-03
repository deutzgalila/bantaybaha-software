"""Phase 3: Persistence and Linear Trend baselines — tests first."""

from __future__ import annotations

import pytest

from app.services.baselines import (
    HORIZONS,
    linear_trend_forecast,
    persistence_forecast,
    trailing_slope,
)


def test_horizons_are_the_four_specified_leads():
    assert HORIZONS == (15, 30, 45, 60)


def test_persistence_repeats_the_current_estimate_for_every_horizon():
    forecasts = persistence_forecast(18.5)
    assert forecasts == {15: 18.5, 30: 18.5, 45: 18.5, 60: 18.5}


def test_linear_trend_extrapolates_and_clips_at_zero():
    rising = linear_trend_forecast(current_depth=10.0, slope_per_min=0.2)
    assert rising == pytest.approx({15: 13.0, 30: 16.0, 45: 19.0, 60: 22.0})
    receding = linear_trend_forecast(current_depth=10.0, slope_per_min=-2.0)
    assert receding == {15: 0.0, 30: 0.0, 45: 0.0, 60: 0.0}


def test_trailing_slope_fits_a_perfect_line():
    assert trailing_slope([0.0, 1.0, 2.0, 3.0, 4.0], window=5) == pytest.approx(1.0)
    assert trailing_slope([5.0] * 10, window=5) == pytest.approx(0.0)


def test_trailing_slope_uses_only_the_recent_window():
    series = [100.0, 100.0] + [0.0, 1.0, 2.0, 3.0]
    assert trailing_slope(series, window=4) == pytest.approx(1.0)


def test_trailing_slope_requires_at_least_two_points():
    with pytest.raises(ValueError):
        trailing_slope([3.0], window=5)
    with pytest.raises(ValueError):
        trailing_slope([], window=5)
