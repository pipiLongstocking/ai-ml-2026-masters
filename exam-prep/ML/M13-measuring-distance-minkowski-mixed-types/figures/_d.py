# Shared data for M13.
import math, random

# --- the deck's Minkowski example (slide 16)
MP = {"x1": (1, 2), "x2": (3, 5), "x3": (2, 0), "x4": (4, 5)}
L1 = lambda a, b: sum(abs(p - q) for p, q in zip(a, b))
L2 = lambda a, b: math.sqrt(sum((p - q) ** 2 for p, q in zip(a, b)))
LI = lambda a, b: max(abs(p - q) for p, q in zip(a, b))
def LH(a, b, h):
    if h == float("inf"): return LI(a, b)
    return sum(abs(p - q) ** h for p, q in zip(a, b)) ** (1.0 / h)

# --- the deck's binary example (slide 13).  Y and P are 1, N is 0.
#     Gender is symmetric; the other six are asymmetric.
REC = {"Jack": ("M", "Y", "N", "P", "N", "N", "N"),
       "Mary": ("F", "Y", "N", "P", "N", "P", "N"),
       "Jim":  ("M", "Y", "P", "N", "N", "N", "N")}
BCOLS = ["Gender", "Fever", "Cough", "Test-1", "Test-2", "Test-3", "Test-4"]
bit = lambda v: 1 if v in ("Y", "P") else 0

def contingency(a, c, cols=range(1, 7)):
    """q = both 1, r = a only, s = c only, t = both 0."""
    q = r = s = t = 0
    for i in cols:
        x, y = bit(REC[a][i]), bit(REC[c][i])
        if x and y: q += 1
        elif x: r += 1
        elif y: s += 1
        else: t += 1
    return q, r, s, t

def dasym(a, c):
    q, r, s, t = contingency(a, c)
    return (r + s) / (q + r + s)

def dsym(a, c):
    q, r, s, t = contingency(a, c)
    return (r + s) / (q + r + s + t)

def jaccard(a, c):
    q, r, s, t = contingency(a, c)
    return q / (q + r + s)

# --- the deck's Gower example (slides 20-21)
PPL = {"Ram":    (70000, "Doctor",    "Bengali",  1),
       "Balram": (50000, "DataSci",   "Hindi",    2),
       "Bharat": (60000, "Carpenter", "Hindi",    3),
       "Kishan": (80000, "Doctor",    "Bhojpuri", 4)}
nzi = lambda v: (v - 50000) / 30000.0

def gpair(a, b):
    """Returns the four per-attribute distances, their sum, and Gower."""
    A, B = PPL[a], PPL[b]
    parts = [abs(nzi(A[0]) - nzi(B[0])),
             1.0 if A[1] != B[1] else 0.0,
             1.0 if A[2] != B[2] else 0.0,
             abs(A[3] - B[3]) / 3.0]
    return parts, sum(parts), sum(parts) / 4.0

# --- the scale example (built for this unit; the deck asserts but never shows it)
SCALE = {"A": (52000, 26), "B": (54000, 58), "C": (71000, 27)}
SQ = (55000, 28)

def zparams():
    vals = list(SCALE.values()) + [SQ]
    mu = [sum(v[i] for v in vals) / len(vals) for i in (0, 1)]
    sd = [math.sqrt(sum((v[i] - mu[i]) ** 2 for v in vals) / len(vals))
          for i in (0, 1)]
    return mu, sd

def zs(v):
    mu, sd = zparams()
    return ((v[0] - mu[0]) / sd[0], (v[1] - mu[1]) / sd[1])
