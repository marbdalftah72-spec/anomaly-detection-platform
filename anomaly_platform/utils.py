import math
def clamp(x, lo, hi): return max(lo, min(hi, x))
def chunk(seq, size):
    if size <= 0: raise ValueError("size must be positive")
    return [list(seq[i:i+size]) for i in range(0, len(seq), size)]
def is_finite_number(x): return isinstance(x,(int,float)) and not isinstance(x,bool) and math.isfinite(x)
def safe_div(a,b,default=0.0): return a/b if b else default
def format_float(x, digits=4): return f"{x:.{digits}f}"
