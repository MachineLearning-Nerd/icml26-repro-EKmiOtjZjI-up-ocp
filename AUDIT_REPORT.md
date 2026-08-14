# Repository audit report

## Decision

This repository is suitable as a transparent evidence handoff, but not as a self-contained fresh clone reproduction. The recorded local audit has **MIXED_RESULTS**:

- C1, C4, C5, and C6 pass their scoped evidence contracts;
- C2 and C3 fail as written on retained executable bounded-sinusoid instances;
- the official `upstream/` implementation/data bundle is absent from the public Git tree, so AXP routes and unit tests cannot be rerun without an external handoff;
- no external judge score is claimed.

## Paper summary

The paper proposes UP-OCP, a parameter-free online conformal prediction method. Prediction interval radii are generated from a universal-portfolio process over a two-asset market. The theoretical route translates linearized regret into miscoverage control; the experimental route compares size/coverage trade-offs on AXP time series and synthetic sinusoidal scores.

## Claim-to-evidence decision

| Claim | Decision | Reason |
| --- | --- | --- |
| C1 | `VERIFIED_SCOPED` | Literal parameter-free update is independently implemented and checked |
| C2 | `FALSIFIED_SCOPED` | Maximum normalized regret ratio `11.123781` exceeds the claimed bound |
| C3 | `FALSIFIED_SCOPED` | Maximum normalized miscoverage ratio `8.647316` exceeds the claimed bound |
| C4 | `VERIFIED_SCOPED` | Literal AXP result matches recorded Table 1-level metrics; source files are missing publicly |
| C5 | `VERIFIED_SCOPED` | UP strictly dominates KT across 50 shared AXP targets in the recorded audit |
| C6 | `VERIFIED_SCOPED` | 100-stream sinusoid audit shows volatility tracking and smaller size than eligible P-control |

## Reproduction boundary

The local result bundle is inspectable in committed JSON and Trackio logs. A fresh clone lacks `upstream/`, which is both a data dependency and the path used by `audit_axp.py`. The public release therefore reports the limitation explicitly and does not imply that `python -m unittest` passes in the current checkout.

## Gate state

- Evidence release gate: **PASSED**
- Overall status: **MIXED_RESULTS**
- Strict paper-level gate: **NOT_READY**
- Scoped verified claims: `4/6`
- Scoped falsified claims: `2/6`
- Public-clone reproduction: **BLOCKED_MISSING_UPSTREAM**
- External score claimed: **no**
