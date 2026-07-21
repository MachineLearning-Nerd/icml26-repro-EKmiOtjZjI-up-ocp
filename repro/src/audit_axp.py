"""Independent AXP score-stream audit for the released UP-OCP protocol."""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[2]
UPSTREAM = ROOT / "upstream"
ALPHA = 0.05
BURNIN = 100


class UniversalPortfolio:
    def __init__(self, alpha: float, correction: float, clip_radius: bool = False) -> None:
        self.alpha = alpha - correction
        self.t = 1
        self.wealth = 1.0
        self.x = 0.5
        self.beta = 0.5 * (1 / self.alpha - 1 / (1 - self.alpha))
        self.s = 0.0
        self.covered_count = 0
        self.clip_radius = clip_radius

    def update(self, score: float) -> None:
        covered = score <= self.s
        g = self.alpha if covered else -(1 - self.alpha)
        self.covered_count += int(covered)
        self.wealth -= g * self.s
        self.x = (self.t - self.covered_count + 0.5) / (self.t + 1)
        self.beta = -1 / (1 - self.alpha) + self.x * (1 / self.alpha + 1 / (1 - self.alpha))
        self.s = self.beta * self.wealth
        if self.clip_radius:
            self.s = max(0.0, self.s)
        self.t += 1


class KT:
    def __init__(self, alpha: float) -> None:
        self.alpha = alpha
        self.t = 1
        self.wealth = 1.0
        self.beta = 0.0
        self.s = 0.0

    def update(self, score: float) -> None:
        g = self.alpha if score <= self.s else -(1 - self.alpha)
        self.wealth -= g * self.s
        self.beta = self.t / (self.t + 1) * self.beta - g / (self.t + 1)
        self.s = self.beta * self.wealth
        self.t += 1


def load_scores() -> np.ndarray:
    raw = pd.read_csv(UPSTREAM / "tests/datasets/raw/djia.csv")
    y = raw.loc[raw["Name"] == "AXP", "Open"].to_numpy(dtype=float)
    forecasts = np.load(UPSTREAM / "tests/datasets/processed/AXP/prophet.npz")["forecasts"]
    if len(y) != len(forecasts):
        raise RuntimeError(f"AXP length mismatch: y={len(y)}, forecast={len(forecasts)}")
    return np.abs(y - forecasts)


def run(scores: np.ndarray, predictor: object) -> dict[str, np.ndarray]:
    radii = np.zeros(len(scores))
    hits = np.zeros(len(scores), dtype=bool)
    for t, score in enumerate(scores):
        radii[t] = predictor.s
        hits[t] = predictor.s >= score
        if t >= BURNIN:
            predictor.update(float(score))
    return {"radii": radii, "hits": hits}


def longest_error_streak(hits: np.ndarray) -> int:
    best = current = 0
    for hit in hits:
        current = 0 if hit else current + 1
        best = max(best, current)
    return best


def metrics(result: dict[str, np.ndarray]) -> dict[str, float | int]:
    radii, hits = result["radii"][BURNIN:], result["hits"][BURNIN:]
    return {
        "coverage": float(hits.mean()),
        "mean_radius": float(radii.mean()),
        "mean_set_size": float((2 * radii).mean()),
        "longest_error_streak": longest_error_streak(hits),
        "n_evaluated": int(len(hits)),
    }


def main() -> None:
    scores = load_scores()
    up_source = run(scores, UniversalPortfolio(ALPHA, correction=0.015))
    up_literal = run(scores, UniversalPortfolio(ALPHA, correction=0.0))
    up_algorithm1_clipped = run(scores, UniversalPortfolio(ALPHA, correction=0.0, clip_radius=True))
    kt = run(scores, KT(ALPHA))
    payload = {
        "protocol": {"alpha": ALPHA, "burnin": BURNIN, "scores": len(scores)},
        "UP_source_adjusted": metrics(up_source),
        "UP_algorithm1_literal": metrics(up_literal),
        "UP_algorithm1_clipped": metrics(up_algorithm1_clipped),
        "KT": metrics(kt),
        "source_adjustment_changes_trajectory": bool(
            not np.allclose(up_source["radii"], up_literal["radii"])
        ),
        "source_adjustment_max_radius_delta": float(np.max(np.abs(up_source["radii"] - up_literal["radii"]))),
    }
    out = ROOT / "outputs/axp_audit.json"
    out.write_text(json.dumps(payload, indent=2) + "\n")
    print(json.dumps(payload, indent=2))


if __name__ == "__main__":
    main()
