from .detectors import get_detector, EnsembleDetector
from .alerts import AlertManager
from .reporting import summary_stats, markdown_report
from .validation import validate_series
class Pipeline:
    def __init__(self, detector="zscore", threshold=None, cooldown=0):
        self.detector_name=detector; self.threshold=threshold; self.cooldown=cooldown
    def run(self, values, name="series"):
        vals=validate_series(values)
        det=EnsembleDetector() if self.detector_name=="ensemble" else get_detector(self.detector_name,self.threshold)
        anomalies=det.detect(vals)
        alerts=AlertManager(cooldown=self.cooldown).process(anomalies)
        return {"name":name,"detector":self.detector_name,"values":vals,
                "anomalies":[a.to_dict() for a in anomalies],
                "alerts":[a.to_dict() for a in alerts],
                "summary":summary_stats(vals,anomalies),
                "report_markdown":markdown_report(vals,anomalies,f"Anomalies: {name}")}
