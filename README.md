# Anomaly Detection Platform

A runnable Python-standard-library-only platform for univariate,
multivariate, seasonal and streaming anomaly detection, with ensemble scoring,
alert rules, persistence, reporting, a CLI and an API-like in-process interface.

## Features
- Detectors: Z-score, MAD (robust), IQR fences, EWMA, rolling Z-score
- Multivariate diagonal Mahalanobis and correlation monitoring
- Seasonal decomposition and residual detection
- Streaming online detector with bounded window
- Ensemble voting / score normalisation and severity grading
- Alert rules with cooldown deduplication
- JSON persistence, CSV / Markdown / HTML reporting
- Synthetic data generation for demos and evaluation (precision/recall/F1)
- Validation layer with clear errors; no third-party dependencies

## Quick start
```bash
python3 -m anomaly_platform.cli demo
python3 -m anomaly_platform.cli detectors
python3 -m anomaly_platform.cli detect --values 10,11,10,12,11,10,95,11,10
python3 -m anomaly_platform.cli detect --values 10,11,10,12,11,10,95 --detector mad --format markdown
python3 -m unittest discover -s tests -v
```

## Python API
```python
from anomaly_platform.api import AnomalyAPI
api = AnomalyAPI()
result = api.detect([10,11,10,12,11,10,95,11], detector="zscore")
print(result["anomalies"], result["summary"])
print(api.health(), api.list_detectors())
```

## Layout
- `anomaly_platform/` — 16 modules (models, stats, validation, detectors,
  multivariate, timeseries, streaming, scoring, alerts, persistence,
  reporting, pipeline, api, cli, utils, synthetic)
- `tests/` — unittest suite (50+ tests)
- `docs/` — architecture, detectors, API and CLI guides

## License
MIT — see LICENSE.
