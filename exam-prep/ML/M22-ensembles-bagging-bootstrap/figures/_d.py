"""Shared data for M22: the CS12 bagging example, verified end to end."""
import math
from math import comb
from collections import Counter

X = [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0]
Y = [1, 1, 1, -1, -1, -1, -1, 1, 1, 1]

# (bootstrap xs, bootstrap ys, split k, left class, right class) -- slides 26-28
ROUNDS = [
 ([0.1,0.2,0.2,0.3,0.4,0.4,0.5,0.6,0.9,0.9],[1,1,1,1,-1,-1,-1,-1,1,1], 0.35, 1,-1),
 ([0.1,0.2,0.3,0.4,0.5,0.5,0.9,1.0,1.0,1.0],[1,1,1,-1,-1,-1,1,1,1,1], 0.70, 1, 1),
 ([0.1,0.2,0.3,0.4,0.4,0.5,0.7,0.7,0.8,0.9],[1,1,1,-1,-1,-1,-1,-1,1,1], 0.35, 1,-1),
 ([0.1,0.1,0.2,0.4,0.4,0.5,0.5,0.7,0.8,0.9],[1,1,1,-1,-1,-1,-1,-1,1,1], 0.30, 1,-1),
 ([0.1,0.1,0.2,0.5,0.6,0.6,0.6,1.0,1.0,1.0],[1,1,1,-1,-1,-1,-1,1,1,1], 0.35, 1,-1),
 ([0.2,0.4,0.5,0.6,0.7,0.7,0.7,0.8,0.9,1.0],[1,-1,-1,-1,-1,-1,-1,1,1,1], 0.75,-1, 1),
 ([0.1,0.4,0.4,0.6,0.7,0.8,0.9,0.9,0.9,1.0],[1,-1,-1,-1,-1,1,1,1,1,1], 0.75,-1, 1),
 ([0.1,0.2,0.5,0.5,0.5,0.7,0.7,0.8,0.9,1.0],[1,1,-1,-1,-1,-1,-1,1,1,1], 0.75,-1, 1),
 ([0.1,0.3,0.4,0.4,0.6,0.7,0.7,0.8,1.0,1.0],[1,1,-1,-1,-1,-1,-1,1,1,1], 0.75,-1, 1),
 ([0.1,0.1,0.1,0.1,0.3,0.3,0.8,0.8,0.9,0.9],[1,1,1,1,1,1,1,1,1,1], 0.05, 1, 1),
]

def entropy(ys):
    n = len(ys)
    if n == 0:
        return 0.0
    h = 0.0
    for v in Counter(ys).values():
        p = v / n
        h -= p * math.log2(p)
    return h

def weighted_entropy(xs, ys, k):
    L = [y for x, y in zip(xs, ys) if x <= k]
    R = [y for x, y in zip(xs, ys) if x > k]
    return (len(L) * entropy(L) + len(R) * entropy(R)) / len(ys)

def candidates(xs):
    u = sorted(set(xs))
    out = [round(u[0] - 0.05, 4)]
    out += [round((a + b) / 2, 4) for a, b in zip(u, u[1:])]
    out.append(round(u[-1] + 0.05, 4))
    return out

def majority(ys, tie=1):
    if not ys:
        return tie
    c = Counter(ys)
    return tie if c[1] == c[-1] else (1 if c[1] > c[-1] else -1)

def stump_row(k, lc, rc, xs=None):
    """What one stump predicts on each point of xs (default: the original data)."""
    return [lc if x <= k else rc for x in (X if xs is None else xs)]

ROWS = [stump_row(k, lc, rc) for _, _, k, lc, rc in ROUNDS]
DEGENERATE = [i for i, r in enumerate(ROWS) if len(set(r)) == 1]

def vote(members=None):
    idx = range(len(ROWS)) if members is None else members
    sums = [sum(ROWS[i][j] for i in idx) for j in range(len(X))]
    pred = [1 if s > 0 else (-1 if s < 0 else 0) for s in sums]
    return sums, pred

def accuracy(pred):
    return sum(1 for p, y in zip(pred, Y) if p == y)

def member_accuracy(i):
    return accuracy(ROWS[i])

def best_single_stump():
    best = (-1, None)
    for k in candidates(X):
        for lc in (1, -1):
            for rc in (1, -1):
                a = accuracy(stump_row(k, lc, rc))
                if a > best[0]:
                    best = (a, (k, lc, rc))
    return best

def ensemble_error(n, e):
    """Error of a majority vote of n INDEPENDENT members each with error e."""
    return sum(comb(n, i) * e ** i * (1 - e) ** (n - i)
               for i in range(n // 2 + 1, n + 1))

def left_out(n):
    """P(a given row misses a bootstrap sample of size n)."""
    return (1 - 1 / n) ** n

SUMS, PRED = vote()
ENS_ACC = accuracy(PRED)
BEST_STUMP = best_single_stump()

def _selfcheck():
    # every stated split must be entropy-optimal, with the stated majorities
    for i, (xs, ys, k, lc, rc) in enumerate(ROUNDS, 1):
        hs = {c: weighted_entropy(xs, ys, c) for c in candidates(xs)}
        hmin = min(hs.values())
        assert abs(weighted_entropy(xs, ys, k) - hmin) < 1e-12, "round %d split not optimal" % i
        L = [y for x, y in zip(xs, ys) if x <= k]
        R = [y for x, y in zip(xs, ys) if x > k]
        assert majority(L) == lc and majority(R) == rc, "round %d labels" % i
    assert SUMS == [2, 2, 2, -6, -6, -6, -6, 2, 2, 2], SUMS
    assert PRED == Y and ENS_ACC == 10
    assert BEST_STUMP[0] == 7
    assert DEGENERATE == [1, 9]
    useful = [i for i in range(10) if i not in DEGENERATE]
    s8, p8 = vote(useful)
    assert s8 == [0, 0, 0, -8, -8, -8, -8, 0, 0, 0], s8
    assert accuracy(p8) == 4 and sum(1 for v in s8 if v == 0) == 6
    accs = sorted(member_accuracy(i) for i in range(10))
    assert accs == [6, 6, 7, 7, 7, 7, 7, 7, 7, 7], accs
    assert abs(ensemble_error(25, 0.35) - 0.06044491) < 1e-7
    assert abs(ensemble_error(25, 0.5) - 0.5) < 1e-12
    assert abs(left_out(10) - 0.348678) < 1e-5
    assert abs(1 / math.e - 0.3678794) < 1e-6
    print("M22 _d.py self-check: OK")

if "PALETTE" not in dir():
    _selfcheck()
