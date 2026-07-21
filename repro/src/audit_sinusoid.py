"""Full synthetic-sinusoid protocol and independent adaptive-width audit."""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np

from audit_axp import UniversalPortfolio, run


ROOT = Path(__file__).resolve().parents[2]
ALPHA, BURNIN, PERIOD, T = 0.05, 300, 200, 3000


class PControl:
    """Independent proportional controller for a target miscoverage rate."""

    def __init__(self, alpha: float, lr: float) -> None:
        self.alpha, self.lr, self.s = alpha, lr, 0.0

    def update(self, score: float) -> None:
        self.s = max(0.0, self.s + self.lr * (float(score > self.s) - self.alpha))


def one_sequence(seed: int) -> tuple[np.ndarray, np.ndarray]:
    rng = np.random.default_rng(seed)
    t = np.arange(1, T + 1)
    latent = (np.sin(2 * np.pi * t / PERIOD) + 0.5) * 10 + 2
    scores = np.maximum(0.0, latent + rng.normal(0.0, 0.3, T))
    return scores, latent


def summarize(result: dict[str, np.ndarray], latent: np.ndarray) -> dict[str, float]:
    radii, hits, latent = result["radii"][BURNIN:], result["hits"][BURNIN:], latent[BURNIN:]
    high, low = latent >= np.quantile(latent, 0.75), latent <= np.quantile(latent, 0.25)
    return {
        "coverage": float(hits.mean()),
        "mean_set_size": float((2 * radii).mean()),
        "radius_latent_correlation": float(np.corrcoef(radii, latent)[0, 1]),
        "high_minus_low_radius": float(radii[high].mean() - radii[low].mean()),
    }


def mean_summary(method: str, seeds: range, lr: float | None = None) -> dict[str, float]:
    rows = []
    for seed in seeds:
        scores, latent = one_sequence(seed)
        predictor = UniversalPortfolio(ALPHA, 0.0, clip_radius=True) if method == "up" else PControl(ALPHA, float(lr))
        rows.append(summarize(run(scores, predictor), latent))
    return {key: float(np.mean([row[key] for row in rows])) for key in rows[0]}


def main() -> None:
    seeds = range(100)  # 100 complete 3,000-step streams, not a toy single trace.
    up = mean_summary("up", seeds)
    controls = {str(lr): mean_summary("p", seeds, lr) for lr in (0.1, 0.25, 0.5, 1.0, 2.0)}
    eligible = {lr: row for lr, row in controls.items() if row["coverage"] >= 0.92}
    best_lr, best = min(eligible.items(), key=lambda pair: pair[1]["mean_set_size"])
    payload = {
        "protocol": {"seeds": 100, "T": T, "burnin": BURNIN, "period": PERIOD, "magnitude": 10, "offset": 2, "noise_sd": 0.3},
        "UP_algorithm1": up,
        "PControl_grid": controls,
        "best_coverage_eligible_PControl": {"lr": best_lr, **best},
        "up_tracks_volatility": bool(up["radius_latent_correlation"] > 0.70 and up["high_minus_low_radius"] > 5.0),
        "up_matches_or_beats_best_tuned_pcontrol_size": bool(up["mean_set_size"] <= best["mean_set_size"]),
    }
    (ROOT / "outputs/sinusoid_audit.json").write_text(json.dumps(payload, indent=2) + "\n")
    print(json.dumps(payload, indent=2))


if __name__ == "__main__":
    main()
