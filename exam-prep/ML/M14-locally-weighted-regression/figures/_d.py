# Shared data for M14 -- the deck's Problem Type 3 (slides 40-42).
import math

DATA = [(10,5),(5,5),(2,2),(3,3),(5,5),(15,5),(30,9),(20,8),
        (6,9),(2,3),(10,9),(13,8)]
XQ = 7
W0, W1 = 3.5, 0.8
ALPHA = 0.2
B = 1.0

def K(d):
    """Gaussian kernel, K(d) = exp(-d^2 / 2b^2), with b = 1."""
    return math.exp(-(d * d) / (2 * B * B))

def table(w0=W0, w1=W1, xq=XQ):
    """One row per training example: x, y, d, K, y-hat, residual."""
    out = []
    for x, y in DATA:
        d = abs(x - xq)
        out.append(dict(x=x, y=y, d=d, k=K(d), yh=w0 + w1 * x,
                        e=y - (w0 + w1 * x)))
    return out

# The five rows the deck keeps -- those whose K is 0.01 or more.
GREEN = [0, 1, 4, 8, 10]

def step(idx=None, w0=W0, w1=W1, a=ALPHA, xq=XQ):
    """One gradient-descent step, kernel-weighted. idx limits the rows used."""
    t = table(w0, w1, xq)
    rows = t if idx is None else [t[i] for i in idx]
    g1 = sum(r["k"] * r["e"] * r["x"] for r in rows)
    g0 = sum(r["k"] * r["e"] for r in rows)
    return dict(g0=g0, g1=g1, w0=w0 + a * g0, w1=w1 + a * g1,
                pred=(w0 + a * g0) + (w1 + a * g1) * xq)

def knn(k=5, xq=XQ):
    """The k nearest by |x - xq|, ties broken by original order."""
    idx = sorted(range(len(DATA)), key=lambda i: (abs(DATA[i][0] - xq), i))[:k]
    return idx

def answers(xq=XQ):
    """The four defensible answers to the deck's own question."""
    nn = knn(5, xq)
    mean = sum(DATA[i][1] for i in nn) / len(nn)
    wk = (sum(K(abs(DATA[i][0] - xq)) * DATA[i][1] for i in nn)
          / sum(K(abs(DATA[i][0] - xq)) for i in nn))
    return dict(mean=mean, kernel=wk,
                before=W0 + W1 * xq,
                after=step(GREEN)["pred"])
