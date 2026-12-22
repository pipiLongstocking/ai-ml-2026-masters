# Shared data for M12.  Imported by every figure via the _d.py exec header.
import math

# --- the deck's Problem Type 1 (slide 28): 8 labelled points, query at (1,1)
P1 = [("X1",(-1,1),0), ("X2",(0,1),1), ("X3",(0,2),0), ("X4",(1,-1),0),
      ("X5",(1,0),1),  ("X6",(1,2),1), ("X7",(2,2),0), ("X8",(2,3),1)]
QP = (1.0, 1.0)

def ranked(q=QP):
    """The 8 points sorted by distance from q, as (name, point, label, d)."""
    out = [(n, p, c, math.dist(p, q)) for n, p, c in P1]
    return sorted(out, key=lambda t: (t[3], t[0]))

def vote(k, q=QP):
    """(positives, negatives, verdict, boundary distance) for k-NN at q."""
    nb = ranked(q)[:k]
    pos = sum(1 for _, _, c, _ in nb if c == 1)
    return pos, k - pos, (1 if pos > k - pos else 0), nb[-1][3]

# --- the deck's Problem Type 2 (slides 29-32): mixed-type weighted kNN
#     income, profession, region, locality rank 0..3, class
CUST = {"C0": (60000, "Doctor",   "Hindi",    0, "L1"),
        "C1": (70000, "Doctor",   "Bengali",  0, "L2"),
        "C2": (60000, "Carpenter","Hindi",    2, "L2"),
        "C3": (80000, "Doctor",   "Bhojpuri", 3, "L2"),
        "C5": (80000, "DataSci",  "Hindi",    1, "L1")}
QC = (50000, "DataSci", "Hindi", 1)

def nz(v):            # the deck's min-max, over [50000, 80000]
    return (v - 50000) / 30000.0

def cdist(k):
    """The deck's own scheme: Euclidean over the two numerics, averaged over
    the two categoricals, then ADDED.  Returns (numeric, categorical, total)."""
    inc, prof, reg, loc, _ = CUST[k]
    num = math.hypot(nz(inc) - nz(QC[0]), loc/3.0 - QC[3]/3.0)
    cat = ((prof != QC[1]) + (reg != QC[2])) / 2.0
    return num, cat, num + cat

def gower(k):
    """Proper Gower on the same row, for comparison: sum of per-attribute
    distances divided by the number of attributes."""
    inc, prof, reg, loc, _ = CUST[k]
    return (abs(nz(inc) - nz(QC[0])) + abs(loc/3.0 - QC[3]/3.0)
            + (prof != QC[1]) + (reg != QC[2])) / 4.0

# --- the deck's kNN-regression table (slide 40), reused here for regression
HOUSE = [(2104, 460), (1416, 232), (1534, 315), (1852, 178)]
