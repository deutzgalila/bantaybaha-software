"""Deterministic storm replay engine (SPECS.md §4.1–4.3).

One scenario minute advances both corridors: conceptual drainage reference
depth -> noisy simulated observation -> causal two-stage filter. Every fifth
minute after warm-up, Persistence and Linear Trend baselines (and the trained
Quantile-GRU, when its artifact is present) are written with the reading.
"""

from __future__ import annotations

import statistics
from collections.abc import Sequence
from dataclasses import dataclass, field
from datetime import timedelta

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.config import Settings
from app.db.models import (
    Forecast,
    ReplayRun,
    RoadSection,
    Scenario,
    WaterLevelReading,
)
from app.db.seed import DELTA_CM_PER_MIN
from app.services.baselines import (
    HORIZONS,
    linear_trend_forecast,
    persistence_forecast,
    trailing_slope,
)
from app.services.filtering import should_issue_forecast
from app.services.hydrology import scenario_noise
from app.services.scenarios import as_utc, minute_rainfall


@dataclass
class SectionState:
    section: RoadSection
    delta: float
    reference: float = 0.0
    filtered: float | None = None
    raw_tail: list[float] = field(default_factory=list)
    filtered_history: list[float] = field(default_factory=list)


def minutes_replayed(db: Session, run_id: int) -> int:
    value = db.scalar(
        select(func.count(func.distinct(WaterLevelReading.scenario_time))).where(
            WaterLevelReading.run_id == run_id
        )
    )
    return int(value or 0)


def _load_states(
    db: Session, run: ReplayRun, settings: Settings
) -> list[SectionState]:
    sections = db.scalars(select(RoadSection).order_by(RoadSection.code)).all()
    states: list[SectionState] = []
    for section in sections:
        rows = db.scalars(
            select(WaterLevelReading)
            .where(
                WaterLevelReading.run_id == run.run_id,
                WaterLevelReading.road_section_id == section.road_section_id,
            )
            .order_by(WaterLevelReading.scenario_time.desc(), WaterLevelReading.reading_id.desc())
            .limit(settings.warmup_steps)
        ).all()
        rows.reverse()
        state = SectionState(
            section=section,
            delta=DELTA_CM_PER_MIN.get(section.code, 0.06),
        )
        if rows:
            state.reference = rows[-1].reference_depth_cm
            state.filtered = rows[-1].filtered_depth_cm
            state.raw_tail = [row.raw_depth_cm for row in rows][-(settings.filter_window - 1) :]
            state.filtered_history = [
                row.filtered_depth_cm for row in rows if row.filtered_depth_cm is not None
            ][-settings.warmup_steps :]
        states.append(state)
    return states


def _forecast_rows(
    run: ReplayRun,
    states: Sequence[SectionState],
    issue_time,
    settings: Settings,
    neural,
    rainfall_minutes: Sequence[float],
    issue_index: int,
) -> list[Forecast]:
    rows: list[Forecast] = []
    for state in states:
        if state.filtered is None:
            continue
        current = state.filtered
        persistence = persistence_forecast(current)
        window = min(settings.linear_trend_window, len(state.filtered_history))
        slope = trailing_slope(state.filtered_history, window) if window >= 2 else 0.0
        linear = linear_trend_forecast(current, slope)
        for horizon in HORIZONS:
            rows.append(
                Forecast(
                    run_id=run.run_id,
                    road_section_id=state.section.road_section_id,
                    issue_time=issue_time,
                    horizon_min=horizon,
                    model_name="persistence",
                    q10_cm=None,
                    q50_cm=float(persistence[horizon]),
                    q90_cm=None,
                )
            )
            rows.append(
                Forecast(
                    run_id=run.run_id,
                    road_section_id=state.section.road_section_id,
                    issue_time=issue_time,
                    horizon_min=horizon,
                    model_name="linear_trend",
                    q10_cm=None,
                    q50_cm=float(linear[horizon]),
                    q90_cm=None,
                )
            )
    if neural is not None:
        predictions = neural(
            {state.section.code: state.filtered_history for state in states},
            rainfall_minutes,
            issue_index,
        )
        if predictions:
            for state in states:
                section_predictions = predictions.get(state.section.code)
                if not section_predictions:
                    continue
                for horizon in HORIZONS:
                    quantiles = section_predictions.get(horizon)
                    if quantiles is None:
                        continue
                    q10, q50, q90 = quantiles
                    rows.append(
                        Forecast(
                            run_id=run.run_id,
                            road_section_id=state.section.road_section_id,
                            issue_time=issue_time,
                            horizon_min=horizon,
                            model_name="quantile_gru",
                            q10_cm=float(q10),
                            q50_cm=float(q50),
                            q90_cm=float(q90),
                        )
                    )
    return rows


def advance_run(
    db: Session,
    run: ReplayRun,
    steps: int,
    settings: Settings,
    neural=None,
) -> int:
    """Advance ``steps`` scenario minutes; returns minutes actually advanced."""
    scenario = db.get(Scenario, run.scenario_id)
    if scenario is None or run.status == "completed":
        return 0

    rainfall = minute_rainfall(scenario, settings.data_dir_path)
    total_minutes = len(rainfall)
    processed = minutes_replayed(db, run.run_id)
    remaining = max(0, total_minutes - processed)
    steps = max(0, min(int(steps), remaining))
    if steps == 0:
        run.status = "completed"
        db.commit()
        return 0

    states = _load_states(db, run, settings)
    readings: list[WaterLevelReading] = []
    forecasts: list[Forecast] = []

    for offset in range(steps):
        index = processed + offset
        rain = rainfall[index]
        scenario_time = as_utc(scenario.start_time) + timedelta(minutes=index)

        for state in states:
            previous = state.reference
            reference = max(
                0.0,
                previous
                + state.section.runoff_coeff * rain
                - state.section.drainage_rate * previous
                - state.delta,
            )
            observed = max(
                0.0,
                reference
                + scenario_noise(
                    f"{scenario.scenario_id}:{scenario.name}",
                    state.section.code,
                    index,
                    settings.sensor_noise_sigma_cm,
                ),
            )

            window_values = (state.raw_tail + [observed])[-settings.filter_window :]
            median = statistics.median(window_values)
            filtered = (
                median
                if state.filtered is None
                else settings.filter_alpha * median
                + (1.0 - settings.filter_alpha) * state.filtered
            )

            readings.append(
                WaterLevelReading(
                    run_id=run.run_id,
                    road_section_id=state.section.road_section_id,
                    scenario_time=scenario_time,
                    rainfall_mm=rain,
                    reference_depth_cm=reference,
                    raw_depth_cm=observed,
                    filtered_depth_cm=filtered,
                )
            )
            state.reference = reference
            state.filtered = filtered
            state.raw_tail = (state.raw_tail + [observed])[-(settings.filter_window - 1) :]
            state.filtered_history = (state.filtered_history + [filtered])[
                -settings.warmup_steps :
            ]

        if should_issue_forecast(
            index + 1,
            warmup_steps=settings.warmup_steps,
            interval=settings.forecast_interval_minutes,
        ):
            forecasts.extend(
                _forecast_rows(
                    run,
                    states,
                    scenario_time,
                    settings,
                    neural,
                    rainfall,
                    index,
                )
            )

    db.add_all(readings)
    db.add_all(forecasts)
    run.current_scenario_time = as_utc(scenario.start_time) + timedelta(
        minutes=processed + steps - 1
    )
    if processed + steps >= total_minutes:
        run.status = "completed"
    elif run.status == "idle":
        run.status = "paused"
    db.commit()
    return steps


def reset_run(db: Session, run: ReplayRun) -> ReplayRun:
    """Restarting always creates a new run; prior readings are never overwritten."""
    scenario = db.get(Scenario, run.scenario_id)
    run.status = "completed"
    new_run = ReplayRun(
        scenario_id=run.scenario_id,
        status="paused",
        current_scenario_time=as_utc(scenario.start_time),
    )
    db.add(new_run)
    db.commit()
    db.refresh(new_run)
    return new_run
