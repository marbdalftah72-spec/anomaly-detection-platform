import math
from .models import Anomaly
from .stats import mean, stdev, median, mad, quantile, ewma_series
from .validation import validate_series, validate_threshold, validate_window
from .scoring import severity_from_score
class BaseDetector:
    name="base"; threshold=3.0
    def scores(self, values): raise NotImplementedError
    def detect(self, values):
        vals=validate_series(values); sc=self.scores(vals)
        return [Anomaly(i,vals[i],sc[i],self.name,severity_from_score(sc[i],self.threshold))
                for i in range(len(vals)) if sc[i]>self.threshold]
class ZScoreDetector(BaseDetector):
    name="zscore"
    def __init__(self,threshold=3.0): self.threshold=validate_threshold(threshold)
    def scores(self,values):
        vals=validate_series(values); m=mean(vals); s=stdev(vals)
        return [0.0]*len(vals) if s==0 else [abs(x-m)/s for x in vals]
class MADDetector(BaseDetector):
    name="mad"
    def __init__(self,threshold=3.5): self.threshold=validate_threshold(threshold)
    def scores(self,values):
        vals=validate_series(values); med=median(vals); d=mad(vals)
        if d==0: return [0.0 if x==med else float('inf') if False else 10.0 for x in vals]
        return [abs(0.6745*(x-med)/d) for x in vals]
class IQRDetector(BaseDetector):
    name="iqr"
    def __init__(self,k=1.5):
        self.k=validate_threshold(k); self.threshold=0.0+1e-9
    def scores(self,values):
        vals=validate_series(values); q1,q3=quantile(vals,.25),quantile(vals,.75); spread=q3-q1
        lo,hi=q1-self.k*spread,q3+self.k*spread
        if spread==0: return [0.0 if lo<=x<=hi else 1.0 for x in vals]
        return [max(lo-x,x-hi,0.0)/spread for x in vals]
    def detect(self,values):
        vals=validate_series(values); sc=self.scores(vals)
        return [Anomaly(i,vals[i],sc[i],self.name,severity_from_score(sc[i]+1,1)) for i in range(len(vals)) if sc[i]>0]
class EWMADetector(BaseDetector):
    name="ewma"
    def __init__(self,threshold=3.0,alpha=0.3):
        self.threshold=validate_threshold(threshold)
        if not 0<alpha<=1: raise ValueError("alpha in (0,1]")
        self.alpha=alpha
    def scores(self,values):
        vals=validate_series(values); ew=ewma_series(vals,self.alpha)
        resid=[vals[i]-(ew[i-1] if i else vals[0]) for i in range(len(vals))]
        s=stdev(resid)
        return [0.0]*len(vals) if s==0 else [abs(r)/s for r in resid]
class RollingZScoreDetector(BaseDetector):
    name="rolling"
    def __init__(self,threshold=3.0,window=10):
        self.threshold=validate_threshold(threshold); self.window=validate_window(window)
    def scores(self,values):
        vals=validate_series(values); out=[]
        for i,x in enumerate(vals):
            hist=vals[max(0,i-self.window):i]
            if len(hist)<3: out.append(0.0); continue
            s=stdev(hist); out.append(0.0 if s==0 else abs(x-mean(hist))/s)
        return out
DETECTORS={"zscore":ZScoreDetector,"mad":MADDetector,"iqr":IQRDetector,"ewma":EWMADetector,"rolling":RollingZScoreDetector}
def get_detector(name, threshold=None, **kw):
    if name not in DETECTORS: raise ValueError(f"unknown detector {name!r}; choose {sorted(DETECTORS)}")
    cls=DETECTORS[name]
    if name=="iqr": return cls(k=threshold) if threshold else cls()
    return cls(threshold=threshold,**kw) if threshold else cls(**kw)
class EnsembleDetector:
    name="ensemble"
    def __init__(self, detectors=None, min_votes=2):
        self.detectors=detectors or [ZScoreDetector(2.5),MADDetector(3.5),IQRDetector()]
        if min_votes<1 or min_votes>len(self.detectors): raise ValueError("min_votes out of range")
        self.min_votes=min_votes
    def detect(self,values):
        vals=validate_series(values); votes={}
        for d in self.detectors:
            for a in d.detect(vals):
                v=votes.setdefault(a.index,{"count":0,"score":0.0,"names":[]})
                v["count"]+=1; v["score"]=max(v["score"],a.score); v["names"].append(d.name)
        return [Anomaly(i,vals[i],v["score"],"ensemble:"+",".join(v["names"]),
                        severity_from_score(v["count"],self.min_votes))
                for i,v in sorted(votes.items()) if v["count"]>=self.min_votes]
