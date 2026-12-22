"""Shared data for M24: the CS13 gradient-boosting example."""
import math

HEIGHT = [5.4, 5.2, 5.0, 5.6, 6.0, 4.0]
AGE    = [28, 26, 28, 25, 25, 22]
MALE   = [1, 0, 0, 1, 1, 0]
Y      = [88.0, 76.0, 56.0, 73.0, 77.0, 57.0]
N      = len(Y)
LR     = 0.1
F0     = 71.2                      # the deck's rounded constant model
TRUE_MEAN = sum(Y) / N             # 71.16666...

# the deck's tree partition: {row1}, {rows2,3}, {rows4,5}, {row6}
GROUPS = [[0], [1, 2], [3, 4], [5]]
GROUP_NAMES = ["Male, H < 5.5", "Female, H >= 5", "Male, H >= 5.5", "Female, H < 5"]

def deck_tree(res):
    """The deck's fixed four-leaf tree: average the residuals in each group."""
    out = [0.0] * N
    for g in GROUPS:
        m = sum(res[i] for i in g) / len(g)
        for i in g:
            out[i] = m
    return out

def best_tree(res):
    """What a greedy four-leaf regression tree actually fits.
    Exhaustive over all axis-aligned partitions reachable by three splits."""
    feats = [HEIGHT, AGE, MALE]
    def thresholds(f):
        v = sorted(set(f))
        return [(v[i] + v[i+1]) / 2 for i in range(len(v) - 1)]
    def sse(idx, r):
        if not idx:
            return 0.0
        m = sum(r[i] for i in idx) / len(idx)
        return sum((r[i] - m) ** 2 for i in idx)
    def split(idx, r):
        """Best single split of idx; returns (sse, left, right) or None."""
        best = None
        for fi, f in enumerate(feats):
            for t in thresholds(f):
                L = [i for i in idx if f[i] < t]
                R = [i for i in idx if f[i] >= t]
                if not L or not R:
                    continue
                s = sse(L, r) + sse(R, r)
                if best is None or s < best[0]:
                    best = (s, L, R)
        return best
    # grow greedily to four leaves, splitting whichever leaf gains most
    leaves = [list(range(N))]
    for _ in range(3):
        gains = []
        for li, leaf in enumerate(leaves):
            sp = split(leaf, res)
            if sp is None:
                continue
            gains.append((sse(leaf, res) - sp[0], li, sp))
        if not gains:
            break
        gains.sort(key=lambda g: -g[0])
        _, li, (s, L, R) = gains[0]
        leaves = leaves[:li] + [L, R] + leaves[li+1:]
    out = [0.0] * N
    for leaf in leaves:
        m = sum(res[i] for i in leaf) / len(leaf)
        for i in leaf:
            out[i] = m
    return out

def run(tree_fn, rounds, lr=LR, f0=F0, round_to=None):
    """Return the list of (F, residuals, h) after each round."""
    F = [f0] * N
    hist = []
    for _ in range(rounds):
        r = [Y[i] - F[i] for i in range(N)]
        if round_to is not None:
            r = [round(v, round_to) for v in r]
        h = tree_fn(r)
        F = [F[i] + lr * h[i] for i in range(N)]
        if round_to is not None:
            F = [round(v, round_to) for v in F]
        hist.append({"F": list(F), "resid": list(r), "h": list(h)})
    return hist

def rmse(F):
    return math.sqrt(sum((Y[i] - F[i]) ** 2 for i in range(N)) / N)

# what the slides print, reproduced with the deck's own rounding
DECK = run(deck_tree, 2, round_to=1)
RESID1 = DECK[0]["resid"]            # 16.8 4.8 -15.2 1.8 5.8 -14.2
H1     = DECK[0]["h"]                # 16.8 -5.2 -5.2 3.8 3.8 -14.2
F1     = DECK[0]["F"]                # 72.9 70.7 70.7 71.6 71.6 69.8
RESID2 = DECK[1]["resid"]            # 15.1 5.3 -14.7 1.4 5.4 -12.8
H2     = DECK[1]["h"]                # 15.1 -4.7 -4.7 3.4 3.4 -12.8

def sse_of(res, groups):
    t = 0.0
    for g in groups:
        m = sum(res[i] for i in g) / len(g)
        t += sum((res[i] - m) ** 2 for i in g)
    return t

def _selfcheck():
    assert [round(v, 1) for v in RESID1] == [16.8, 4.8, -15.2, 1.8, 5.8, -14.2]
    assert [round(H1[i], 1) for i in (0, 1, 3, 5)] == [16.8, -5.2, 3.8, -14.2]
    assert [round(v, 1) for v in F1] == [72.9, 70.7, 70.7, 71.6, 71.6, 69.8]
    assert [round(v, 1) for v in RESID2] == [15.1, 5.3, -14.7, 1.4, 5.4, -12.8]
    assert [round(H2[i], 1) for i in (0, 1, 3, 5)] == [15.1, -4.7, 3.4, -12.8]
    assert abs(TRUE_MEAN - 71.16666666) < 1e-6
    # the deck's tree is far from the fitted one
    b = best_tree(RESID1)
    assert sse_of(RESID1, GROUPS) > 200 and sum((RESID1[i]-b[i])**2 for i in range(N)) < 10
    # residuals against the rounded F0 do not sum to zero
    assert abs(sum(RESID1)) > 0.1
    print("M24 _d.py self-check: OK")

if "PALETTE" not in dir():
    _selfcheck()
