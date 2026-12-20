# Detectors

- **zscore**: |x-mean|/std > threshold (default 3).
- **mad**: robust modified z using median absolute deviation (0.6745*(x-median)/MAD).
- **iqr**: outside Q1-1.5*IQR .. Q3+1.5*IQR; score is distance in IQR units.
- **ewma**: deviation from exponentially weighted moving average.
- **rolling**: z-score against preceding window only (causal, no leakage).
- **Mahalanobis (diagonal)**: per-feature standardised distance for multivariate rows.
- **Seasonal residual**: subtract trend + seasonal index, detect on residuals.

Choose MAD/IQR for heavy-tailed data, rolling/streaming for live feeds, ensemble when false positives are costly.
