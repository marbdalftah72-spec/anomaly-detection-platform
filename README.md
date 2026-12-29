<div align="center">

<img src="docs/assets/logo.svg" alt="Anomaly Detection Platform logo" width="96" />

# Anomaly Detection Platform

[![CI](https://github.com/marbdalftah72-spec/anomaly-detection-platform/actions/workflows/ci.yml/badge.svg)](https://github.com/marbdalftah72-spec/anomaly-detection-platform/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-stdlib%20only-2EA44F)
![Tests](https://img.shields.io/badge/Tests-50%2B%20unittest-blue)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

A runnable, Python-standard-library-only platform for univariate, multivariate, seasonal, and streaming anomaly detection — complete with ensemble scoring, alert rules, JSON persistence, multi-format reporting, a CLI, and an in-process Python API.

</div>

---

## Architecture Pipeline

```mermaid
flowchart LR
    A["Ingestion\n(CLI / API / Synthetic / Stream)"] --> B["Detectors\n(Z-score, MAD, IQR, EWMA,\nRolling Z, Mahalanobis, Seasonal)"]
    B --> C["Ensemble Scoring\n(Voting, Score Normalization\n& Severity Grading)"]
    C --> D["Alert Rules & Reports\n(Cooldown Dedup, JSON,\nCSV / Markdown / HTML)"]
```

---

## Capabilities

- **Univariate detectors:** Z-score, MAD (robust), IQR fences, EWMA, and rolling Z-score
- **Multivariate monitoring:** Diagonal Mahalanobis distance and correlation monitoring
- **Time-series analysis:** Seasonal decomposition and residual anomaly detection
- **Streaming detection:** Online detector operating over a bounded window
- **Ensemble scoring:** Voting, score normalization, and severity grading
- **Alerting:** Alert rules with cooldown deduplication
- **Persistence & reporting:** JSON persistence with CSV, Markdown, and HTML report generation
- **Synthetic data & evaluation:** Built-in synthetic data generator for demos and precision/recall/F1 evaluation
- **Input validation:** Dedicated validation layer with clear errors and zero third-party dependencies

---

## Quick Start / Usage

### CLI

```bash
python3 -m anomaly_platform.cli demo
python3 -m anomaly_platform.cli detectors
python3 -m anomaly_platform.cli detect --values 10,11,10,12,11,10,95,11,10
python3 -m anomaly_platform.cli detect --values 10,11,10,12,11,10,95 --detector mad --format markdown
```

### Python API

```python
from anomaly_platform.api import AnomalyAPI

api = AnomalyAPI()
result = api.detect([10, 11, 10, 12, 11, 10, 95, 11], detector="zscore")
print(result["anomalies"], result["summary"])
print(api.health(), api.list_detectors())
```

### Run Tests

```bash
python3 -m unittest discover -s tests -v
```

---

## Repository Layout

- `anomaly_platform/` — 16 modules (`models`, `stats`, `validation`, `detectors`, `multivariate`, `timeseries`, `streaming`, `scoring`, `alerts`, `persistence`, `reporting`, `pipeline`, `api`, `cli`, `utils`, `synthetic`)
- `tests/` — `unittest` suite (50+ tests)
- `docs/` — architecture, detectors, API, and CLI guides

---

## Scope & Limitations

- **Zero third-party dependencies:** Built exclusively on the Python standard library; no NumPy, SciPy, or ML frameworks are required or bundled.
- **In-process API:** `AnomalyAPI` is an API-like in-process Python interface rather than a deployed HTTP/REST server.
- **Lightweight storage:** Persistence is file-based JSON rather than an external database or distributed message bus.
- **Bounded streaming:** Online detection uses a bounded in-memory window suited for local and prototype workflows rather than high-throughput distributed stream processing.

---

## License

MIT — see `LICENSE`.

---

<p align="center">
  <a href="https://marbdalftah72-spec.github.io/portfolio/">Portfolio</a> ·
  <a href="https://github.com/marbdalftah72-spec">GitHub Profile</a>
</p>