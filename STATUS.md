# Status — Online Conformal Prediction via Universal Portfolio Algorithms

## Current release

- Repository target: `MachineLearning-Nerd/icml26-online-conformal-prediction-universal-portfolio`
- Paper: *Online Conformal Prediction via Universal Portfolio Algorithms*
- OpenReview: `EKmiOtjZjI`
- arXiv: `2602.03168v1`
- Evidence release gate: **PASSED**
- Overall result: **MIXED_RESULTS**
- Strict paper-level gate: **NOT_READY**
- Recorded local test run: passed in the original environment
- Fresh public-clone reproduction: **BLOCKED_MISSING_UPSTREAM**
- External score claimed: **no**

## Claim status

| Claim | Final status | Scope or limitation |
| --- | --- | --- |
| C1 | `VERIFIED_SCOPED` | Structural Algorithm 1 audit; official implementation is not included in the public tree |
| C2 | `FALSIFIED_SCOPED` | Theorem 4.3 finite regret inequality fails on retained bounded-sinusoid cells |
| C3 | `FALSIFIED_SCOPED` | Theorem 4.4 finite miscoverage inequality fails on retained bounded-sinusoid cells |
| C4 | `VERIFIED_SCOPED` | Literal AXP route matches the recorded Table 1-level result; requires ignored upstream data |
| C5 | `VERIFIED_SCOPED` | 50 shared AXP alpha cells; UP strictly dominates KT in the recorded comparison |
| C6 | `VERIFIED_SCOPED` | 100 full sinusoid streams; independent P-control comparison |

## Recorded evidence

- Literal UP AXP coverage: `0.9308219178`
- Literal UP AXP mean set size: `14.6371412278`
- Literal UP AXP longest error streak: `4`
- Source-adjusted UP AXP coverage/size: `0.9482876712` / `15.6162035756`
- KT AXP coverage/size/streak: `0.9174657534` / `16.6008926826` / `15`
- Maximum Theorem 4.3 normalized regret ratio: `11.1237809260`
- Maximum Theorem 4.4 normalized miscoverage ratio: `8.6473163239`
- Sinusoid UP correlation with latent volatility: `0.9373986796`
- Sinusoid UP versus best eligible P-control size: `20.5582070875` versus `24.1949185185`
- Upstream source pin used by original local audit: `3575f1f94a14620e089422f52cf9e1a6766ec7b1`

## Reproduction boundary

`upstream/` is ignored and absent from the public clone. Until the pinned bundle is supplied, `repro/tests` and AXP routes cannot run from a clean checkout. The committed JSON files are preserved local-audit outputs, not silently regenerated public-clone results.
