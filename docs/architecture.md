# Architecture

Layers: models/stats/validation (core) -> detectors/multivariate/timeseries/streaming (detection) -> scoring/alerts (decision) -> pipeline/api/cli (interfaces) -> persistence/reporting (outputs). All stdlib. Detectors share `scores(values)` and `detect(values)` contracts returning `Anomaly` records. Ensemble normalises scores before voting. Streaming keeps a bounded deque window so memory is O(window).
