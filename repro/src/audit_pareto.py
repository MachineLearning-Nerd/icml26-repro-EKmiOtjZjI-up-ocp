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
