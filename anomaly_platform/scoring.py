from .stats import minmax_normalize
from .utils import safe_div
def severity_from_score(score, threshold=3.0):
    r=safe_div(score,threshold,0)
    if r>=3: return "critical"
    if r>=2: return "high"
    if r>=1: return "medium"
    return "low"
def normalize_scores(scores): return minmax_normalize(list(scores))
def evaluate(predicted_indices, true_indices):
    p=set(predicted_indices); t=set(true_indices); tp=len(p&t)
    precision=safe_div(tp,len(p),1.0 if not t else 0.0)
    recall=safe_div(tp,len(t),1.0)
    f1=safe_div(2*precision*recall,precision+recall,0.0)
    return {"tp":tp,"fp":len(p-t),"fn":len(t-p),"precision":precision,"recall":recall,"f1":f1}
def rank_anomalies(anomalies): return sorted(anomalies, key=lambda a:-a.score)
