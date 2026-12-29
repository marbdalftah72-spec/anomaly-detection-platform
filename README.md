![Anomaly Detection logo](docs/assets/logo.svg)

# Anomaly Detection Platform

[![CI](https://github.com/marbdalftah72-spec/anomaly-detection-platform/actions/workflows/ci.yml/badge.svg)](https://github.com/marbdalftah72-spec/anomaly-detection-platform/actions/workflows/ci.yml)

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


## 🖼️ Project Snapshot

<p align="center"><img src="https://capsule-render.vercel.app/api?type=waving&color=0:11998e,100:38ef7d&height=160&section=header&text=Anomaly%20Detection%20Platform&fontSize=36&fontColor=ffffff&animation=fadeIn" alt="Anomaly Detection Platform cover" width="100%"/></p>

<p align="center"><a href="https://github.com/marbdalftah72-spec/anomaly-detection-platform"><img src="https://github-readme-stats.vercel.app/api/pin/?username=marbdalftah72-spec&repo=anomaly-detection-platform&theme=tokyonight&hide_border=true" alt="Anomaly Detection Platform card"/></a></p>

<p align="center"><a href="https://marbdalftah72-spec.github.io/portfolio/">🌐 Portfolio</a> · <a href="https://github.com/marbdalftah72-spec">GitHub Profile</a></p
