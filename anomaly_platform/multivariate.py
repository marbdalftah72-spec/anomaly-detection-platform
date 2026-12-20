import math
from .models import Anomaly
from .stats import mean, stdev, correlation
from .validation import validate_rows
from .scoring import severity_from_score
class DiagonalMahalanobis:
    name="mahalanobis"
    def __init__(self,threshold=3.0): self.threshold=threshold
    def scores(self,rows):
        data=validate_rows(rows); cols=list(zip(*data))
        mus=[mean(list(c)) for c in cols]; sds=[stdev(list(c)) or 1.0 for c in cols]
        return [math.sqrt(sum(((x-mus[j])/sds[j])**2 for j,x in enumerate(r))) for r in data]
    def detect(self,rows):
        data=validate_rows(rows); sc=self.scores(data)
        return [Anomaly(i,data[i][0],sc[i],self.name,severity_from_score(sc[i],self.threshold))
                for i in range(len(data)) if sc[i]>self.threshold]
class CorrelationMonitor:
    def __init__(self,threshold=0.8): self.threshold=threshold
    def pairs(self,rows):
        data=validate_rows(rows); cols=[list(c) for c in zip(*data)]; out=[]
        for i in range(len(cols)):
            for j in range(i+1,len(cols)):
                c=correlation(cols[i],cols[j])
                out.append({"a":i,"b":j,"correlation":c,"strong":abs(c)>=self.threshold})
        return out
