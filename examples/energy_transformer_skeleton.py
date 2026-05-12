"""Illustrative PyTorch skeleton for an energy-based transformer.

This file is intentionally compact and is not the full research
implementation. It shows the software pattern used by the project:
branch encoders, transformer fusion, regression heads, target embedding,
and an energy-based compatibility objective.
"""

from __future__ import annotations

import torch
from torch import Tensor, nn
import torch.nn.functional as F


class EnergyBasedTransformer(nn.Module):
    """Minimal multimodal transformer with regression and energy heads."""

    def __init__(
        self,
        sar_dim: int,
        optical_dim: int,
        target_dim: int,
        hidden_dim: int = 128,
        num_heads: int = 4,
        num_layers: int = 2,
    ) -> None:
        super().__init__()
        self.sar_encoder = nn.Sequential(
            nn.Linear(sar_dim, hidden_dim),
            nn.LayerNorm(hidden_dim),
            nn.GELU(),
        )
        self.optical_encoder = nn.Sequential(
            nn.Linear(optical_dim, hidden_dim),
            nn.LayerNorm(hidden_dim),
            nn.GELU(),
        )

        encoder_layer = nn.TransformerEncoderLayer(
            d_model=hidden_dim,
            nhead=num_heads,
            dim_feedforward=hidden_dim * 4,
            batch_first=True,
            activation="gelu",
        )
        self.fusion = nn.TransformerEncoder(encoder_layer, num_layers=num_layers)

        self.target_encoder = nn.Sequential(
            nn.Linear(target_dim, hidden_dim),
            nn.LayerNorm(hidden_dim),
            nn.GELU(),
        )
        self.regression_head = nn.Linear(hidden_dim, target_dim)
        self.energy_head = nn.Sequential(
            nn.Linear(hidden_dim * 2, hidden_dim),
            nn.GELU(),
            nn.Linear(hidden_dim, 1),
        )

    def encode_observation(self, sar: Tensor, optical: Tensor) -> Tensor:
        sar_token = self.sar_encoder(sar)
        optical_token = self.optical_encoder(optical)
        tokens = torch.stack([sar_token, optical_token], dim=1)
        fused = self.fusion(tokens)
        return fused.mean(dim=1)

    def forward(self, sar: Tensor, optical: Tensor) -> Tensor:
        fused = self.encode_observation(sar, optical)
        return self.regression_head(fused)

    def energy(self, sar: Tensor, optical: Tensor, targets: Tensor) -> Tensor:
        fused = self.encode_observation(sar, optical)
        target_embedding = self.target_encoder(targets)
        energy_input = torch.cat([fused, target_embedding], dim=-1)
        return self.energy_head(energy_input).squeeze(-1)


def energy_margin_loss(
    positive_energy: Tensor,
    negative_energy: Tensor,
    margin: float = 1.0,
) -> Tensor:
    """Encourage valid tuples to have lower energy than corrupted tuples."""

    return F.relu(margin + positive_energy - negative_energy).mean()


def training_step(
    model: EnergyBasedTransformer,
    sar: Tensor,
    optical: Tensor,
    targets: Tensor,
    optimizer: torch.optim.Optimizer,
    energy_weight: float = 0.25,
) -> dict[str, float]:
    """One illustrative optimization step."""

    model.train()
    optimizer.zero_grad()

    predictions = model(sar, optical)
    regression_loss = F.mse_loss(predictions, targets)

    shuffled_targets = targets[torch.randperm(targets.shape[0])]
    positive_energy = model.energy(sar, optical, targets)
    negative_energy = model.energy(sar, optical, shuffled_targets)
    compatibility_loss = energy_margin_loss(positive_energy, negative_energy)

    loss = regression_loss + energy_weight * compatibility_loss
    loss.backward()
    optimizer.step()

    return {
        "loss": float(loss.detach().cpu()),
        "regression_loss": float(regression_loss.detach().cpu()),
        "energy_loss": float(compatibility_loss.detach().cpu()),
    }
