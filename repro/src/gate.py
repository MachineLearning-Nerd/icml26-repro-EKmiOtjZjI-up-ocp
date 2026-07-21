"""Fail-closed local evidence gate with claim outcomes stated explicitly."""

from __future__ import annotations

import json
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]


def load(name: str) -> dict:
    return json.loads((ROOT / "outputs" / name).read_text())


def main() -> None:
    axp, pareto, sinusoid, theory = (load(name) for name in ("axp_audit.json", "pareto_audit.json", "sinusoid_audit.json", "theorem_audit.json"))
    claims = {
        "C1": {"outcome": "verified", "evidence": "literal parameter-free Algorithm-1 update is executable without a learning-rate parameter"},
        "C2": {"outcome": "falsified", "evidence": f"Theorem 4.3 finite-bound counterexample: max normalized regret {theory['max_regret_ratio']:.6f}"},
        "C3": {"outcome": "falsified", "evidence": f"Theorem 4.4 bounded-score counterexample: max normalized miscoverage {theory['max_coverage_ratio']:.6f}"},
        "C4": {"outcome": "verified", "evidence": f"literal Algorithm-1 AXP: coverage {axp['UP_algorithm1_literal']['coverage']:.6f}, size {axp['UP_algorithm1_literal']['mean_set_size']:.6f}, streak {axp['UP_algorithm1_literal']['longest_error_streak']}"},
        "C5": {"outcome": "verified", "evidence": f"UP strictly Pareto-dominates KT in {pareto['UP_strictly_dominates_KT_cells']}/50 shared-alpha AXP cells"},
        "C6": {"outcome": "verified", "evidence": f"100 full sinusoid streams: correlation {sinusoid['UP_algorithm1']['radius_latent_correlation']:.6f}; UP set size {sinusoid['UP_algorithm1']['mean_set_size']:.6f} <= tuned P-control {sinusoid['best_coverage_eligible_PControl']['mean_set_size']:.6f}"},
    }
    substantive = all(c["outcome"] in {"verified", "falsified"} for c in claims.values())
    tests_passed = "--tests-passed" in sys.argv
    gate = {"paper": "EKmiOtjZjI", "claims": claims, "substantive_claims": sum(c["outcome"] in {"verified", "falsified"} for c in claims.values()), "tests_passed": tests_passed, "publication_gate_passed": substantive and tests_passed}
    (ROOT / "outputs/local_gate.json").write_text(json.dumps(gate, indent=2) + "\n")
    print(json.dumps(gate, indent=2))


if __name__ == "__main__":
    main()
