import random, math
def generate_series(n=100, seed=42, anomaly_count=5, base=10.0, noise=1.0, magnitude=12.0):
    if n<10: raise ValueError("n >= 10")
    rng=random.Random(seed)
    values=[base+math.sin(i/8)*1.5+rng.gauss(0,noise) for i in range(n)]
    idx=sorted(rng.sample(range(n), min(anomaly_count,n)))
    for i in idx: values[i]+=magnitude if rng.random()>0.3 else -magnitude
    return values, idx
def generate_multivariate(n=60, seed=7, anomaly_count=4):
    rng=random.Random(seed); rows=[]
    for i in range(n):
        x=rng.gauss(0,1); rows.append([x, 2*x+rng.gauss(0,0.5), rng.gauss(5,1)])
    idx=sorted(rng.sample(range(n), anomaly_count))
    for i in idx: rows[i]=[v+10 for v in rows[i]]
    return rows, idx
