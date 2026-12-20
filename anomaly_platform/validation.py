from .utils import is_finite_number
def validate_series(values, min_len=3):
    if values is None: raise ValueError("values required")
    vals=list(values)
    if len(vals)<min_len: raise ValueError(f"need at least {min_len} values")
    for i,x in enumerate(vals):
        if not is_finite_number(x): raise ValueError(f"value at {i} not a finite number: {x!r}")
    return [float(x) for x in vals]
def validate_threshold(t):
    if not is_finite_number(t) or t<=0: raise ValueError("threshold must be positive")
    return float(t)
def validate_window(w, n=None):
    if not isinstance(w,int) or w<2: raise ValueError("window must be int >= 2")
    if n is not None and w>n: raise ValueError("window larger than series")
    return w
def validate_rows(rows):
    if not rows: raise ValueError("rows required")
    width=len(rows[0])
    if width==0: raise ValueError("rows must have features")
    out=[]
    for r in rows:
        if len(r)!=width: raise ValueError("ragged rows")
        out.append(validate_series(r, min_len=1))
    if len(out)<3: raise ValueError("need at least 3 rows")
    return out
def parse_values(text):
    if not text or not str(text).strip(): raise ValueError("empty values")
    try: return validate_series([float(p) for p in str(text).replace(';',',').split(',') if p.strip()!=''])
    except ValueError as e: raise ValueError(f"invalid values: {e}") from e
