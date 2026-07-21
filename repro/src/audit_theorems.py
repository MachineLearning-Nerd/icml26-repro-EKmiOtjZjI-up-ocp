"""Numeric theorem-instance audits for Theorems 4.3 and 4.4."""

from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np

from audit_axp import UniversalPortfolio
from audit_sinusoid import one_sequence


ROOT = Path(__file__).resolve().parents[2]


def f_bound(T: int, alpha: float, u: float) -> float:
    a = abs(u)
    if a == 0:
        return 0.0
    first = a * math.sqrt(2 * T * alpha * (1-alpha) * math.log(4 * (T+1) ** (3/(2*alpha)) * (1-alpha) * a*a + 1))
    second = 4/3 * a * (math.log(3 * a * math.sqrt(T+1)) - 1)
    return max(first, second)


def one_audit(scores: np.ndarray, alpha: float, comparators: list[float]) -> dict[str, float | bool]:
    pred = UniversalPortfolio(alpha, correction=0.0, clip_radius=True)
    gradients, actions = [], []
    for score in scores:
        actions.append(pred.s)
        g = alpha if score <= pred.s else -(1-alpha)
        gradients.append(g)
        pred.update(float(score))
    g, b, T = np.asarray(gradients), np.asarray(actions), len(scores)
    ratios = []
    for u in comparators:
        bound = f_bound(T, alpha, u)
        regret = float(np.sum(g * (b-u)))
        ratios.append(regret / bound if bound else 0.0)
    D = float(np.max(scores))
    eps = (math.log(1 + (1-alpha)*D*(T+1)) + .5*math.log(math.pi*(T+1))) / T
    misc = float(abs(g.mean()))
    coverage_bound = eps + math.sqrt(2*alpha*(1-alpha)*eps)
    return {"max_regret_ratio": float(max(ratios)), "miscoverage": misc, "coverage_bound": coverage_bound, "coverage_ratio": misc / coverage_bound, "all_regrets_pass": bool(max(ratios) <= 1+1e-10), "coverage_pass": bool(misc <= coverage_bound+1e-12)}


def main() -> None:
    rows = []
    for alpha in (0.05, 0.2, 0.5, 0.8, 0.95):
        for seed in range(100):
            scores, _ = one_sequence(seed)
            row = one_audit(scores, alpha, [-20, -10, -5, -1, 0, 1, 5, 10, 20])
            row.update({"alpha": alpha, "seed": seed})
            rows.append(row)
    payload = {
        "protocol": {"sequences": len(rows), "horizon": 3000, "score_envelope": "D (q=0), measured per sequence", "comparators": [-20, -10, -5, -1, 0, 1, 5, 10, 20]},
        "max_regret_ratio": max(r["max_regret_ratio"] for r in rows),
        "max_coverage_ratio": max(r["coverage_ratio"] for r in rows),
        "theorem_4_3_all_cells_pass": all(r["all_regrets_pass"] for r in rows),
        "theorem_4_4_all_cells_pass": all(r["coverage_pass"] for r in rows),
        "rows": rows,
    }
    (ROOT / "outputs/theorem_audit.json").write_text(json.dumps(payload, indent=2) + "\n")
    print(json.dumps({k: v for k, v in payload.items() if k != "rows"}, indent=2))


if __name__ == "__main__":
    main()
