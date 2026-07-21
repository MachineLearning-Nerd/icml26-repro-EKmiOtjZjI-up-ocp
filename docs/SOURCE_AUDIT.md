# Source audit

The official repository contains the Universal Portfolio implementation, AXP raw
market data, cached Prophet forecasts, synthetic generators, configuration files,
and result/plot artifacts. Its `UniversalPortfolio` class applies a finite-sample
`alpha -= 0.015` adjustment; this source behavior will be compared explicitly to
the paper's Algorithm 1 rather than silently inherited by the independent check.

The claimed AXP result is reproducible from the supplied `djia.csv` and
`processed/AXP/prophet.npz`, avoiding an external forecasting dependency for the
evaluation path.
