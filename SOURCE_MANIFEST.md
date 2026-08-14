# Source manifest

## Paper

- Title: *Online Conformal Prediction via Universal Portfolio Algorithms*
- Authors: Tuo Liu; Edgar Dobriban; Francesco Orabona
- arXiv: [2602.03168v1](https://arxiv.org/abs/2602.03168)
- OpenReview: [EKmiOtjZjI](https://openreview.net/forum?id=EKmiOtjZjI)
- Submitted: 3 February 2026
- Primary paper source: external arXiv record; no TeX archive is committed here

## Claim anchors

| Claim | Paper anchor | Local producer | Output |
| --- | --- | --- | --- |
| C1 | Algorithm 1 | `repro/src/audit_axp.py::UniversalPortfolio` | `outputs/axp_audit.json` |
| C2 | Theorem 4.3 | `repro/src/audit_theorems.py::one_audit` | `outputs/theorem_audit.json` |
| C3 | Theorem 4.4 | `repro/src/audit_theorems.py::one_audit` | `outputs/theorem_audit.json` |
| C4 | Section 5.1, Table 1 | `repro/src/audit_axp.py::main` | `outputs/axp_audit.json` |
| C5 | Section 5.1, Pareto grid | `repro/src/audit_pareto.py::main` | `outputs/pareto_audit.json` |
| C6 | Synthetic experiment and Figure 4 | `repro/src/audit_sinusoid.py::main` | `outputs/sinusoid_audit.json` |

## Upstream provenance

- Original local source bundle: `upstream/`
- Pinned upstream commit: `3575f1f94a14620e089422f52cf9e1a6766ec7b1`
- Public status: **not included**; excluded by `.gitignore`
- Required AXP files: `upstream/tests/datasets/raw/djia.csv` and `upstream/tests/datasets/processed/AXP/prophet.npz`

## Repository provenance

- Original repository: `MachineLearning-Nerd/icml26-repro-EKmiOtjZjI-up-ocp`
- Original tip audited: `369fbe08f77210606647e3007d944f879f98107d`
- Target repository: `MachineLearning-Nerd/icml26-online-conformal-prediction-universal-portfolio`
- Target default branch: `main`
- Final attribution: `MachineLearning-Nerd <MachineLearning-Nerd@users.noreply.github.com>`
