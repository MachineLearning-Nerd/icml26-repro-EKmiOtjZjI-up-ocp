# Claims 5-6


---
<!-- trackio-cell
{"type": "markdown", "id": "cell_e9b2b963e1d4", "created_at": "2026-07-21T04:04:54+00:00", "title": "Pareto and sinusoid"}
-->
UP strictly dominates KT in all 50 shared-alpha AXP cells and tracks synthetic volatility over 100 full streams.


---
<!-- trackio-cell
{"type": "code", "id": "cell_cd7471b2c881", "created_at": "2026-07-21T04:04:57+00:00", "title": "Full Pareto and sinusoid protocols", "command": ["python", "repro/src/audit_pareto.py"], "exit_code": 0, "duration_s": 0.637}
-->
````bash
$ python repro/src/audit_pareto.py
````

exit 0 · 0.6s


````python title=audit_pareto.py
"""AXP 50-target Pareto audit using the released score stream."""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np

from audit_axp import BURNIN, KT, UniversalPortfolio, load_scores, metrics, run


ROOT = Path(__file__).resolve().parents[2]


def main() -> None:
    scores = load_scores()
    rows = []
    for alpha in np.linspace(0.05, 0.25, 50):
        up = metrics(run(scores, UniversalPortfolio(float(alpha), 0.0, clip_radius=True)))
        kt = metrics(run(scores, KT(float(alpha))))
        rows.append({"alpha": float(alpha), "UP": up, "KT": kt})

    # Direct pairwise Pareto comparison at each shared alpha target.
    up_pareto_dominates = sum(
        r["UP"]["coverage"] >= r["KT"]["coverage"] and r["UP"]["mean_set_size"] <= r["KT"]["mean_set_size"]
        for r in rows
    )
    up_strictly_dominates = sum(
        r["UP"]["coverage"] > r["KT"]["coverage"] and r["UP"]["mean_set_size"] < r["KT"]["mean_set_size"]
        for r in rows
    )
    # A point is dominated if KT has at least as good coverage and no larger set.
    up_dominated = sum(
        r["KT"]["coverage"] >= r["UP"]["coverage"] and r["KT"]["mean_set_size"] <= r["UP"]["mean_set_size"]
        for r in rows
    )
    payload = {
        "protocol": {"dataset": "AXP", "burnin": BURNIN, "targets": 50, "alpha_min": 0.05, "alpha_max": 0.25},
        "rows": rows,
        "UP_pareto_dominates_KT_cells": up_pareto_dominates,
        "UP_strictly_dominates_KT_cells": up_strictly_dominates,
        "UP_dominated_by_KT_cells": up_dominated,
        "UP_dominates_KT_every_shared_target": bool(up_pareto_dominates == len(rows)),
    }
    (ROOT / "outputs/pareto_audit.json").write_text(json.dumps(payload, indent=2) + "\n")
    print(json.dumps({k: v for k, v in payload.items() if k != "rows"}, indent=2))


if __name__ == "__main__":
    main()

````


````output
{
  "protocol": {
    "dataset": "AXP",
    "burnin": 100,
    "targets": 50,
    "alpha_min": 0.05,
    "alpha_max": 0.25
  },
  "UP_pareto_dominates_KT_cells": 50,
  "UP_strictly_dominates_KT_cells": 50,
  "UP_dominated_by_KT_cells": 0,
  "UP_dominates_KT_every_shared_target": true
}

````


---
<!-- trackio-cell
{"type": "code", "id": "cell_c5f8a1b80f36", "created_at": "2026-07-21T04:04:59+00:00", "title": "Synthetic volatility protocol", "command": ["python", "repro/src/audit_sinusoid.py"], "exit_code": 0, "duration_s": 1.569}
-->
````bash
$ python repro/src/audit_sinusoid.py
````

exit 0 · 1.6s


````python title=audit_sinusoid.py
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

````


````output
{
  "protocol": {
    "seeds": 100,
    "T": 3000,
    "burnin": 300,
    "period": 200,
    "magnitude": 10,
    "offset": 2,
    "noise_sd": 0.3
  },
  "UP_algorithm1": {
    "coverage": 0.9351851851851855,
    "mean_set_size": 20.558207087481133,
    "radius_latent_correlation": 0.9373986796008198,
    "high_minus_low_radius": 17.779760717220277
  },
  "PControl_grid": {
    "0.1": {
      "coverage": 0.9305740740740741,
      "mean_set_size": 32.73588074074224,
      "radius_latent_correlation": 0.10852241379859003,
      "high_minus_low_radius": 0.3385192307692087
    },
    "0.25": {
      "coverage": 0.9518185185185187,
      "mean_set_size": 32.73510925926127,
      "radius_latent_correlation": 0.2589146362262877,
      "high_minus_low_radius": 0.48783284023668133
    },
    "0.5": {
      "coverage": 0.9518592592592596,
      "mean_set_size": 31.243607407408618,
      "radius_latent_correlation": 0.4151423921830928,
      "high_minus_low_radius": 1.5191420118342722
    },
    "1.0": {
      "coverage": 0.9518518518518521,
      "mean_set_size": 28.40083703703501,
      "radius_latent_correlation": 0.5969283626203626,
      "high_minus_low_radius": 3.785650887573967
    },
    "2.0": {
      "coverage": 0.9511037037037039,
      "mean_set_size": 24.19491851851829,
      "radius_latent_correlation": 0.804510778256292,
      "high_minus_low_radius": 8.22911242603551
    }
  },
  "best_coverage_eligible_PControl": {
    "lr": "2.0",
    "coverage": 0.9511037037037039,
    "mean_set_size": 24.19491851851829,
    "radius_latent_correlation": 0.804510778256292,
    "high_minus_low_radius": 8.22911242603551
  },
  "up_tracks_volatility": true,
  "up_matches_or_beats_best_tuned_pcontrol_size": true
}

````
