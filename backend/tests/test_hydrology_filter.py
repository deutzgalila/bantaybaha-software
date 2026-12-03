"""Phase 3: conceptual drainage generator and causal filter — tests first."""

from __future__ import annotations

import pytest

from app.services.hydrology import add_measurement_noise, simulate_depths, split_hourly_rainfall
from app.services.filtering import filter_readings, forecast_is_available, should_issue_forecast


# ----------------------------------------------------- rainfall allocation (§4.1)


def test_hourly_totals_are_split_across_60_minutes_and_preserved():
    minutes = split_hourly_rainfall([60.0, 12.0, 0.0])
    assert len(minutes) == 180
    assert minutes[:60] == [1.0] * 60
    assert minutes[60:120] == [0.2] * 60
    assert minutes[120:] == [0.0] * 60
    assert sum(minutes[:60]) == pytest.approx(60.0)
    assert sum(minutes[60:120]) == pytest.approx(12.0)


def test_negative_archived_values_are_clamped_to_zero():
    assert split_hourly_rainfall([-4.0]) == [0.0] * 60


# ------------------------------------------- drainage water balance (§4.1)


def test_drainage_step_matches_hand_computed_water_balance():
    # d1 = 0 + 2*1 - 0.1*0 - 0.5 = 1.5 ; d2 = 1.5 + 2 - 0.1*1.5 - 0.5 = 2.85
    depths = simulate_depths([1.0, 1.0], runoff_coeff=2.0, drainage_rate=0.1, delta=0.5)
    assert depths == pytest.approx([1.5, 2.85])


def test_depth_never_goes_negative_and_drains_without_rain():
    depths = simulate_depths(
        [5.0] * 5 + [0.0] * 60,
        runoff_coeff=1.0,
        drainage_rate=0.2,
        delta=0.3,
        initial_depth=0.0,
    )
    assert all(d >= 0 for d in depths)
    assert depths[-1] == 0.0
    assert max(depths) > 0


def test_step_is_causal_current_rain_cannot_change_past_depths():
    rain = [0.0, 0.5, 2.0, 0.0, 0.0, 0.0]
    baseline = simulate_depths(rain, 3.0, 0.012, 0.06)
    changed_future = list(rain)
    changed_future[4] = 99.0
    changed = simulate_depths(changed_future, 3.0, 0.012, 0.06)
    assert baseline[:4] == changed[:4]
    assert baseline[4] != changed[4]


# --------------------------------------------------- simulated sensor noise


def test_noise_is_seeded_reproducible_and_nonnegative():
    depths = [0.0, 0.2, 30.0, 0.0]
    first = add_measurement_noise(depths, sigma=0.6, seed=42)
    second = add_measurement_noise(depths, sigma=0.6, seed=42)
    different = add_measurement_noise(depths, sigma=0.6, seed=43)
    assert first == second
    assert first != different
    assert all(value >= 0 for value in first)
    assert first[2] == pytest.approx(30.0, abs=3.0)


# --------------------------------------------------- causal two-stage filter


def test_trailing_median_removes_single_sample_spike():
    raw = [0.0, 0.0, 10.0, 0.0, 0.0]
    filtered = filter_readings(raw, window=3, alpha=1.0)
    assert filtered == [0.0, 0.0, 0.0, 0.0, 0.0]


def test_exponential_smoothing_matches_hand_computation():
    filtered = filter_readings([0.0, 10.0, 10.0], window=1, alpha=0.5)
    assert filtered == pytest.approx([0.0, 5.0, 7.5])


def test_filter_is_causal_future_readings_cannot_change_past_estimates():
    raw = [1.0, 2.0, 3.0, 4.0, 5.0, 6.0]
    baseline = filter_readings(raw, window=2, alpha=0.4)
    changed = list(raw)
    changed[5] = 500.0
    result = filter_readings(changed, window=2, alpha=0.4)
    assert result[:5] == pytest.approx(baseline[:5])
    assert result[5] != baseline[5]


def test_filter_uses_partial_window_during_warmup_instead_of_zero_padding():
    filtered = filter_readings([4.0], window=5, alpha=0.3)
    assert filtered == [4.0]


# ------------------------------------------------------------ warm-up policy


@pytest.mark.parametrize(
    ("steps", "available"),
    [(0, False), (1, False), (119, False), (120, True), (240, True)],
)
def test_forecast_is_unavailable_until_120_one_minute_steps_exist(steps, available):
    assert forecast_is_available(steps, warmup_steps=120) is available


@pytest.mark.parametrize(
    ("steps", "should_issue"),
    [(119, False), (120, True), (121, False), (124, False), (125, True), (600, True)],
)
def test_forecasts_are_issued_every_five_steps_after_warmup(steps, should_issue):
    assert should_issue_forecast(steps, warmup_steps=120, interval=5) is should_issue
