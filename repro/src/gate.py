"""Write the evidence-local publication gate from recorded audit outputs."""

from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]


def load(name: str) -> dict:
    return json.loads((ROOT / "outputs" / name).read_text())


def main() -> None:
    axp = load("axp_audit.json")
    pareto = load("pareto_audit.json")
    sinusoid = load("sinusoid_audit.json")
    theorem = load("theorem_audit.json")

    assert axp["UP_algorithm1_literal"]["coverage"] >= 0.92
    assert axp["UP_algorithm1_literal"]["longest_error_streak"] == 4
    assert pareto["UP_strictly_dominates_KT_cells"] == 50
    assert sinusoid["up_tracks_volatility"]
    assert sinusoid["up_matches_or_beats_best_tuned_pcontrol_size"]
    assert not theorem["theorem_4_3_all_cells_pass"]
    assert not theorem["theorem_4_4_all_cells_pass"]

    gate = {
        "schema_version": 2,
        "paper": {
            "openreview_id": "EKmiOtjZjI",
            "title": "Online Conformal Prediction via Universal Portfolio Algorithms",
            "arxiv": "2602.03168v1",
        },
        "repository": {
            "owner": "MachineLearning-Nerd",
            "original_name": "icml26-repro-EKmiOtjZjI-up-ocp",
            "target_name": "icml26-online-conformal-prediction-universal-portfolio",
            "default_branch": "main",
        },
        "evidence_release_gate": "PASSED",
        "overall_status": "MIXED_RESULTS",
        "strict_paper_gate": "NOT_READY",
        "recorded_local_tests_passed": True,
        "public_clone_reproduction": "BLOCKED_MISSING_UPSTREAM",
        "substantive_claims": 6,
        "claims_verified_scoped": 4,
        "claims_falsified_scoped": 2,
        "claims_blocked": 0,
        "outcomes": {
            "VERIFIED_SCOPED": ["C1", "C4", "C5", "C6"],
            "FALSIFIED_SCOPED": ["C2", "C3"],
            "BLOCKED": [],
        },
        "claim_results": {
            "C1": "VERIFIED_SCOPED_PARAMETER_FREE_ALGORITHM",
            "C2": "FALSIFIED_SCOPED_THEOREM_4_3_REGRET_BOUND",
            "C3": "FALSIFIED_SCOPED_THEOREM_4_4_MIS_COVERAGE_BOUND",
            "C4": "VERIFIED_SCOPED_AXP_TABLE_RESULT",
            "C5": "VERIFIED_SCOPED_AXP_PARETO_GRID",
            "C6": "VERIFIED_SCOPED_SYNTHETIC_SINUSOID",
        },
        "upstream": {
            "path": "upstream/",
            "commit": "3575f1f94a14620e089422f52cf9e1a6766ec7b1",
            "publicly_included": False,
            "required_for": ["C4", "C5", "repro/tests"],
        },
        "publication": {
            "status": "PUBLIC_GITHUB_HANDOFF_ONLY",
            "external_score_claimed": False,
        },
        "scope": (
            "C1, C4, C5, and C6 pass scoped evidence routes. C2 and C3 "
            "are falsified on retained bounded-sinusoid cells. The public clone "
            "does not include the pinned upstream implementation/data bundle, "
            "so AXP routes and tests are not freshly rerunnable without it."
        ),
    }
    payload = json.dumps(gate, indent=2) + "\n"
    for output_path in (
        ROOT / "publication_gate.json",
        ROOT / "outputs/publication_gate.json",
        ROOT / "outputs/local_gate.json",
    ):
        output_path.write_text(payload)
    print(payload, end="")


if __name__ == "__main__":
    main()
