import math
from .utils import safe_div
def mean(v):
    if not v: raise ValueError("mean of empty")
    return sum(v)/len(v)
def variance(v, sample=False):
    if not v: raise ValueError("variance of empty")
    m=mean(v); d=sum((x-m)**2 for x in v)
    return d/(len(v)-1) if sample and len(v)>1 else d/len(v)
def stdev(v, sample=False): return math.sqrt(variance(v,sample))
def median(v):
    if not v: raise ValueError("median of empty")
    s=sorted(v); n=len(s)
    return s[n//2] if n%2 else (s[n//2-1]+s[n//2])/2
def quantile(v,q):
    if not v: raise ValueError("quantile of empty")
    if not 0<=q<=1: raise ValueError("q in [0,1]")
    s=sorted(v); pos=q*(len(s)-1); lo=int(math.floor(pos)); hi=int(math.ceil(pos))
    return s[lo] if lo==hi else s[lo]+(s[hi]-s[lo])*(pos-lo)
def mad(v):
    m=median(v); return median([abs(x-m) for x in v])
def iqr(v): return quantile(v,0.75)-quantile(v,0.25)
def ewma_series(v, alpha=0.3):
    if not 0<alpha<=1: raise ValueError("alpha in (0,1]")
    out=[]; cur=None
    for x in v:
        cur=x if cur is None else alpha*x+(1-alpha)*cur
        out.append(cur)
    return out
def rolling_mean(v, window):
    if window<=0: raise ValueError("window positive")
    return [mean(v[max(0,i-window+1):i+1]) for i in range(len(v))]
def correlation(a,b):
    if len(a)!=len(b) or not a: raise ValueError("equal non-empty series")
    ma,mb=mean(a),mean(b)
    num=sum((x-ma)*(y-mb) for x,y in zip(a,b))
    den=math.sqrt(sum((x-ma)**2 for x in a)*sum((y-mb)**2 for y in b))
    return safe_div(num,den,0.0)
def minmax_normalize(v):
    if not v: return []
    lo,hi=min(v),max(v)
    return [0.0]*len(v) if hi==lo else [(x-lo)/(hi-lo) for x in v]
