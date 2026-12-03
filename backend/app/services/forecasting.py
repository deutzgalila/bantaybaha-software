"""Trained Quantile-GRU inference adapter used by the live replay.

If no verified artifact is present, the adapter stays unavailable and the API
returns ``quantile_gru: null`` — it never substitutes fabricated numbers.
"""

from __future__ import annotations

import logging
from pathlib import Path

import numpy as np
import torch

from app.ml.dataset import HORIZONS, build_feature_matrix, normalize
from app.ml.model import QuantileGRU

logger = logging.getLogger("bantaybaha.forecasting")


class NeuralForecaster:
    def __init__(self, model_dir: Path | str) -> None:
        self.model: QuantileGRU | None = None
        self.stats: dict | None = None
        self.horizons = list(HORIZONS)
        self.artifact = Path(model_dir) / "quantile_gru.pt"
        torch.set_num_threads(1)
        if not self.artifact.exists():
            return
        try:
            checkpoint = torch.load(
                self.artifact, map_location="cpu", weights_only=True
            )
            config = checkpoint["config"]
            model = QuantileGRU(
                input_size=config.get("input_size", 3),
                hidden_size=config["hidden_size"],
                num_layers=config["num_layers"],
                sections=config.get("sections", 2),
                horizons=len(config.get("horizons", HORIZONS)),
            )
            model.load_state_dict(checkpoint["state_dict"])
            model.eval()
            self.model = model
            self.stats = checkpoint["normalization"]
            self.horizons = list(config.get("horizons", HORIZONS))
            self.training = checkpoint.get("training", {})
            self.split = checkpoint.get("split", {})
        except Exception:  # pragma: no cover - corrupt artifact safety net
            logger.exception("Could not load Quantile-GRU artifact %s", self.artifact)

    @property
    def available(self) -> bool:
        return self.model is not None

    def __call__(
        self,
        histories: dict[str, list[float]],
        rainfall_minutes: list[float],
        issue_index: int,
    ) -> dict[str, dict[int, tuple[float, float, float]]] | None:
        if self.model is None or "A" not in histories or "B" not in histories:
            return None
        try:
            matrix = build_feature_matrix(
                histories["A"], histories["B"], rainfall_minutes, issue_index
            )
        except ValueError:
            return None

        inputs = torch.from_numpy(
            normalize(matrix, self.stats).astype(np.float32)
        ).unsqueeze(0)
        with torch.no_grad():
            output = self.model(inputs)[0].numpy()

        predictions: dict[str, dict[int, tuple[float, float, float]]] = {}
        for section_index, code in enumerate(("A", "B")):
            predictions[code] = {}
            for horizon_index, horizon in enumerate(self.horizons):
                q10, q50, q90 = output[section_index, horizon_index]
                predictions[code][horizon] = (
                    float(max(0.0, q10)),
                    float(max(0.0, q50)),
                    float(max(0.0, q90)),
                )
        return predictions
