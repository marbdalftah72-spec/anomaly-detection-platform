# Evaluation

`synthetic.generate_series` injects known anomalies; `scoring.evaluate` computes precision, recall, F1 from predicted vs true indices. Tune thresholds on labelled data; prefer recall for safety monitoring, precision for paging alerts.
