from .stats import mean, rolling_mean
from .validation import validate_series, validate_window
from .detectors import MADDetector
def seasonal_indices(values, period):
    vals=validate_series(values); validate_window(period)
    if len(vals)<period*2: raise ValueError("need at least 2 periods")
    overall=mean(vals); out=[]
    for p in range(period):
        out.append(mean(vals[p::period])-overall)
    adj=mean(out); return [x-adj for x in out]
def decompose(values, period):
    vals=validate_series(values); trend=rolling_mean(vals,period); seas=seasonal_indices(vals,period)
    seasonal=[seas[i%period] for i in range(len(vals))]
    residual=[vals[i]-trend[i]-seasonal[i] for i in range(len(vals))]
    return {"trend":trend,"seasonal":seasonal,"residual":residual}
def seasonal_residual_detect(values, period, threshold=3.5):
    parts=decompose(values,period)
    det=MADDetector(threshold)
    # pad residuals check: detect on residuals, map value back to original
    vals=validate_series(values)
    return [type(a)(a.index, vals[a.index], a.score, "seasonal", a.severity) for a in det.detect(parts["residual"])]
def trend_slope(values):
    vals=validate_series(values); n=len(vals); mx=(n-1)/2; my=mean(vals)
    den=sum((i-mx)**2 for i in range(n))
    return sum((i-mx)*(vals[i]-my) for i in range(n))/den if den else 0.0
