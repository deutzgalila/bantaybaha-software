"""Compact Quantile-GRU with structurally ordered, nonnegative quantiles."""

from __future__ import annotations

import torch
from torch import nn
from torch.nn import functional as F

SECTIONS = 2
HORIZONS = 4
QUANTILES = 3
OUTPUT_SCALE_CM = 120.0


class QuantileGRU(nn.Module):
    """GRU backbone + nonnegative quantile head.

    The head predicts a nonnegative lower bound (softplus) and nonnegative
    increments, so ``0 <= q10 <= q50 <= q90`` holds for every output by
    construction — no post-hoc sorting.
    """

    def __init__(
        self,
        input_size: int = 3,
        hidden_size: int = 48,
        num_layers: int = 1,
        sections: int = SECTIONS,
        horizons: int = HORIZONS,
    ) -> None:
        super().__init__()
        self.sections = sections
        self.horizons = horizons
        self.hidden_size = hidden_size
        self.num_layers = num_layers
        self.gru = nn.GRU(
            input_size=input_size,
            hidden_size=hidden_size,
            num_layers=num_layers,
            batch_first=True,
        )
        self.head = nn.Linear(hidden_size, sections * horizons * 3)

    def forward(self, inputs: torch.Tensor) -> torch.Tensor:
        sequence, _ = self.gru(inputs)
        last = sequence[:, -1, :]
        raw = self.head(last).view(-1, self.sections, self.horizons, 3)
        lower = F.softplus(raw[..., 0]) * OUTPUT_SCALE_CM
        increment_1 = F.softplus(raw[..., 1]) * OUTPUT_SCALE_CM
        increment_2 = F.softplus(raw[..., 2]) * OUTPUT_SCALE_CM
        q10 = lower
        q50 = q10 + increment_1
        q90 = q50 + increment_2
        return torch.stack([q10, q50, q90], dim=-1)


def pinball_loss(
    prediction: torch.Tensor, target: torch.Tensor, quantile: torch.Tensor
) -> torch.Tensor:
    """L_tau(y, yhat) = max(tau*(y-yhat), (tau-1)*(y-yhat))."""
    difference = target - prediction
    return torch.maximum(quantile * difference, (quantile - 1.0) * difference).mean()


def quantile_loss(predictions: torch.Tensor, targets: torch.Tensor) -> torch.Tensor:
    """Average pinball loss across sections, horizons and the three quantiles."""
    taus = torch.tensor([0.10, 0.50, 0.90], device=predictions.device)
    total = predictions.new_tensor(0.0)
    for index, tau in enumerate(taus):
        total = total + pinball_loss(
            predictions[..., index], targets[..., index], tau
        )
    return total / len(taus)
