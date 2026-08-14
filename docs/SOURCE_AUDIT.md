# Source audit

## Paper source

The primary source is [arXiv:2602.03168v1](https://arxiv.org/abs/2602.03168). The paper's Algorithm 1 defines the UP-OCP radius update; Theorems 4.3 and 4.4 state the regret and miscoverage guarantees; Section 5 and the appendices define the AXP and synthetic experiments.

## Official implementation and data

The original local audit used an official implementation/data bundle under `upstream/` at commit `3575f1f94a14620e089422f52cf9e1a6766ec7b1`. It contains the Universal Portfolio implementation, AXP raw market data, cached Prophet forecasts, synthetic generators, and experiment artifacts.

That directory is ignored by `.gitignore` and absent from this public handoff. No public upstream URL is recorded in the repository, so this audit does not invent one. The exact missing paths are:

```text
upstream/tests/datasets/raw/djia.csv
upstream/tests/datasets/processed/AXP/prophet.npz
```

## Source discrepancy

The released `UniversalPortfolio` behavior applies `alpha -= 0.015`. The independent audit compares that behavior with the literal paper Algorithm 1 and records the difference in `outputs/axp_audit.json`. The source-adjusted trajectory is not substituted for the literal paper-table claim.
