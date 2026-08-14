# Evidence ledger

This ledger separates the paper's universal statements from the finite contracts and source-scale protocols executed by the local audit. `VERIFIED_SCOPED` means the recorded route passed its declared checks. `FALSIFIED_SCOPED` means a retained executable instance violates the literal statement under the tested assumptions.

## C1 — parameter-free Algorithm 1

`repro/src/audit_axp.py::UniversalPortfolio` implements the Algorithm-1 state update without a learning-rate parameter. The audit also runs the released source behavior separately and detects its undocumented `alpha -= 0.015` adjustment. The two trajectories differ, with maximum radius delta `9.1589681252`.

Result: **VERIFIED_SCOPED** for the parameter-free update structure.

## C2 — Theorem 4.3 regret bound

`repro/src/audit_theorems.py::one_audit` evaluates 5 alpha values × 100 seeds, 3,000 steps per seed, and comparators `[-20,-10,-5,-1,0,1,5,10,20]`. The largest normalized regret ratio is `11.1237809260`; the all-cells bound check is false.

Result: **FALSIFIED_SCOPED** as written for the tested bounded-sinusoid protocol.

## C3 — Theorem 4.4 miscoverage bound

The same theorem audit computes the stated finite coverage bound on all 500 trajectories. The largest normalized miscoverage ratio is `8.6473163239`; the all-cells coverage check is false.

Result: **FALSIFIED_SCOPED** as written for the tested bounded-sinusoid protocol.

## C4 — AXP Table 1

`repro/src/audit_axp.py::load_scores` reads the AXP target and cached forecasts from the pinned upstream bundle, then `main` compares literal UP, clipped UP, source-adjusted UP, and KT after a 100-step burn-in over 2,920 evaluated points. The literal route records coverage `0.9308219178`, mean set size `14.6371412278`, and longest error streak `4`. KT records `0.9174657534`, `16.6008926826`, and `15`. The source's alpha adjustment materially changes the result and is not silently used as the paper-table result.

Result: **VERIFIED_SCOPED**, conditional on the missing pinned upstream data bundle.

## C5 — AXP Pareto comparison

`repro/src/audit_pareto.py::main` evaluates 50 shared alpha targets from `.05` to `.25`, with literal UP and KT on the same AXP score stream. The recorded result says UP strictly Pareto-dominates KT in all 50 shared cells.

Result: **VERIFIED_SCOPED**, conditional on the missing pinned upstream data bundle.

## C6 — synthetic sinusoid experiment

`repro/src/audit_sinusoid.py::main` runs 100 independent streams of length 3,000, with period 200, magnitude 10, offset 2, noise standard deviation `.3`, and burn-in 300. UP coverage is `0.9351851852`, mean set size `20.5582070875`, radius/latent correlation `0.9373986796`, and high-minus-low radius `17.7797607172`. The best coverage-eligible P-control cell has learning rate `2.0`, coverage `0.9511037037`, and mean set size `24.1949185185`.

Result: **VERIFIED_SCOPED** for this independent synthetic protocol.

## Public reproduction boundary

The local audit used `upstream/` at commit `3575f1f94a14620e089422f52cf9e1a6766ec7b1`. Because `.gitignore` excludes that directory and the public Git tree does not contain it, a fresh clone cannot run the AXP routes or the unit tests. This limitation is recorded in the gate rather than hidden.

## Evidence path

```text
paper claim → protocol → producer script → recorded JSON
→ retained failure/control → publication gate
```

The machine-readable artifacts are under `outputs/`; the original local execution log is preserved under `.trackio/logbook/pages/`.
