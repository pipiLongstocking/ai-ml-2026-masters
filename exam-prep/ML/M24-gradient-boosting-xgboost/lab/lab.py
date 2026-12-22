"""M24 lab -- gradient boosting from scratch, on the lecture's own six rows.

Three TODOs. Each is one or two lines. Fill them in, then run.
Stuck? solution.py beside this file has the answers.

Run:  python3 solution.py
"""
import math

HEIGHT = [5.4, 5.2, 5.0, 5.6, 6.0, 4.0]
AGE    = [28, 26, 28, 25, 25, 22]
MALE   = [1, 0, 0, 1, 1, 0]
Y      = [88.0, 76.0, 56.0, 73.0, 77.0, 57.0]
N      = len(Y)
NAMES  = ["5.4 M", "5.2 F", "5.0 F", "5.6 M", "6.0 M", "4.0 F"]

# the lecture's hand-drawn tree: these rows share a leaf
DECK_GROUPS = [[0], [1, 2], [3, 4], [5]]


def bar(label, value, scale=0.45, width=34):
    n = int(round(abs(value) * scale))
    n = min(n, width)
    side = ("+" if value >= 0 else "-")
    return "%-7s %s%s %6.2f" % (label, side, "#" * n, value)


# ---------------------------------------------------------------- TODO 1
def constant_model(y):
    """The dummy model F0: the constant that minimises squared loss.

    TODO 1: for squared loss that constant is the MEAN of y.
    Return it as a float.
    """
    raise NotImplementedError("TODO 1: return the mean of y")


# ---------------------------------------------------------------- TODO 2
def pseudo_residuals(y, F):
    """The negative gradient of (1/2)(y - F)^2 with respect to F.

    TODO 2: differentiate, negate, and you get y - F. Return the list.
    """
    raise NotImplementedError("TODO 2: return [y[i] - F[i] for each i]")


# ---------------------------------------------------------------- TODO 3
def fit_leaves(resid, groups):
    """Each leaf predicts the MEAN of the residuals that land in it.

    TODO 3: for every group of row indices, compute the mean of their
    residuals and give that value to each row in the group.
    """
    out = [0.0] * len(resid)
    for g in groups:
        # TODO 3: m = the mean of resid[i] for i in g, then set out[i] = m
        #         for every i in g.
        raise NotImplementedError("TODO 3: average the residuals in each leaf")
    return out


def rmse(F):
    return math.sqrt(sum((Y[i] - F[i]) ** 2 for i in range(N)) / N)


# ------------------------------------------------- a real fitted tree
def best_tree(resid, max_leaves=4):
    """Grow a greedy regression tree on (height, age, gender)."""
    feats = [HEIGHT, AGE, MALE]

    def sse(idx):
        if not idx:
            return 0.0
        m = sum(resid[i] for i in idx) / len(idx)
        return sum((resid[i] - m) ** 2 for i in idx)

    def best_split(idx):
        best = None
        for f in feats:
            vals = sorted(set(f))
            for k in range(len(vals) - 1):
                t = (vals[k] + vals[k + 1]) / 2
                L = [i for i in idx if f[i] < t]
                R = [i for i in idx if f[i] >= t]
                if not L or not R:
                    continue
                s = sse(L) + sse(R)
                if best is None or s < best[0]:
                    best = (s, L, R)
        return best

    leaves = [list(range(N))]
    while len(leaves) < max_leaves:
        gains = []
        for li, leaf in enumerate(leaves):
            sp = best_split(leaf)
            if sp:
                gains.append((sse(leaf) - sp[0], li, sp))
        if not gains:
            break
        gains.sort(key=lambda g: -g[0])
        _, li, (_, L, R) = gains[0]
        leaves = leaves[:li] + [L, R] + leaves[li + 1:]
    return leaves


def main():
    print("=" * 66)
    print("STEP 1  The dummy model F0")
    print("=" * 66)
    F0 = constant_model(Y)
    print("  weights: %s" % " ".join("%.0f" % v for v in Y))
    print("  mean    = %s / %d = %.4f" % (sum(Y), N, F0))
    print("  the slide rounds this to 71.2 and carries 71.2 forward.")
    print()

    print("=" * 66)
    print("STEP 2  Round 1 residuals -- and a rounding trap")
    print("=" * 66)
    r_true = pseudo_residuals(Y, [F0] * N)
    r_deck = pseudo_residuals(Y, [71.2] * N)
    print("  %-8s %10s %12s %12s" % ("row", "weight", "vs 71.1667", "vs 71.2"))
    print("  " + "-" * 44)
    for i in range(N):
        print("  %-8s %10.0f %12.4f %12.1f" % (NAMES[i], Y[i], r_true[i], r_deck[i]))
    print("  " + "-" * 44)
    print("  %-8s %10s %12.10f %12.1f" % ("sum", "", sum(r_true), sum(r_deck)))
    print()
    print("  Residuals from a least-squares constant MUST sum to zero, and")
    print("  the exact ones do. The slide's sum to -0.2, because they were")
    print("  taken against the rounded 71.2. Round when you print, not when")
    print("  you compute.")
    print()

    print("=" * 66)
    print("STEP 3  The lecture's tree, and what it costs")
    print("=" * 66)
    h1 = fit_leaves(r_deck, DECK_GROUPS)
    print("  %-8s %10s %10s" % ("row", "residual", "leaf value"))
    print("  " + "-" * 30)
    for i in range(N):
        print("  %-8s %10.1f %10.1f" % (NAMES[i], r_deck[i], h1[i]))
    print()
    sse_deck = sum((r_deck[i] - h1[i]) ** 2 for i in range(N))
    leaves = best_tree(r_deck)
    hb = [0.0] * N
    for leaf in leaves:
        m = sum(r_deck[i] for i in leaf) / len(leaf)
        for i in leaf:
            hb[i] = m
    sse_fit = sum((r_deck[i] - hb[i]) ** 2 for i in range(N))
    print("  a greedy four-leaf tree instead groups:")
    for leaf in leaves:
        m = sum(r_deck[i] for i in leaf) / len(leaf)
        print("    {%s}  ->  %+.2f" % (", ".join(NAMES[i] for i in leaf), m))
    print()
    print("  training SSE   lecture's tree %8.2f" % sse_deck)
    print("                 fitted tree    %8.2f" % sse_fit)
    print()
    print("  The lecture puts rows '5.2 F' (+4.8) and '5.0 F' (-15.2) in one")
    print("  leaf, so that leaf predicts -5.2 for a row that needs +4.8.")
    print("  No fitting procedure would choose that. The slide's ARITHMETIC")
    print("  is right; its TREE was drawn, not fitted.")
    print()

    print("=" * 66)
    print("STEP 4  One round of the update, reproducing the slide")
    print("=" * 66)
    LR = 0.1
    F1 = [round(71.2 + LR * h1[i], 1) for i in range(N)]
    print("  %-8s %8s %8s %26s" % ("row", "F0", "h1", "F1 = F0 + 0.1*h1"))
    print("  " + "-" * 54)
    for i in range(N):
        print("  %-8s %8.1f %8.1f   71.2 + 0.1*(%6.1f) = %6.1f"
              % (NAMES[i], 71.2, h1[i], h1[i], F1[i]))
    print()
    assert [round(v, 1) for v in F1] == [72.9, 70.7, 70.7, 71.6, 71.6, 69.8]
    print("  -> matches the slide exactly: 72.9 70.7 70.7 71.6 71.6 69.8")
    print()

    print("=" * 66)
    print("STEP 5  Round 2 -- and a row that gets WORSE")
    print("=" * 66)
    r2 = [round(Y[i] - F1[i], 1) for i in range(N)]
    print("  %-8s %10s %10s %12s" % ("row", "was", "now", "change"))
    print("  " + "-" * 44)
    for i in range(N):
        a, b = abs(r_deck[i]), abs(r2[i])
        tag = "shrank" if b < a else "GREW"
        print("  %-8s %10.1f %10.1f   %s" % (NAMES[i], r_deck[i], r2[i], tag))
    print()
    grew = [i for i in range(N) if abs(r2[i]) > abs(r_deck[i])]
    print("  rows that got worse: %s" % ", ".join(NAMES[i] for i in grew))
    print("  Row '5.2 F' needed +4.8 but its leaf said -5.2, so the update")
    print("  pushed it the WRONG WAY. It was outvoted by its leaf-mate.")
    print("  A leaf fits the AVERAGE of its members; only the total loss is")
    print("  guaranteed to fall, never every individual row.")
    print()

    print("=" * 66)
    print("STEP 6  Sixty rounds -- the lecture's tree versus a fitted one")
    print("=" * 66)
    print("  %-8s %16s %16s" % ("round", "RMSE (deck tree)", "RMSE (fitted)"))
    print("  " + "-" * 42)
    Fd = [71.2] * N
    Ff = [71.2] * N
    print("  %-8d %16.4f %16.4f" % (0, rmse(Fd), rmse(Ff)))
    for m in range(1, 61):
        rd = pseudo_residuals(Y, Fd)
        hd = fit_leaves(rd, DECK_GROUPS)
        Fd = [Fd[i] + LR * hd[i] for i in range(N)]
        rf = pseudo_residuals(Y, Ff)
        lv = best_tree(rf)
        hf = [0.0] * N
        for leaf in lv:
            mm = sum(rf[i] for i in leaf) / len(leaf)
            for i in leaf:
                hf[i] = mm
        Ff = [Ff[i] + LR * hf[i] for i in range(N)]
        if m in (1, 5, 10, 20, 40, 60):
            print("  %-8d %16.4f %16.4f" % (m, rmse(Fd), rmse(Ff)))
    print()
    print("  The fitted tree reaches %.4f. The lecture's tree STALLS at" % rmse(Ff))
    print("  %.4f and will never do better, however long you run it:" % rmse(Fd))
    print("  its -5.2 leaf is permanently wrong for both rows inside it.")
    print()
    print("  final predictions, lecture's tree:")
    for i in range(N):
        print("    %-8s target %5.1f   got %7.2f   off by %+6.2f"
              % (NAMES[i], Y[i], Fd[i], Fd[i] - Y[i]))
    print()

    print("=" * 66)
    print("STEP 7  The learning rate IS the number of trees")
    print("=" * 66)
    print("  How many rounds to get the training RMSE under 0.5, using a")
    print("  properly fitted tree?")
    print()
    print("  %-10s %14s %16s" % ("rate", "rounds needed", "rate x rounds"))
    print("  " + "-" * 42)
    for lr in (0.4, 0.2, 0.1, 0.05, 0.025):
        F = [71.2] * N
        for m in range(1, 2001):
            r = pseudo_residuals(Y, F)
            lv = best_tree(r)
            h = [0.0] * N
            for leaf in lv:
                mm = sum(r[i] for i in leaf) / len(leaf)
                for i in leaf:
                    h[i] = mm
            F = [F[i] + lr * h[i] for i in range(N)]
            if rmse(F) < 0.5:
                break
        print("  %-10s %14d %16.1f" % (lr, m, lr * m))
    print()
    print("  Halve the rate and you roughly double the rounds -- the product")
    print("  is nearly constant. They are ONE knob, not two.")
    print()

    print("=" * 66)
    print("STEP 8  Other losses give other pseudo-residuals")
    print("=" * 66)
    print("  Same six rows, same F0 = 71.2, four different losses.")
    print()
    r = r_deck
    rows = [
        ("squared   y-F",        [v for v in r]),
        ("absolute  sign(y-F)",  [(1.0 if v > 0 else -1.0 if v < 0 else 0.0) for v in r]),
        ("Huber d=5 clip",       [max(-5.0, min(5.0, v)) for v in r]),
    ]
    print("  %-22s %s" % ("loss", " ".join("%7s" % n for n in NAMES)))
    print("  " + "-" * 78)
    for nm, vals in rows:
        print("  %-22s %s" % (nm, " ".join("%7.2f" % v for v in vals)))
    print()
    print("  Squared loss hands the next tree '88 is 16.8 light'. Absolute")
    print("  loss hands it '88 is light', full stop -- magnitude discarded.")
    print("  That is not a bug: it CAPS how much one extreme row can drag")
    print("  the ensemble around. Choosing the loss is choosing how much a")
    print("  single outlier is allowed to matter.")
    print()
    print("  Watch what one outlier does. Change row 1 from 88 kg to 300 kg:")
    Y2 = list(Y); Y2[0] = 300.0
    m2 = sum(Y2) / N
    print("    the mean F0 moves from %.2f to %.2f -- dragged %+.2f kg by"
          % (sum(Y) / N, m2, m2 - sum(Y) / N))
    print("    one row, because squared loss squares its 229 kg error.")
    srt = sorted(Y2)
    med = (srt[2] + srt[3]) / 2
    print("    the MEDIAN (absolute loss's F0) moves from %.1f to %.1f."
          % ((sorted(Y)[2] + sorted(Y)[3]) / 2, med))
    print()
    print("  Done. The whole of gradient boosting is in STEP 2, 3 and 4:")
    print("  take the gradient, fit a tree to it, add a fraction of it on.")


if __name__ == "__main__":
    main()
