"""M25 lab -- k-means from scratch, on the lecture's own eight candidates.

Three TODOs, each one or two lines. Fill them in, then run.
Stuck? solution.py beside this file has the answers.

Run:  python3 solution.py
"""
import itertools, math, random

WEIGHT  = [72, 56, 60, 68, 72, 77, 70, 84]
GLUCOSE = [185, 170, 168, 179, 182, 188, 180, 183]
X = [(float(WEIGHT[i]), float(GLUCOSE[i])) for i in range(8)]
N = 8
NAMES = [str(i + 1) for i in range(N)]


# ---------------------------------------------------------------- TODO 1
def d2(a, b):
    """Squared Euclidean distance between two 2-D points.

    TODO 1: (a0-b0)^2 + (a1-b1)^2.  Do NOT take the square root --
    it costs time and cannot change which centroid is nearest.
    """
    raise NotImplementedError("TODO 1: squared Euclidean distance")


# ---------------------------------------------------------------- TODO 2
def e_step(pts, cen):
    """Assign every point to its nearest centroid.

    TODO 2: for each point, compute d2 to every centroid and return the
    INDEX of the smallest.  Return a list of one index per point.
    """
    out = []
    for p in pts:
        # TODO 2: ds = [d2(p, c) for c in cen]; append the index of the min
        raise NotImplementedError("TODO 2: assign p to its nearest centroid")
    return out


# ---------------------------------------------------------------- TODO 3
def m_step(pts, lbl, K, cen):
    """Move each centroid to the mean of the points assigned to it.

    TODO 3: for each k, collect the points with lbl == k and return their
    mean as a tuple.  If a cluster ended up empty, keep its old centroid.
    """
    out = []
    for k in range(K):
        mem = [pts[i] for i in range(len(pts)) if lbl[i] == k]
        if not mem:
            out.append(cen[k])          # empty cluster: keep the old centroid
        else:
            # TODO 3: append the mean of mem as a (x, y) tuple
            raise NotImplementedError("TODO 3: the mean of the cluster's points")
    return out


def J(pts, lbl, cen):
    return sum(d2(pts[i], cen[lbl[i]]) for i in range(len(pts)))


def kmeans(pts, init, iters=300):
    cen = [tuple(c) for c in init]
    K = len(cen)
    hist = []
    for _ in range(iters):
        lbl = e_step(pts, cen)
        Je = J(pts, lbl, cen)
        new = m_step(pts, lbl, K, cen)
        Jm = J(pts, lbl, new)
        hist.append({"lbl": lbl, "before": cen, "cen": new, "Je": Je, "Jm": Jm})
        if all(abs(new[k][0] - cen[k][0]) < 1e-12 and
               abs(new[k][1] - cen[k][1]) < 1e-12 for k in range(K)):
            break
        cen = new
    return hist


def groups(lbl, K=2):
    return ["{%s}" % ",".join(NAMES[i] for i in range(N) if lbl[i] == k)
            for k in range(K)]


def main():
    print("=" * 68)
    print("STEP 1  One E-step by hand, in squared distances")
    print("=" * 68)
    cen = [X[0], X[1]]
    print("  initial centroids: C1 = candidate 1 %s, C2 = candidate 2 %s"
          % (cen[0], cen[1]))
    print()
    print("  %-14s %22s %22s %7s" % ("candidate", "d2 to C1", "d2 to C2", "goes"))
    print("  " + "-" * 68)
    for i in range(N):
        a, b = d2(X[i], cen[0]), d2(X[i], cen[1])
        k = 0 if a <= b else 1
        sa = "%.0f^2+%.0f^2 = %7.0f" % (abs(X[i][0]-cen[0][0]),
                                        abs(X[i][1]-cen[0][1]), a)
        sb = "%.0f^2+%.0f^2 = %7.0f" % (abs(X[i][0]-cen[1][0]),
                                        abs(X[i][1]-cen[1][1]), b)
        print("  %-14s %22s %22s %7s"
              % ("%s %s" % (NAMES[i], (int(X[i][0]), int(X[i][1]))), sa, sb,
                 "C%d" % (k + 1)))
    lbl = e_step(X, cen)
    print()
    print("  C1 = %s   C2 = %s" % tuple(groups(lbl)))
    assert groups(lbl) == ["{1,4,5,6,7,8}", "{2,3}"]
    print("  -> matches the slide.")
    print()

    print("=" * 68)
    print("STEP 2  The M-step, and convergence")
    print("=" * 68)
    h = kmeans(X, [X[0], X[1]])
    print("  %-6s %26s %26s %10s" % ("iter", "centroid 1", "centroid 2", "J"))
    print("  " + "-" * 70)
    for t, st in enumerate(h, 1):
        print("  %-6d %26s %26s %10.2f"
              % (t, "(%.2f, %.2f)" % st["cen"][0],
                 "(%.2f, %.2f)" % st["cen"][1], st["Jm"]))
    print()
    print("  iterations until nothing moved: %d" % len(h))
    print("  the deck's answer: 2.  final J = %.2f" % h[-1]["Jm"])
    assert len(h) == 2
    print()

    print("=" * 68)
    print("STEP 3  J can never rise -- check it at every half-step")
    print("=" * 68)
    print("  %-8s %14s %14s %12s" % ("step", "J after E", "J after M", "ok?"))
    print("  " + "-" * 50)
    prev = float("inf")
    for t, st in enumerate(h, 1):
        ok = st["Je"] <= prev + 1e-9 and st["Jm"] <= st["Je"] + 1e-9
        print("  %-8d %14.2f %14.2f %12s" % (t, st["Je"], st["Jm"],
                                             "yes" if ok else "NO!"))
        assert ok
        prev = st["Jm"]
    print()
    print("  Both steps minimise the SAME J, each over its own variable, so")
    print("  neither can raise it. J >= 0 and there are finitely many")
    print("  assignments, so k-means ALWAYS stops. That is a guarantee of")
    print("  termination, NOT of a good answer.")
    print()

    print("=" * 68)
    print("STEP 4  Is the slide's answer the best one? Check all 127.")
    print("=" * 68)
    results = []
    for mask in range(1, 2 ** (N - 1)):
        a = [(mask >> i) & 1 for i in range(N)]
        if len(set(a)) < 2:
            continue
        c = m_step(X, a, 2, [X[0], X[1]])
        results.append((J(X, a, c), tuple(a)))
    results.sort()
    print("  the five best two-way partitions:")
    for s, a in results[:5]:
        print("    SSE %8.2f   %s | %s" % (s, groups(list(a))[0], groups(list(a))[1]))
    deck = h[-1]["lbl"]
    rank = next(i for i, (s, a) in enumerate(results)
                if sorted(groups(list(a))) == sorted(groups(deck)))
    print()
    print("  the slide's clustering ranks %d of %d. It is the GLOBAL optimum."
          % (rank + 1, len(results)))
    print()

    print("=" * 68)
    print("STEP 5  Does the starting point matter here?  All 28 pairs.")
    print("=" * 68)
    seen = {}
    for i, j in itertools.combinations(range(N), 2):
        hh = kmeans(X, [X[i], X[j]])
        l = hh[-1]["lbl"]
        if len(set(l)) < 2:
            continue
        key = tuple(sorted(groups(l)))
        seen.setdefault(key, [0, hh[-1]["Jm"]])
        seen[key][0] += 1
    for key, (n, jj) in sorted(seen.items()):
        print("    %3d of 28 starts -> J %8.2f   %s | %s" % (n, jj, key[0], key[1]))
    print()
    print("  %d distinct outcome(s). Every single start lands on the same" % len(seen))
    print("  answer -- which is also the global optimum. So this example")
    print("  CANNOT demonstrate the initialisation problem the slides spend")
    print("  two slides warning about. Step 6 builds one that can.")
    print()

    print("=" * 68)
    print("STEP 6  A dataset where the starting point decides the answer")
    print("=" * 68)
    rnd = random.Random(0)
    P = []
    for c in ((0.0, 0.0), (1.6, 0.0), (9.0, 0.0)):
        for _ in range(60):
            P.append((rnd.gauss(c[0], 0.33), rnd.gauss(c[1], 0.33)))
    print("  three blobs of 60 points: two close together at x=0 and x=1.6,")
    print("  one far away at x=9.  K = 3.  400 random starts.")
    print()
    rnd2 = random.Random(11)
    tally, rep = {}, {}
    for t in range(400):
        idx = rnd2.sample(range(len(P)), 3)
        hh = kmeans(P, [P[i] for i in idx])
        jj = round(hh[-1]["Jm"], 3)
        tally[jj] = tally.get(jj, 0) + 1
        rep.setdefault(jj, hh[-1]["lbl"])
    ks = sorted(tally)
    print("  %12s %9s %9s   %s" % ("final J", "starts", "share", "cluster sizes"))
    print("  " + "-" * 56)
    for k in ks:
        l = rep[k]
        sizes = sorted((l.count(c) for c in range(3)), reverse=True)
        print("  %12.3f %9d %8.1f%%   %s" % (k, tally[k], 100 * tally[k] / 400, sizes))
    best = ks[0]
    print()
    print("  best J  = %.3f, reached by %.1f%% of starts"
          % (best, 100 * tally[best] / 400))
    print("  worst J = %.3f = %.2fx the best" % (ks[-1], ks[-1] / best))
    print("  %d distinct local optima." % len(ks))
    print()
    print("  Look at the cluster sizes of the common failure. It does not")
    print("  scatter at random: it swallows the two NEAR blobs into one")
    print("  cluster of 120, then spends its two spare centroids splitting")
    print("  the FAR blob in half. Fully converged -- no step can improve it.")
    print()
    empties = [k for k in ks if 0 in
               [rep[k].count(c) for c in range(3)]]
    if empties:
        print("  And notice the last row: a cluster with ZERO members. If two")
        print("  starting centroids land such that one is never the nearest to")
        print("  ANY point, its cluster empties and the M-step has no points to")
        print("  average -- a division by zero. You asked for 3 clusters and got")
        print("  2. Every real implementation needs a rule for this; ours keeps")
        print("  the old centroid, scikit-learn re-seeds it at the worst-fitting")
        print("  point. It happened in %d of 400 starts here."
              % sum(tally[k] for k in empties))
        print()

    print("=" * 68)
    print("STEP 7  The cheapest fix: just run it ten times")
    print("=" * 68)
    rnd3 = random.Random(5)
    wins = 0
    for trial in range(100):
        bestJ = None
        for _ in range(10):
            idx = rnd3.sample(range(len(P)), 3)
            hh = kmeans(P, [P[i] for i in idx])
            if bestJ is None or hh[-1]["Jm"] < bestJ:
                bestJ = hh[-1]["Jm"]
        if abs(bestJ - best) < 1e-3:
            wins += 1
    print("  keep the best J of 10 random restarts, 100 times over:")
    print("    landed on the best answer in %d of 100 runs." % wins)
    print()
    print("  One random start: %.1f%%.  Best of ten: %d%%." 
          % (100 * tally[best] / 400, wins))
    print("  This is why scikit-learn runs k-means 10 times by default.")
    print()

    print("=" * 68)
    print("STEP 8  Why SSE cannot choose K")
    print("=" * 68)
    print("  best achievable SSE on the eight candidates, by exhaustive search:")
    print()
    print("  %-5s %12s %12s" % ("K", "best SSE", "drop"))
    print("  " + "-" * 32)
    prev = None
    for K in range(1, 7):
        if K == 1:
            c = m_step(X, [0] * N, 1, [X[0]])
            s = J(X, [0] * N, c)
        else:
            s = None
            for a in itertools.product(range(K), repeat=N):
                if len(set(a)) < K:
                    continue
                c = m_step(X, list(a), K, [X[0]] * K)
                v = J(X, list(a), c)
                if s is None or v < s:
                    s = v
        print("  %-5d %12.2f %12s" % (K, s, "--" if prev is None else "%.2f" % (prev - s)))
        assert prev is None or s <= prev + 1e-9
        prev = s
    print()
    print("  It never rises, and at K = N it would be 0 -- every point its")
    print("  own centroid. So 'pick the K with the lowest SSE' always")
    print("  answers 'N', which tells you nothing. That is what the elbow")
    print("  method is for: look for where the DROPS stop being large.")
    print("  Here: 663, then 155, then 39. The elbow is at K = 2.")
    print()
    print("  Done. E-step, M-step, and the two things that decide whether")
    print("  the answer is any good: where you started, and what K you asked for.")


if __name__ == "__main__":
    main()
