"""Phase 4: Quantile-GRU guarantees, pinball loss, causal features, splits."""

from __future__ import annotations

import numpy as np
import pytest
import torch

from app.ml.dataset import (
    build_feature_matrix,
    completed_hour_rate,
    partition_events,
)
from app.ml.model import QuantileGRU, pinball_loss


# ------------------------------------------------------------- architecture


def test_model_output_shape_is_section_horizon_quantile():
    model = QuantileGRU(input_size=3, hidden_size=32, num_layers=1)
    batch = torch.zeros(4, 120, 3)
    output = model(batch)
    assert output.shape == (4, 2, 4, 3)


def test_quantiles_are_nonnegative_and_monotonic_by_construction():
    torch.manual_seed(0)
    model = QuantileGRU(input_size=3, hidden_size=32, num_layers=1)
    inputs = torch.randn(64, 120, 3) * 10.0
    with torch.no_grad():
        output = model(inputs)
    q10, q50, q90 = output[..., 0], output[..., 1], output[..., 2]
    assert torch.all(q10 >= 0)
    assert torch.all(q50 >= q10)
    assert torch.all(q90 >= q50)


# ------------------------------------------------------------- pinball loss


def test_pinball_loss_matches_hand_computed_values():
    y = torch.tensor([10.0])
    under = pinball_loss(torch.tensor([5.0]), y, torch.tensor([0.9]))
    over = pinball_loss(torch.tensor([20.0]), y, torch.tensor([0.9]))
    assert under.item() == pytest.approx(4.5)
    assert over.item() == pytest.approx(1.0)


def test_pinball_loss_is_zero_for_exact_forecast():
    value = torch.tensor([12.0])
    assert pinball_loss(value, value, torch.tensor([0.5])).item() == 0.0


# --------------------------------------------------------- causal features


def _rainfall(length: int = 400) -> list[float]:
    return [0.01 * (index % 17) for index in range(length)]


def test_feature_matrix_uses_a_full_two_hour_window():
    matrix = build_feature_matrix(
        filtered_a=[1.0] * 150,
        filtered_b=[2.0] * 150,
        rainfall_minutes=_rainfall(),
        issue_index=149,
    )
    assert matrix.shape == (120, 3)
    assert np.allclose(matrix[:, 0], 1.0)
    assert np.allclose(matrix[:, 1], 2.0)


def test_features_never_include_current_hour_allocated_rain():
    rainfall = _rainfall()
    issue_index = 130  # inside synthetic hour 2
    baseline = build_feature_matrix([1.0] * 200, [1.0] * 200, rainfall, issue_index)

    current_hour_leak = list(rainfall)
    current_hour_leak[130] = 99.0
    assert np.allclose(
        baseline,
        build_feature_matrix(
            [1.0] * 200, [1.0] * 200, current_hour_leak, issue_index
        ),
    )

    past_hour_change = list(rainfall)
    past_hour_change[60] = 99.0
    changed = build_feature_matrix(
        [1.0] * 200, [1.0] * 200, past_hour_change, issue_index
    )
    assert not np.allclose(baseline, changed)


def test_features_never_include_future_filtered_depth():
    a = [float(index) for index in range(200)]
    b = list(a)
    issue_index = 150
    baseline = build_feature_matrix(a, b, _rainfall(), issue_index)
    future_changed = list(a)
    future_changed[151] = -999.0
    assert np.allclose(
        baseline,
        build_feature_matrix(future_changed, b, _rainfall(), issue_index),
    )


def test_completed_hour_rate_is_zero_during_the_first_hour():
    rainfall = [0.5] * 600
    assert completed_hour_rate(rainfall, minute_index=30) == 0.0
    assert completed_hour_rate(rainfall, minute_index=70) == 0.5


def test_feature_builder_rejects_short_history():
    with pytest.raises(ValueError):
        build_feature_matrix([1.0] * 50, [1.0] * 50, _rainfall(), issue_index=49)


# ----------------------------------------------------------------- splits


def test_whole_storms_are_partitioned_without_overlap():
    events = [f"storm_{index}" for index in range(6)]
    splits = partition_events(events)
    train, validation, test = set(splits["train"]), set(splits["validation"]), set(splits["test"])
    assert 3 <= len(train) <= 4
    assert len(validation) == 1
    assert 1 <= len(test) <= 2
    assert not (train & validation or train & test or validation & test)
    assert train | validation | test == set(events)
