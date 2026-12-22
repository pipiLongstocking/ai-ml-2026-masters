"""Shared data for M23: the CS13 AdaBoost example, both conventions."""
import math

X = [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0]
Y = [1, 1, 1, -1, -1, -1, -1, 1, 1, 1]
N = len(X)
XTEST = 0.65

def stump(k, lc, rc, xs=None):
    return [lc if x <= k else rc for x in (X if xs is None else xs)]

# the three base classifiers of slides 17-23
RULES = [(0.75, -1, 1), (0.05, 1, 1), (0.30, 1, -1)]
LABELS = ["C1:  x <= 0.75 -> -1,  x > 0.75 -> +1",
          "C2:  +1 everywhere (nothing lies left of 0.05)",
          "C3:  x <= 0.30 -> +1,  x > 0.30 -> -1"]
CS = [stump(*r) for r in RULES]

# what the deck prints
DECK_ALPHA = [1.7380, 2.7784, 4.1195]
DECK_ALPHA2_SLIDE20 = 2.7587          # the same alpha, three slides earlier
DECK_EPS = [0.03, 0.004, 0.000264]

def run(divide_by_n):
    """Return per-round (weights_in, wrong, eps, alpha, weights_out, mass_on_wrong)."""
    w = [1.0 / N] * N
    hist = []
    for C in CS:
        wrong = [j for j in range(N) if C[j] != Y[j]]
        raw = sum(w[j] for j in wrong)
        eps = raw / N if divide_by_n else raw
        a = 0.5 * math.log((1 - eps) / eps)
        nw = [w[j] * math.exp(a if C[j] != Y[j] else -a) for j in range(N)]
        Z = sum(nw)
        nw = [v / Z for v in nw]
        hist.append({"w_in": w, "wrong": wrong, "raw": raw, "eps": eps,
                     "alpha": a, "Z": Z, "w_out": nw,
                     "mass_on_wrong": sum(nw[j] for j in wrong)})
        w = nw
    return hist

DECK = run(True)       # the deck's convention: eps divided by N
TRUE = run(False)      # correct AdaBoost

ALPHA_DECK = [h["alpha"] for h in DECK]
ALPHA_TRUE = [h["alpha"] for h in TRUE]

def ensemble_pred(alphas, xs=None):
    xs = X if xs is None else xs
    rows = [stump(*r, xs=xs) for r in RULES]
    out = []
    for j in range(len(xs)):
        s = sum(alphas[i] * rows[i][j] for i in range(3))
        out.append(1 if s > 0 else -1)
    return out

def margin(alphas, x):
    return sum(a * (lc if x <= k else rc)
               for a, (k, lc, rc) in zip(alphas, RULES))

def accuracy(pred):
    return sum(1 for p, y in zip(pred, Y) if p == y)

def best_single_stump():
    best = (-1, None)
    ks = [0.05] + [round((X[i] + X[i+1]) / 2, 3) for i in range(N - 1)] + [1.05]
    for k in ks:
        for lc in (1, -1):
            for rc in (1, -1):
                a = accuracy(stump(k, lc, rc))
                if a > best[0]:
                    best = (a, (k, lc, rc))
    return best

BEST = best_single_stump()
ACC_DECK = accuracy(ensemble_pred(ALPHA_DECK))
ACC_TRUE = accuracy(ensemble_pred(ALPHA_TRUE))

# eps2 under the deck's convention, with and without rounding the weights
EPS2_EXACT = DECK[1]["eps"]
EPS2_ROUNDED = 4 * 0.01 / N
A2_EXACT = 0.5 * math.log((1 - EPS2_EXACT) / EPS2_EXACT)
A2_ROUNDED = 0.5 * math.log((1 - EPS2_ROUNDED) / EPS2_ROUNDED)

def alpha_of(eps):
    return 0.5 * math.log((1 - eps) / eps)

def _selfcheck():
    for i in range(3):
        assert abs(ALPHA_DECK[i] - DECK_ALPHA[i]) < 5e-4, \
            "round %d: %.4f vs deck %.4f" % (i + 1, ALPHA_DECK[i], DECK_ALPHA[i])
    # the deck's epsilons
    assert abs(DECK[0]["eps"] - 0.03) < 1e-9
    assert abs(DECK[1]["eps"] - 0.0038462) < 1e-6
    # correct AdaBoost puts EXACTLY half the mass on the previously wrong points
    for h in TRUE:
        assert abs(h["mass_on_wrong"] - 0.5) < 1e-12, h["mass_on_wrong"]
    # the deck's convention does not
    for h in DECK:
        assert abs(h["mass_on_wrong"] - 0.5) > 0.4
    # after the first correct round the weights are exactly 1/6 and 1/14
    assert abs(TRUE[0]["w_out"][0] - 1/6) < 1e-12
    assert abs(TRUE[0]["w_out"][3] - 1/14) < 1e-12
    assert abs(TRUE[0]["eps"] - 0.3) < 1e-12
    assert abs(ALPHA_TRUE[0] - 0.4236489) < 1e-6
    # the two printed alpha_2 values
    assert abs(A2_EXACT - 2.7784) < 5e-4 and abs(A2_ROUNDED - 2.7587) < 5e-4
    assert abs(A2_EXACT - DECK_ALPHA[1]) < 5e-4
    assert abs(A2_ROUNDED - DECK_ALPHA2_SLIDE20) < 5e-4
    # both conventions answer -1 at the test point and fit the data perfectly
    for A in (ALPHA_DECK, ALPHA_TRUE):
        assert margin(A, XTEST) < 0
    assert ACC_DECK == 10 and ACC_TRUE == 10
    assert BEST[0] == 7
    print("M23 _d.py self-check: OK")

if "PALETTE" not in dir():
    _selfcheck()
