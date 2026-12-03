"""MMDA-aligned passability classification (SPECS.md §4.4).

Boundaries are inclusive on the amber band exactly as specified:
0 <= d < 15 green, 15 <= d <= 40 amber, d > 40 red, missing -> gray.
"""

from __future__ import annotations

from typing import TypedDict


class Passability(TypedDict):
    color: str
    status: str
    label: str


UNAVAILABLE: Passability = {
    "color": "gray",
    "status": "unavailable",
    "label": "Unavailable",
}


def classify_depth(depth_cm: float | None) -> Passability:
    if depth_cm is None:
        return dict(UNAVAILABLE)  # type: ignore[return-value]

    if depth_cm < 15:
        return {
            "color": "green",
            "status": "passable",
            "label": "Passable to all vehicles",
        }
    if depth_cm <= 40:
        return {
            "color": "amber",
            "status": "caution",
            "label": "Caution — not advisable for light vehicles",
        }
    return {
        "color": "red",
        "status": "impassable",
        "label": "Not passable to light vehicles",
    }
