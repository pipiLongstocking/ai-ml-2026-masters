# Shared data for M20. Everything the companion, figures, lab and page quote
# comes from here. The table is the deck's (CS11 slides 25-33).
from fractions import Fraction as F
import math
import numpy as np

ATTR = ["Sky", "AirTemp", "Humidity", "Wind", "Forecast"]
ROWS = [("Sunny", "Warm", "Normal", "Strong", "Same",   "Yes"),
        ("Sunny", "Warm", "High",   "Strong", "Same",   "No"),
        ("Rainy", "Cold", "High",   "Strong", "Change", "No"),
        ("Sunny", "Warm", "Normal", "Breeze", "Same",   "Yes"),
        ("Sunny", "Hot",  "Normal", "Breeze", "Same",   "No"),
        ("Rainy", "Cold", "High",   "Strong", "Change", "No"),
        ("Sunny", "Warm", "High",   "Strong", "Change", "Yes")]
QUERY = ("Rainy", "Warm", "Normal", "Breeze", "Same")

DVALS = {a: sorted({r[i] for r in ROWS}) for i, a in enumerate(ATTR)}
YES = [r for r in ROWS if r[5] == "Yes"]
NO  = [r for r in ROWS if r[5] == "No"]

def count(cls, i, v):
    rows = YES if cls == "Yes" else NO
    return sum(1 for r in rows if r[i] == v)

def term(cls, i, alpha):
    """P(Xi = query_i | cls), with Laplace/add-alpha smoothing."""
    rows = YES if cls == "Yes" else NO
    Nc, d = len(rows), len(DVALS[ATTR[i]])
    Nic = count(cls, i, QUERY[i])
    if alpha == 0:
        return F(Nic, Nc)
    return (F(Nic) + F(alpha)) / (F(Nc) + F(alpha) * d)

def score(cls, alpha=0):
    """The unnormalised naive-Bayes score P(X|cls)P(cls)."""
    rows = YES if cls == "Yes" else NO
    p = F(len(rows), len(ROWS))
    for i in range(len(ATTR)):
        p *= term(cls, i, alpha)
    return p

def predict(alpha=0):
    return "Yes" if score("Yes", alpha) > score("No", alpha) else "No"

def alpha_curve(lo=0.0, hi=12.0, n=600):
    xs = np.linspace(lo, hi, n)
    ys = np.array([float(score("Yes", x)) for x in xs])
    ns = np.array([float(score("No",  x)) for x in xs])
    return xs, ys, ns

def crossings():
    """The two alpha values where the prediction flips."""
    def bisect(lo, hi):
        p0 = predict(lo)
        for _ in range(200):
            m = (lo + hi) / 2
            if predict(m) == p0: lo = m
            else: hi = m
        return (lo + hi) / 2
    return bisect(0.0, 1.0), bisect(5.0, 20.0)

def n_params():
    """Free parameters per class: full joint vs naive Bayes."""
    ds = [len(DVALS[a]) for a in ATTR]
    full = 1
    for d in ds: full *= d
    return full - 1, sum(d - 1 for d in ds)

def independence_gaps():
    """How badly P(a,b|C) = P(a|C)P(b|C) fails on this table."""
    import itertools
    out = []
    for cls, rows in (("Yes", YES), ("No", NO)):
        Nc = len(rows)
        for (i, a), (j, b) in itertools.combinations(list(enumerate(ATTR)), 2):
            for va in DVALS[a]:
                for vb in DVALS[b]:
                    joint = sum(1 for r in rows if r[i] == va and r[j] == vb) / Nc
                    marg = (sum(1 for r in rows if r[i] == va) / Nc) * \
                           (sum(1 for r in rows if r[j] == vb) / Nc)
                    out.append((abs(joint - marg), cls, a, va, b, vb, joint, marg))
    out.sort(reverse=True)
    return out

def _rng(seed):
    """xorshift32 -- the SAME generator the lecture page uses, so the figure,
    the lab and the in-page demo agree to the last digit."""
    a = seed & 0xFFFFFFFF
    def nxt():
        nonlocal a
        a ^= (a << 13) & 0xFFFFFFFF
        a ^= a >> 17
        a ^= (a << 5) & 0xFFFFFFFF
        a &= 0xFFFFFFFF
        return a / 4294967296.0
    return nxt

def dup_data(n, p_dup, p_riv, seed):
    """One feature to be duplicated (reliability p_dup) and one rival
    (reliability p_riv). The data is built ONCE and held fixed, so varying k
    isolates the effect of duplication alone."""
    rng = _rng(seed)
    y, a, b = [], [], []
    for _ in range(n):
        yi = 0 if rng() < 0.5 else 1
        y.append(yi)
        a.append(yi if rng() < p_dup else 1 - yi)
        b.append(yi if rng() < p_riv else 1 - yi)
    return y, a, b

def _bnb_fit(X, y, alpha=1.0):
    nf = len(X[0]); cnt = [[0] * nf, [0] * nf]; N = [0, 0]
    for xi, yi in zip(X, y):
        N[yi] += 1
        for j in range(nf): cnt[yi][j] += xi[j]
    th = [[(cnt[c][j] + alpha) / (N[c] + 2 * alpha) for j in range(nf)]
          for c in (0, 1)]
    return th, [N[0] / len(X), N[1] / len(X)], nf

def _bnb_proba(m, x):
    th, prior, nf = m
    lg = []
    for c in (0, 1):
        s = math.log(prior[c])
        for j in range(nf):
            s += math.log(th[c][j]) if x[j] else math.log(1 - th[c][j])
        lg.append(s)
    mx = max(lg)
    e = [math.exp(v - mx) for v in lg]
    t = e[0] + e[1]
    return [e[0] / t, e[1] / t]

def dup_experiment(ks=(1, 2, 4, 10, 30), n=6000, p_dup=0.75, p_riv=0.60,
                   seed=7):
    """k identical copies of one feature against a single rival.
    Returns (k, accuracy, mean confidence, Brier) per k, on FIXED data."""
    y, a, b = dup_data(n, p_dup, p_riv, seed)
    h = n // 2
    out = []
    for k in ks:
        X = [[a[i]] * k + [b[i]] for i in range(n)]
        m = _bnb_fit(X[:h], y[:h])
        ok = cf = br = 0.0
        for i in range(h, n):
            p = _bnb_proba(m, X[i])
            pred = 1 if p[1] > p[0] else 0
            ok += (pred == y[i]); cf += max(p); br += (p[1] - y[i]) ** 2
        out.append((k, ok / (n - h), cf / (n - h), br / (n - h)))
    return out

def _selfcheck():
    print("P(Yes)=%s  P(No)=%s" % (F(len(YES), len(ROWS)), F(len(NO), len(ROWS))))
    print("unsmoothed : Yes %s (%.8f)   No %s (%.8f)  -> %s"
          % (score("Yes"), float(score("Yes")), score("No"), float(score("No")),
             predict()))
    print("laplace a=1: Yes %s (%.8f)   No %s (%.8f)  -> %s"
          % (score("Yes", 1), float(score("Yes", 1)), score("No", 1),
             float(score("No", 1)), predict(1)))
    lo, hi = crossings()
    print("crossings  : %.6f and %.6f" % (lo, hi))
    print("params/class: full joint %d, naive Bayes %d" % n_params())
    print("worst independence gap:", independence_gaps()[0][:6])

if "PALETTE" not in dir():
    _selfcheck()
