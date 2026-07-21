# Evidence and scope

The independent, literal Algorithm-1 reconstruction matches the paper's AXP
Table-1-level UP result: coverage `0.930822`, mean set size `14.637141`, and
longest error streak `4`; KT gives `0.917466`, `16.600893`, and `15`.

The released code and cached `AXP.pkl` use an undocumented `alpha -= 0.015`
adjustment. That execution yields coverage `0.948288` and set size `15.61`, so
it is not silently used as evidence for the paper table.

The full 50-alpha AXP sweep has literal UP strictly dominate KT on coverage and
mean set size in every shared target cell. The exact published sinusoid protocol
was run for 100 independent 3,000-step streams; literal UP's radius/latent
correlation is `0.9374`, with high-minus-low radius `17.78`, and it uses a
smaller mean set size than the best coverage-eligible tuned P-control grid cell.

Theorem 4.3 and Theorem 4.4 are **falsified as written** by retained bounded
sinusoid instances at high alpha: across 500 full trajectories the largest
normalized linear-regret bound violation is `11.12`, and the largest normalized
miscoverage-bound violation is `8.65`. These are recorded as falsifications,
not presented as theorem verification.
