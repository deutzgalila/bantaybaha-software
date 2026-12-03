"""MMDA passability band boundaries (SPECS.md §4.4)."""

from __future__ import annotations

import pytest

from app.services.classification import classify_depth


@pytest.mark.parametrize(
    ("depth_cm", "color", "status"),
    [
        (0.0, "green", "passable"),
        (14.99, "green", "passable"),
        (15.0, "amber", "caution"),
        (27.5, "amber", "caution"),
        (40.0, "amber", "caution"),
        (40.01, "red", "impassable"),
        (120.0, "red", "impassable"),
    ],
)
def test_depth_bands(depth_cm, color, status):
    result = classify_depth(depth_cm)
    assert result["color"] == color
    assert result["status"] == status


def test_missing_depth_is_unavailable_gray_never_zero():
    result = classify_depth(None)
    assert result["color"] == "gray"
    assert result["status"] == "unavailable"
    assert result["label"] == "Unavailable"
