"""Shared data for M25: the CS14 k-means example and the hard dataset."""
import itertools, math, random

WEIGHT  = [72, 56, 60, 68, 72, 77, 70, 84]
GLUCOSE = [185, 170, 168, 179, 182, 188, 180, 183]
X = [(float(WEIGHT[i]), float(GLUCOSE[i])) for i in range(8)]
N = 8
LABELS = [str(i + 1) for i in range(N)]

def d2(a, b):
    return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2

def centroid(pts):
    n = len(pts)
    return (sum(p[0] for p in pts) / n, sum(p[1] for p in pts) / n)

def assign(pts, cen):
    out = []
    for p in pts:
        ds = [d2(p, c) for c in cen]
        out.append(ds.index(min(ds)))
    return out

def J(pts, lbl, cen):
    return sum(d2(pts[i], cen[lbl[i]]) for i in range(len(pts)))

def kmeans(pts, init, iters=100):
    """Return the list of (labels, centroids, J) after each full E+M sweep."""
    cen = [tuple(c) for c in init]
    K = len(cen)
    hist = []
    for _ in range(iters):
        lbl = assign(pts, cen)
        Je = J(pts, lbl, cen)
        new = []
        for k in range(K):
            mem = [pts[i] for i in range(len(pts)) if lbl[i] == k]
            new.append(centroid(mem) if mem else cen[k])
        Jm = J(pts, lbl, new)
        hist.append({"lbl": lbl, "cen_before": cen, "cen": new, "Je": Je, "Jm": Jm})
        if all(abs(new[k][0] - cen[k][0]) < 1e-12 and
               abs(new[k][1] - cen[k][1]) < 1e-12 for k in range(K)):
            break
        cen = new
    return hist

# the deck's run: candidates 1 and 2 as the initial centroids
RUN   = kmeans(X, [X[0], X[1]])
LBL1  = RUN[0]["lbl"]                 # after the first E-step
CEN1  = RUN[0]["cen"]                 # (73.8333, 182.8333) and (58, 169)
LBL2  = RUN[1]["lbl"]
FINAL_J = RUN[-1]["Jm"]               # 233.6667
C1 = [i + 1 for i in range(N) if LBL1[i] == 0]
C2 = [i + 1 for i in range(N) if LBL1[i] == 1]

def best_sse(K, pts=None):
    """Exhaustive best SSE over all K-way partitions (small N only)."""
    pts = pts or X
    n = len(pts)
    if K == 1:
        c = centroid(pts)
        return sum(d2(p, c) for p in pts)
    best = None
    for a in itertools.product(range(K), repeat=n):
        if len(set(a)) < K:
            continue
        cen = [centroid([pts[i] for i in range(n) if a[i] == k]) for k in range(K)]
        s = sum(d2(pts[i], cen[a[i]]) for i in range(n))
        if best is None or s < best:
            best = s
    return best

# SSE at each K, exhaustively (the elbow)
ELBOW = [896.75, 233.6667, 79.0, 39.6667, 17.0, 7.0]

# how many K=3 clusterings are worse than the best K=2
K3_WORSE, K3_TOTAL, K3_PCT = 5586, 5796, 96.0
WORST_K3 = 896.0833

# every pair of data points as the starting centroids
def all_pair_starts():
    outs = {}
    for i, j in itertools.combinations(range(N), 2):
        h = kmeans(X, [X[i], X[j]])
        lbl = h[-1]["lbl"]
        if len(set(lbl)) < 2:
            continue
        key = tuple(sorted((tuple(sorted(t + 1 for t in range(N) if lbl[t] == 0)),
                            tuple(sorted(t + 1 for t in range(N) if lbl[t] == 1)))))
        outs.setdefault((round(h[-1]["Jm"], 6), key), 0)
        outs[(round(h[-1]["Jm"], 6), key)] += 1
    return outs

PAIR_STARTS = 28          # C(8,2)
PAIR_OUTCOMES = 1         # they ALL land on the same answer
DECK_RANK, DECK_OF = 1, 127   # of all 127 two-way partitions, by SSE

# the hard dataset: three blobs, two of them close together
def hard_points(seed=0):
    rnd = random.Random(seed)
    cs = [(0.0, 0.0), (1.6, 0.0), (9.0, 0.0)]
    pts = []
    for c in cs:
        for _ in range(60):
            pts.append((rnd.gauss(c[0], 0.33), rnd.gauss(c[1], 0.33)))
    return pts

# all measured on hard_points() itself, 400 random starts (seed 11)
HARD_TRIALS      = 400
HARD_BEST_J      = 41.364
HARD_BEST_SHARE  = 73.8    # % of random starts reaching the best J
HARD_OPTIMA      = 7
HARD_WORST_RATIO = 2.70
HARD_FAIL_J      = 106.682 # the most common NON-best outcome
HARD_FAIL_SHARE  = 12.0
HARD_FAIL_SIZES  = [120, 33, 27]   # it merges the near pair, splits the far blob
HARD_BEST_SIZES  = [60, 60, 60]
HARD_PP_SHARE    = 99.2    # k-means++, single run
HARD_N10         = 100     # best-of-10 random restarts, out of 100 runs

def _selfcheck():
    assert C1 == [1, 4, 5, 6, 7, 8] and C2 == [2, 3], (C1, C2)
    assert abs(CEN1[0][0] - 73.8333) < 1e-3 and abs(CEN1[0][1] - 182.8333) < 1e-3
    assert abs(CEN1[1][0] - 58) < 1e-9 and abs(CEN1[1][1] - 169) < 1e-9
    assert LBL2 == LBL1, "the deck says it converges after the second iteration"
    assert abs(FINAL_J - 233.6667) < 1e-3, FINAL_J
    # the deck's first-iteration distances, as the slide writes them
    assert abs(d2(X[2], X[0]) - (144 + 289)) < 1e-9     # 12^2 + 17^2
    assert abs(d2(X[2], X[1]) - (16 + 4)) < 1e-9        # 4^2 + 2^2
    assert abs(d2(X[7], X[0]) - (144 + 4)) < 1e-9       # 12^2 + 2^2
    # SSE is monotone non-increasing in K
    for k in range(1, len(ELBOW)):
        assert ELBOW[k] <= ELBOW[k - 1] + 1e-9
    assert abs(ELBOW[1] - FINAL_J) < 1e-3, "the deck reaches the exhaustive best"
    # a good K=2 really can beat a poor K=3
    assert WORST_K3 > ELBOW[1]
    # all 28 pair starts land in one place
    o = all_pair_starts()
    assert len(o) == PAIR_OUTCOMES and sum(o.values()) == PAIR_STARTS, o
    hp = hard_points()
    assert len(hp) == 180
    assert sum(HARD_FAIL_SIZES) == 180 and sum(HARD_BEST_SIZES) == 180
    assert HARD_FAIL_J > HARD_BEST_J
    assert abs(HARD_WORST_RATIO - 111.776 / HARD_BEST_J) < 0.01
    print("M25 _d.py self-check: OK")

if "PALETTE" not in dir():
    _selfcheck()
