"""Fetch documented Metro Manila storm rainfall from Open-Meteo ERA5.

Usage:
    python ml/scripts/fetch_storms.py [--data-dir data/storms]

The archive is public ERA5 reanalysis (Hersbach et al., 2020) retrieved through
the Open-Meteo Historical Weather API. Hourly precipitation is cached as small
CSV files plus a manifest so the backend replay and offline training share one
source of truth.
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

import httpx

LATITUDE = 14.6796
LONGITUDE = 120.9830
TIMEZONE = "Asia/Manila"
ARCHIVE_URL = "https://archive-api.open-meteo.com/v1/archive"

#: Whole-storm events, partitioned by event later in the ML pipeline.
EVENTS = [
    {
        "slug": "typhoon_pedring_2011",
        "name": "Typhoon Pedring (Sep 2011)",
        "start": "2011-09-25",
        "end": "2011-09-30",
    },
    {
        "slug": "enhanced_habagat_2012",
        "name": "Enhanced Habagat (Aug 2012)",
        "start": "2012-08-05",
        "end": "2012-08-10",
    },
    {
        "slug": "enhanced_habagat_2013",
        "name": "Enhanced Habagat (Aug 2013)",
        "start": "2013-08-16",
        "end": "2013-08-22",
    },
    {
        "slug": "typhoon_ulysses_2020",
        "name": "Typhoon Ulysses (Nov 2020)",
        "start": "2020-11-08",
        "end": "2020-11-14",
    },
    {
        "slug": "typhoon_carina_2024",
        "name": "Typhoon Carina & Habagat (Jul 2024)",
        "start": "2024-07-19",
        "end": "2024-07-27",
    },
    {
        "slug": "typhoon_kristine_2024",
        "name": "Typhoon Kristine (Oct 2024)",
        "start": "2024-10-20",
        "end": "2024-10-27",
    },
]


def fetch_event(client: httpx.Client, event: dict) -> list[dict]:
    response = client.get(
        ARCHIVE_URL,
        params={
            "latitude": LATITUDE,
            "longitude": LONGITUDE,
            "start_date": event["start"],
            "end_date": event["end"],
            "hourly": "precipitation",
            "timezone": TIMEZONE,
        },
    )
    response.raise_for_status()
    payload = response.json()
    times = payload["hourly"]["time"]
    rainfall = payload["hourly"]["precipitation"]
    rows = []
    for timestamp, mm in zip(times, rainfall):
        rows.append({"time": f"{timestamp}:00+08:00", "precipitation_mm": round(float(mm or 0.0), 4)})
    return rows


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--data-dir", default="data/storms")
    args = parser.parse_args()

    data_dir = Path(args.data_dir)
    data_dir.mkdir(parents=True, exist_ok=True)
    manifest_path = data_dir / "manifest.json"
    manifest = {"source": "Open-Meteo ERA5 archive", "latitude": LATITUDE, "longitude": LONGITUDE, "events": []}

    with httpx.Client(timeout=60.0) as client:
        for event in EVENTS:
            print(f"Fetching {event['name']}...", file=sys.stderr)
            rows = fetch_event(client, event)
            csv_path = data_dir / f"{event['slug']}.csv"
            with csv_path.open("w", newline="", encoding="utf-8") as handle:
                writer = csv.DictWriter(handle, fieldnames=["time", "precipitation_mm"])
                writer.writeheader()
                writer.writerows(rows)
            total = sum(row["precipitation_mm"] for row in rows)
            peak = max(row["precipitation_mm"] for row in rows)
            manifest["events"].append(
                {
                    **event,
                    "file": csv_path.name,
                    "hours": len(rows),
                    "total_mm": round(total, 2),
                    "peak_hourly_mm": round(peak, 2),
                    "start_time": rows[0]["time"],
                    "end_time": rows[-1]["time"],
                }
            )
            print(f"  {len(rows)} h, total {total:.1f} mm, peak {peak:.1f} mm/h", file=sys.stderr)

    manifest["fetched_at"] = datetime.now(timezone.utc).isoformat()
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {manifest_path}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
