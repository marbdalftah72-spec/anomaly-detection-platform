# API

`AnomalyAPI().detect(values, detector='zscore', threshold=None)` returns dict with `anomalies`, `scores`, `summary`. Also `detect_ensemble`, `detect_multivariate(rows)`, `evaluate(values, truth)`, `health()`, `list_detectors()`. Errors raise `ValueError` with a clear message.
