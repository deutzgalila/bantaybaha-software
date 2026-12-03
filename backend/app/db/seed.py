"""Seed data: the two conceptual Barangay Marulas road corridors.

``delta_k`` (constant infiltration/drainage loss, cm per scenario minute) is a
documented global conceptual constant because the 7-table contract fixes the
road-section table to exactly two drainage parameters (``c_k`` and
``lambda_k``). Values are conceptual planning assumptions for the simulation,
not field measurements.
"""

from __future__ import annotations

import json

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db.models import RoadSection

# cm per mm of rainfall allocated to one scenario minute.
# lambda (drainage_rate) is the proportional recession coefficient per minute.
ROAD_SECTIONS: list[dict] = [
    {
        "code": "A",
        "name": "MacArthur Highway — Tullahan Approach",
        "barangay": "Barangay Marulas",
        "runoff_coeff": 2.8,
        "drainage_rate": 0.013,
        "geometry": {
            "type": "LineString",
            "coordinates": [
                [120.9794, 14.6832],
                [120.9801, 14.6815],
                [120.9812, 14.6794],
                [120.9825, 14.6776],
                [120.9838, 14.6758],
            ],
        },
    },
    {
        "code": "B",
        "name": "Tullahan Riverside — Marulas Interior",
        "barangay": "Barangay Marulas",
        "runoff_coeff": 3.4,
        "drainage_rate": 0.012,
        "geometry": {
            "type": "LineString",
            "coordinates": [
                [120.9758, 14.6801],
                [120.9766, 14.6786],
                [120.9772, 14.6769],
                [120.9779, 14.6751],
                [120.9786, 14.6733],
            ],
        },
    },
]

#: Constant infiltration / drainage loss per scenario minute (cm), per corridor.
DELTA_CM_PER_MIN: dict[str, float] = {"A": 0.06, "B": 0.05}


def seed_road_sections(session: Session) -> None:
    existing = set(session.scalars(select(RoadSection.code)).all())
    for section in ROAD_SECTIONS:
        if section["code"] in existing:
            continue
        session.add(
            RoadSection(
                code=section["code"],
                name=section["name"],
                barangay=section["barangay"],
                runoff_coeff=section["runoff_coeff"],
                drainage_rate=section["drainage_rate"],
                geometry_json=json.dumps(section["geometry"]),
            )
        )
    session.commit()
