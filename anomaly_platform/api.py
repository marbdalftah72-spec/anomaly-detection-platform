from .detectors import DETECTORS, get_detector, EnsembleDetector
from .multivariate import DiagonalMahalanobis, CorrelationMonitor
from .pipeline import Pipeline
from .reporting import summary_stats
from .scoring import evaluate
from .validation import validate_series
class AnomalyAPI:
    version="1.0.0"
    def health(self): return {"status":"ok","version":self.version,"detectors":self.list_detectors()}
    def list_detectors(self): return sorted(list(DETECTORS)+["ensemble","mahalanobis","seasonal","streaming"])
    def detect(self, values, detector="zscore", threshold=None):
        vals=validate_series(values)
        if detector=="ensemble": anomalies=EnsembleDetector().detect(vals); scores=[]
        else:
            det=get_detector(detector,threshold); anomalies=det.detect(vals); scores=det.scores(vals)
        return {"detector":detector,"anomalies":[a.to_dict() for a in anomalies],
                "scores":scores,"summary":summary_stats(vals,anomalies)}
    def detect_ensemble(self, values, min_votes=2):
        vals=validate_series(values); anomalies=EnsembleDetector(min_votes=min_votes).detect(vals)
        return {"detector":"ensemble","anomalies":[a.to_dict() for a in anomalies],"summary":summary_stats(vals,anomalies)}
    def detect_multivariate(self, rows, threshold=3.0):
        det=DiagonalMahalanobis(threshold); anomalies=det.detect(rows)
        return {"anomalies":[a.to_dict() for a in anomalies],"scores":det.scores(rows),
                "correlations":CorrelationMonitor().pairs(rows)}
    def evaluate(self, values, true_indices, detector="mad", threshold=None):
        result=self.detect(values,detector,threshold)
        return evaluate([a["index"] for a in result["anomalies"]], true_indices)
    def run_pipeline(self, values, detector="zscore", threshold=None, name="series"):
        return Pipeline(detector,threshold).run(values,name)
