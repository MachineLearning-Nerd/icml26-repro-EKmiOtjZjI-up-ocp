# ICML 2026 — Online Conformal Prediction via Universal Portfolio Algorithms

Clean-room evidence audit for [*Online Conformal Prediction via Universal Portfolio Algorithms*](https://arxiv.org/abs/2602.03168) by Tuo Liu, Edgar Dobriban, and Francesco Orabona.

The paper studies online conformal prediction (OCP): produce prediction intervals for arbitrary data streams while targeting long-run `1 - α` coverage and keeping intervals informative. It introduces UP-OCP, a parameter-free method obtained by reducing interval-width updates to a two-asset universal-portfolio problem, and connects linearized regret to coverage guarantees.

## Reproduction result

The recorded local evidence gate passed, but the strict paper-level gate is **NOT_READY**. Four claims have scoped verification and two theorem claims are falsified as written by executable bounded-sinusoid instances.

| Claim | Paper statement | Result | Evidence producer and result |
| --- | --- | --- | --- |
| C1 | Algorithm 1 is parameter-free | **VERIFIED_SCOPED** | `repro/src/audit_axp.py::UniversalPortfolio`; literal update runs without a learning-rate parameter |
| C2 | Theorem 4.3 regret bound | **FALSIFIED_SCOPED** | `repro/src/audit_theorems.py::one_audit`; 500 full trajectories, maximum normalized regret ratio `11.123781` |
| C3 | Theorem 4.4 miscoverage bound | **FALSIFIED_SCOPED** | `repro/src/audit_theorems.py::one_audit`; maximum normalized miscoverage ratio `8.647316` |
| C4 | AXP Table 1 performance | **VERIFIED_SCOPED** | `repro/src/audit_axp.py::main`; literal UP coverage `0.930822`, mean set size `14.637141`, longest error streak `4` |
| C5 | UP dominates KT over the shared AXP target grid | **VERIFIED_SCOPED** | `repro/src/audit_pareto.py::main`; UP strictly dominates KT in all 50 shared-alpha cells |
| C6 | UP tracks volatility and matches or beats tuned controls on synthetic data | **VERIFIED_SCOPED** | `repro/src/audit_sinusoid.py::main`; 100 streams × 3,000 steps, radius/latent correlation `0.937399`, UP size `20.558207` versus best eligible P-control `24.194919` |

These are evidence-local decisions, not a new external judge score. The theorem counterexamples are retained as findings rather than hidden behind aggregate “pass” labels.

## Important public-checkout limitation

The original local audit used an official implementation and data bundle at `upstream/`, pinned to commit `3575f1f94a14620e089422f52cf9e1a6766ec7b1`. That directory is ignored by `.gitignore` and is **not present in this public GitHub handoff**. In particular, the committed scripts expect:

```text
upstream/tests/datasets/raw/djia.csv
upstream/tests/datasets/processed/AXP/prophet.npz
```

Therefore a fresh clone can inspect the evidence JSON and audit code, but cannot rerun the AXP-dependent routes or the test suite until the pinned `upstream/` bundle is supplied. The source-availability limitation is part of the release status.

## Claim production map

| Claim | Producer | Recorded artifact | Key control |
| --- | --- | --- | --- |
| C1 | `audit_axp.py::UniversalPortfolio` | `outputs/axp_audit.json` | Compares literal Algorithm 1 with the source's undocumented alpha adjustment |
| C2 | `audit_theorems.py::one_audit` | `outputs/theorem_audit.json` | Requires all regret cells to satisfy the stated finite bound; retained failing cells |
| C3 | `audit_theorems.py::one_audit` | `outputs/theorem_audit.json` | Requires all coverage cells to satisfy the stated bound; retained failing cells |
| C4 | `audit_axp.py::load_scores` and `main` | `outputs/axp_audit.json` | Separate literal, clipped, source-adjusted, and KT trajectories |
| C5 | `audit_pareto.py::main` | `outputs/pareto_audit.json` | 50 shared alpha targets and pairwise Pareto comparisons |
| C6 | `audit_sinusoid.py::one_sequence` and `main` | `outputs/sinusoid_audit.json` | 100 independent seeds, 3,000 steps, burn-in 300, tuned P-control grid |

`repro/src/gate.py` checks the recorded claim artifacts and writes the consistent publication gate. The original local test run is recorded in `.trackio/logbook/pages/conclusion/page.md`; the current public checkout cannot reproduce it without `upstream/`.

## What each branch does

The original repository had one branch only. It is renamed from `master` to `main`; there are no hidden `orx/*` experiment branches.

| Final branch | Former branch | Purpose |
| --- | --- | --- |
| `main` | `master` | Canonical evidence release, audit code, recorded outputs, and documentation |

## Reproduce after supplying `upstream/`

Use Python 3.12 with NumPy, pandas, and the pinned upstream bundle. From the repository root:

```bash
python -m unittest discover -s repro/tests -v
python repro/src/audit_axp.py
python repro/src/audit_pareto.py
python repro/src/audit_sinusoid.py
python repro/src/audit_theorems.py
python repro/src/gate.py
```

The four recorded unit tests take about five seconds in the original local environment. The final gate is evidence-local and does not convert a falsified theorem into a verification.

Supporting documents:

- [Evidence ledger](docs/EVIDENCE.md)
- [Source audit](docs/SOURCE_AUDIT.md)
- [Source manifest and citation](SOURCE_MANIFEST.md)
- [Audit report](AUDIT_REPORT.md)
- [Branch audit](BRANCH_AUDIT.md)
- [Publication gate](publication_gate.json)

## Paper citation

```bibtex
@article{liu2026online,
  title={Online Conformal Prediction via Universal Portfolio Algorithms},
  author={Liu, Tuo and Dobriban, Edgar and Orabona, Francesco},
  journal={arXiv preprint arXiv:2602.03168},
  year={2026},
  note={ICML 2026}
}
```

Paper page: [arXiv:2602.03168](https://arxiv.org/abs/2602.03168). OpenReview record: [EKmiOtjZjI](https://openreview.net/forum?id=EKmiOtjZjI).

## Thank you

Thank you to Tuo Liu, Edgar Dobriban, and Francesco Orabona for the clear connection between online conformal coverage, regret, and universal portfolios, and for making the algorithmic assumptions inspectable. This repository is an independent reproduction audit that preserves both supporting evidence and counterexamples.

Maintained by [MachineLearning-Nerd](https://github.com/MachineLearning-Nerd).
