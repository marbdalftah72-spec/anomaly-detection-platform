from .models import Alert
class AlertManager:
    def __init__(self, cooldown=5, min_severity="medium"):
        self.cooldown=cooldown; self.min_severity=min_severity; self._last=-10**9; self.alerts=[]
        self._rank={"low":0,"medium":1,"high":2,"critical":3}
    def process(self, anomalies):
        out=[]
        for a in sorted(anomalies,key=lambda x:x.index):
            if self._rank.get(a.severity,0)<self._rank[self.min_severity]: continue
            if a.index-self._last<=self.cooldown and a.severity!="critical": continue
            alert=Alert(a.index,a.severity,f"anomaly at {a.index}: value={a.value} score={a.score:.2f} via {a.detector}",a.score)
            out.append(alert); self.alerts.append(alert); self._last=a.index
        return out
    def summary(self):
        counts={}
        for a in self.alerts: counts[a.severity]=counts.get(a.severity,0)+1
        return {"total":len(self.alerts),"by_severity":counts}
