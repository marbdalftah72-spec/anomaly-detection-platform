from collections import deque
from .models import Anomaly
from .stats import mean, stdev
from .scoring import severity_from_score
from .utils import is_finite_number
class StreamingDetector:
    def __init__(self, window=50, threshold=3.0, min_samples=5):
        if window<5: raise ValueError("window >= 5")
        self.window=window; self.threshold=threshold; self.min_samples=min_samples
        self.buffer=deque(maxlen=window); self.count=0; self.anomalies=[]
    def update(self, value):
        if not is_finite_number(value): raise ValueError("finite value required")
        idx=self.count; self.count+=1; result=None
        if len(self.buffer)>=self.min_samples:
            hist=list(self.buffer); s=stdev(hist)
            score=0.0 if s==0 else abs(value-mean(hist))/s
            if score>self.threshold:
                result=Anomaly(idx,float(value),score,"streaming",severity_from_score(score,self.threshold))
                self.anomalies.append(result)
        self.buffer.append(float(value)); return result
    def update_many(self, values): return [a for a in (self.update(v) for v in values) if a]
    def reset(self): self.buffer.clear(); self.count=0; self.anomalies=[]
    def state(self): return {"count":self.count,"buffered":len(self.buffer),"anomalies":len(self.anomalies)}
