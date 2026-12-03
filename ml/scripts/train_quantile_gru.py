"""Train and benchmark the compact Quantile-GRU on whole held-out storms.

Usage (from the repository root):
    backend/.venv/bin/python ml/scripts/train_quantile_gru.py

Whole-storm partition (fixed before fitting):
    train      Typhoon Pedring 2011, Habagat 2012, Habagat 2013
    validation Typhoon Carina & Habagat 2024
    test       Typhoon Kristine 2024, Typhoon Ulysses 2020  (protected)

Preprocessing statistics are fitted on training storms only. The script saves
the model artifact and measured held-out metrics; no metric is ever invented.
"""

from __future__ import annotations

import hashlib
import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import torch
from torch.utils.data import DataLoader, TensorDataset

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "backend"))

from app.db.seed import DELTA_CM_PER_MIN, ROAD_SECTIONS  # noqa: E402
from app.ml.dataset import (  # noqa: E402
    HORIZONS,
    ISSUE_INTERVAL,
    build_windows,
    fit_channel_stats,
    normalize,
    partition_events,
    simulate_observations,
)
from app.ml.model import QuantileGRU, quantile_loss  # noqa: E402
from app.services.baselines import linear_trend_forecast, persistence_forecast, trailing_slope  # noqa: E402
from app.services.scenarios import load_manifest, read_hourly_series  # noqa: E402

DATA_DIR = REPO_ROOT / "data" / "storms"
ARTIFACT_DIR = REPO_ROOT / "ml" / "artifacts"

# Ordered so the protected test storms come last (partition_events keeps whole
# storms together).
EVENT_ORDER = [
    "typhoon_pedring_2011",
    "enhanced_habagat_2012",
    "enhanced_habagat_2013",
    "typhoon_carina_2024",
    "typhoon_kristine_2024",
    "typhoon_ulysses_2020",
]

SEED = 42
HIDDEN_SIZE = 48
NUM_LAYERS = 1
EPOCHS = 60
PATIENCE = 7
BATCH_SIZE = 128
LEARNING_RATE = 1e-3
SIGMA = 0.6


def section_params() -> dict[str, dict]:
    params = {}
    for section in ROAD_SECTIONS:
        params[section["code"]] = {
            "runoff_coeff": section["runoff_coeff"],
            "drainage_rate": section["drainage_rate"],
            "delta": DELTA_CM_PER_MIN[section["code"]],
        }
    return params


def event_series(event: dict, params: dict[str, dict]) -> dict:
    rows = read_hourly_series(DATA_DIR / event["file"])
    hourly = [value for _, value in rows]
    series = {}
    for code, values in params.items():
        seed = int(hashlib.sha256(f"{event['slug']}:{code}".encode()).hexdigest()[:8], 16)
        series[code] = simulate_observations(
            hourly, code, sigma=SIGMA, seed=seed, **values
        )
    return {
        "event": event,
        "hourly": hourly,
        "a": series["A"],
        "b": series["B"],
    }


def windows_for(series: dict) -> tuple[np.ndarray, np.ndarray, list[int]]:
    return build_windows(
        reference_a=series["a"]["reference"],
        reference_b=series["b"]["reference"],
        filtered_a=series["a"]["filtered"],
        filtered_b=series["b"]["filtered"],
        rainfall_minutes=series["a"]["rainfall_minutes"],
    )


def train_model(train_x: np.ndarray, train_y: np.ndarray, val_x: np.ndarray, val_y: np.ndarray):
    torch.manual_seed(SEED)
    np.random.seed(SEED)
    model = QuantileGRU(input_size=3, hidden_size=HIDDEN_SIZE, num_layers=NUM_LAYERS)
    optimizer = torch.optim.Adam(model.parameters(), lr=LEARNING_RATE)
    train_loader = DataLoader(
        TensorDataset(torch.from_numpy(train_x), torch.from_numpy(train_y)),
        batch_size=BATCH_SIZE,
        shuffle=True,
        generator=torch.Generator().manual_seed(SEED),
    )
    val_x_t = torch.from_numpy(val_x)
    val_y_t = torch.from_numpy(val_y)

    best_state = {key: value.clone() for key, value in model.state_dict().items()}
    best_val = float("inf")
    history = []
    stale = 0
    for epoch in range(1, EPOCHS + 1):
        model.train()
        total = 0.0
        for batch_x, batch_y in train_loader:
            optimizer.zero_grad()
            loss = quantile_loss(model(batch_x), batch_y)
            loss.backward()
            torch.nn.utils.clip_grad_norm_(model.parameters(), 5.0)
            optimizer.step()
            total += float(loss.item()) * len(batch_x)
        train_loss = total / len(train_x)

        model.eval()
        with torch.no_grad():
            val_loss = float(quantile_loss(model(val_x_t), val_y_t).item())
        history.append({"epoch": epoch, "train_pinball": train_loss, "val_pinball": val_loss})
        print(f"epoch {epoch:02d}  train {train_loss:8.4f}  val {val_loss:8.4f}", file=sys.stderr)

        if val_loss < best_val - 1e-4:
            best_val = val_loss
            best_state = {key: value.clone() for key, value in model.state_dict().items()}
            stale = 0
        else:
            stale += 1
            if stale >= PATIENCE:
                print(f"early stopping at epoch {epoch}", file=sys.stderr)
                break

    model.load_state_dict(best_state)
    return model, best_val, history


def _metrics(y_true: np.ndarray, y_pred: np.ndarray) -> dict:
    error = y_true - y_pred
    return {
        "mae_cm": float(np.mean(np.abs(error))),
        "rmse_cm": float(np.sqrt(np.mean(error**2))),
        "n": int(len(error)),
    }


def _pinball(y_true: np.ndarray, y_pred: np.ndarray, tau: float) -> float:
    difference = y_true - y_pred
    return float(np.mean(np.maximum(tau * difference, (tau - 1.0) * difference)))


def evaluate(model: QuantileGRU, series: dict, stats: dict) -> dict:
    features, targets, indices = windows_for(series)
    if len(features) == 0:
        return {}
    model.eval()
    with torch.no_grad():
        predictions = model(torch.from_numpy(normalize(features, stats))).numpy()

    filtered_a = series["a"]["filtered"]
    filtered_b = series["b"]["filtered"]
    result: dict[str, dict] = {}
    for section_index, code in enumerate(("A", "B")):
        filtered = filtered_a if code == "A" else filtered_b
        for horizon_index, horizon in enumerate(HORIZONS):
            truth = targets[:, section_index, horizon_index, 1]
            q10 = predictions[:, section_index, horizon_index, 0]
            q50 = predictions[:, section_index, horizon_index, 1]
            q90 = predictions[:, section_index, horizon_index, 2]

            persistence = np.asarray([persistence_forecast(d)[horizon] for d in (filtered[i] for i in indices)])
            linear = np.asarray(
                [
                    linear_trend_forecast(
                        filtered[issue],
                        trailing_slope(filtered[: issue + 1], min(15, issue + 1)),
                    )[horizon]
                    for issue in indices
                ]
            )

            gru = _metrics(truth, q50)
            gru["pinball_cm"] = float(
                np.mean(
                    [
                        _pinball(truth, q10, 0.10),
                        _pinball(truth, q50, 0.50),
                        _pinball(truth, q90, 0.90),
                    ]
                )
            )
            gru["coverage_80"] = float(np.mean((truth >= q10) & (truth <= q90)))
            gru["mean_interval_width_cm"] = float(np.mean(q90 - q10))

            persistence_metrics = _metrics(truth, persistence)
            persistence_metrics["pinball_cm"] = _pinball(truth, persistence, 0.50)
            persistence_metrics["coverage_80"] = None

            linear_metrics = _metrics(truth, linear)
            linear_metrics["pinball_cm"] = _pinball(truth, linear, 0.50)
            linear_metrics["coverage_80"] = None

            result.setdefault(f"section_{code}", {})[str(horizon)] = {
                "quantile_gru": gru,
                "persistence": persistence_metrics,
                "linear_trend": linear_metrics,
            }
    return result


def aggregate(per_event: dict[str, dict]) -> dict:
    aggregated: dict[str, dict] = {}
    for section in ("section_A", "section_B"):
        for horizon in (str(h) for h in HORIZONS):
            bucket = {"quantile_gru": [], "persistence": [], "linear_trend": []}
            for event_result in per_event.values():
                for model_name, metrics in event_result.get(section, {}).get(horizon, {}).items():
                    bucket[model_name].append(metrics)
            aggregated[section] = aggregated.get(section, {})
            aggregated[section][horizon] = {}
            for model_name, entries in bucket.items():
                if not entries:
                    continue
                n = sum(entry["n"] for entry in entries)
                aggregated[section][horizon][model_name] = {
                    "mae_cm": float(np.average([e["mae_cm"] for e in entries], weights=[e["n"] for e in entries])),
                    "rmse_cm": float(np.sqrt(np.average([e["rmse_cm"] ** 2 for e in entries], weights=[e["n"] for e in entries]))),
                    "pinball_cm": float(np.average([e["pinball_cm"] for e in entries], weights=[e["n"] for e in entries])),
                    "coverage_80": (
                        None
                        if entries[0]["coverage_80"] is None
                        else float(np.average([e["coverage_80"] for e in entries], weights=[e["n"] for e in entries]))
                    ),
                    "n": n,
                }
    return aggregated


def main() -> int:
    # The compact GRU is faster single-threaded than with default CPU thread
    # oversubscription; this also keeps training reproducible.
    torch.set_num_threads(1)
    ARTIFACT_DIR.mkdir(parents=True, exist_ok=True)
    manifest = load_manifest(DATA_DIR)
    events_by_slug = {event["slug"]: event for event in manifest["events"]}
    missing = [slug for slug in EVENT_ORDER if slug not in events_by_slug]
    if missing:
        raise SystemExit(f"Missing storm archives: {missing}. Run fetch_storms.py first.")

    params = section_params()
    ordered = [events_by_slug[slug] for slug in EVENT_ORDER]
    splits = partition_events([event["slug"] for event in ordered])
    print(f"splits: {splits}", file=sys.stderr)

    series_by_slug = {event["slug"]: event_series(event, params) for event in ordered}

    train_x_parts, train_y_parts, val_x_parts, val_y_parts = [], [], [], []
    for slug in splits["train"]:
        x, y, _ = windows_for(series_by_slug[slug])
        train_x_parts.append(x)
        train_y_parts.append(y)
    for slug in splits["validation"]:
        x, y, _ = windows_for(series_by_slug[slug])
        val_x_parts.append(x)
        val_y_parts.append(y)

    train_x = np.concatenate(train_x_parts)
    train_y = np.concatenate(train_y_parts)
    val_x_raw = np.concatenate(val_x_parts)
    val_y = np.concatenate(val_y_parts)
    stats = fit_channel_stats(train_x_parts)
    train_x = normalize(train_x, stats)
    val_x = normalize(val_x_raw, stats)
    print(
        f"windows: train {len(train_x)}, validation {len(val_x)}",
        file=sys.stderr,
    )

    started = time.time()
    model, best_val, history = train_model(
        train_x.astype(np.float32), train_y, val_x.astype(np.float32), val_y
    )
    trained_seconds = time.time() - started

    per_event = {
        slug: evaluate(model, series_by_slug[slug], stats) for slug in splits["test"]
    }
    metrics = aggregate(per_event)

    checkpoint = {
        "state_dict": model.state_dict(),
        "config": {
            "input_size": 3,
            "hidden_size": HIDDEN_SIZE,
            "num_layers": NUM_LAYERS,
            "sections": 2,
            "horizons": list(HORIZONS),
            "quantiles": [0.10, 0.50, 0.90],
        },
        "normalization": stats,
        "training": {
            "seed": SEED,
            "epochs_run": len(history),
            "best_validation_pinball": best_val,
            "seconds": round(trained_seconds, 1),
        },
        "split": splits,
        "test_events": splits["test"],
    }
    torch.save(checkpoint, ARTIFACT_DIR / "quantile_gru.pt")

    benchmarks = {
        "available": True,
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "model_name": "quantile_gru",
        "model_artifact": "quantile_gru.pt",
        "split": splits,
        "test_events": splits["test"],
        "config": checkpoint["config"],
        "training": checkpoint["training"],
        "history": history,
        "horizons": metrics,
        "per_event": per_event,
        "evaluation_note": (
            "Metrics computed on held-out whole storms against simulated reference "
            "depth. Baselines are point forecasts; their pinball loss uses tau=0.50 "
            "and coverage is not applicable."
        ),
    }
    (ARTIFACT_DIR / "benchmarks.json").write_text(
        json.dumps(benchmarks, indent=2) + "\n", encoding="utf-8"
    )
    (ARTIFACT_DIR / "training_manifest.json").write_text(
        json.dumps(
            {
                "event_order": EVENT_ORDER,
                "splits": splits,
                "seed": SEED,
                "sigma": SIGMA,
                "section_params": params,
                "issue_interval": ISSUE_INTERVAL,
                "artifact_sha256": hashlib.sha256(
                    (ARTIFACT_DIR / "quantile_gru.pt").read_bytes()
                ).hexdigest(),
                "torch_version": torch.__version__,
                "data_manifest": str(DATA_DIR / "manifest.json"),
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )

    print(json.dumps(metrics, indent=2))
    print(f"Artifacts written to {ARTIFACT_DIR}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
