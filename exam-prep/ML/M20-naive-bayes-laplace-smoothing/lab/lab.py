"""
ML L20 -- Naive Bayes and Laplace smoothing: the guided lab.

You will build naive Bayes from counts, watch a single empty cell veto a whole
class, fix it with one pseudo-count per cell, and see the prediction reverse.

Fill in the three TODOs, then run:      python3 lab.py
Stuck? solution.py has the answers, but try first -- all three are two-liners.
"""
from fractions import Fraction as F

# --------------------------------------------------------------------------
# The data (CS11 slides 25-33). Five attributes, one label, seven rows.
# --------------------------------------------------------------------------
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


# ==========================================================================
# TODO 1 -- the add-alpha estimate.
#
#   unsmoothed (alpha = 0):   Nic / Nc
#   add-alpha  (alpha > 0):   (Nic + alpha) / (Nc + alpha * d)
#
# Nic = rows of this class with this attribute value
# Nc  = rows of this class
# d   = how many DISTINCT values this attribute can take (per attribute!)
#
# Use Fraction arithmetic (F) so the numbers stay exact.
# ==========================================================================
def estimate(Nic, Nc, d, alpha):
    # TODO: return the estimate as a Fraction.
    # Hint: F(Nic, Nc) when alpha == 0, otherwise (F(Nic) + alpha) / (F(Nc) + alpha * d)
    raise NotImplementedError("TODO 1")


# ==========================================================================
# TODO 2 -- the naive Bayes score for one class.
#
#   score = P(class) * prod over the five attributes of P(query_i | class)
#
# P(class) is just (rows in class) / (rows in total).
# For each attribute i, count how many rows of this class have QUERY[i],
# then call estimate(...) with the right d.
# ==========================================================================
def nb_score(cls, alpha=0):
    rows = YES if cls == "Yes" else NO
    Nc = len(rows)
    # TODO: start from the prior, then multiply in the five conditionals.
    # Hint:
    #   p = F(Nc, len(ROWS))
    #   for i, a in enumerate(ATTR):
    #       Nic = sum(1 for r in rows if r[i] == QUERY[i])
    #       p *= estimate(Nic, Nc, len(DVALS[a]), alpha)
    #   return p
    raise NotImplementedError("TODO 2")


# ==========================================================================
# TODO 3 -- the decision.
# Return "Yes" or "No", whichever scores higher.
# ==========================================================================
def predict(alpha=0):
    # TODO: compare nb_score("Yes", alpha) with nb_score("No", alpha).
    raise NotImplementedError("TODO 3")


# --------------------------------------------------------------------------
# For step 6. Same xorshift32 generator the lecture page uses, so the lab,
# the companion figure and the in-page demo all agree to the last digit.
# --------------------------------------------------------------------------
import math

def _rng(seed):
    a = seed & 0xFFFFFFFF
    def nxt():
        nonlocal a
        a ^= (a << 13) & 0xFFFFFFFF
        a ^= a >> 17
        a ^= (a << 5) & 0xFFFFFFFF
        a &= 0xFFFFFFFF
        return a / 4294967296.0
    return nxt


def dup_experiment(ks=(1, 2, 4, 5, 10, 30), n=6000, p_dup=0.75, p_riv=0.60,
                   seed=7):
    rng = _rng(seed)
    y, a, b = [], [], []
    for _ in range(n):
        yi = 0 if rng() < 0.5 else 1
        y.append(yi)
        a.append(yi if rng() < p_dup else 1 - yi)
        b.append(yi if rng() < p_riv else 1 - yi)
    h, out = n // 2, []
    for k in ks:
        X = [[a[i]] * k + [b[i]] for i in range(n)]
        nf = k + 1
        cnt, N = [[0] * nf, [0] * nf], [0, 0]
        for i in range(h):
            N[y[i]] += 1
            for j in range(nf):
                cnt[y[i]][j] += X[i][j]
        th = [[(cnt[c][j] + 1) / (N[c] + 2) for j in range(nf)] for c in (0, 1)]
        pri = [N[0] / h, N[1] / h]
        ok = cf = br = 0.0
        for i in range(h, n):
            lg = []
            for c in (0, 1):
                s = math.log(pri[c])
                for j in range(nf):
                    s += math.log(th[c][j]) if X[i][j] else math.log(1 - th[c][j])
                lg.append(s)
            mx = max(lg)
            e = [math.exp(v - mx) for v in lg]
            t = e[0] + e[1]
            p = [e[0] / t, e[1] / t]
            ok += ((1 if p[1] > p[0] else 0) == y[i])
            cf += max(p)
            br += (p[1] - y[i]) ** 2
        out.append((k, ok / (n - h), cf / (n - h), br / (n - h)))
    return out

# --------------------------------------------------------------------------
# Everything below is written for you. Run it once the TODOs are done.
# --------------------------------------------------------------------------
def show(alpha, heading):
    print()
    print("=" * 70)
    print(heading)
    print("=" * 70)
    print("  query = %s" % (", ".join(QUERY)))
    print()
    for cls in ("Yes", "No"):
        rows = YES if cls == "Yes" else NO
        Nc = len(rows)
        parts = []
        for i, a in enumerate(ATTR):
            Nic = sum(1 for r in rows if r[i] == QUERY[i])
            d = len(DVALS[a])
            e = estimate(Nic, Nc, d, alpha)
            flag = "   <-- ZERO" if e == 0 else ""
            parts.append("    P(%-7s| %-3s) = %2d%s / %2d%s = %-7s%s"
                         % (QUERY[i], cls, Nic,
                            ("+%g" % alpha) if alpha else "  ",
                            Nc, ("+%g" % (alpha * d)) if alpha else "  ",
                            str(e), flag))
        print("  class %s   (prior %s)" % (cls, F(Nc, len(ROWS))))
        print("\n".join(parts))
        print("    score = %s = %.8f" % (nb_score(cls, alpha),
                                         float(nb_score(cls, alpha))))
        print()
    sy, sn = float(nb_score("Yes", alpha)), float(nb_score("No", alpha))
    tot = sy + sn
    print("  --> predicts %s" % predict(alpha))
    if tot > 0:
        print("      as posteriors: Yes %.4f   No %.4f" % (sy / tot, sn / tot))


def main():
    # ---- step 1: no smoothing ------------------------------------------
    show(0, "STEP 1  Maximum likelihood, no smoothing")
    print("""
  Look at P(Rainy | Yes). None of the three Yes rows was Rainy, so the
  estimate is 0/3 = 0 -- and because naive Bayes MULTIPLIES, that single
  zero drags the whole Yes score to exactly zero. The other four factors
  never got a vote. The classifier says No, but not because No fitted
  well; it says No because Yes was vetoed by one empty cell.""")

    # ---- step 2: Laplace -----------------------------------------------
    show(1, "STEP 2  Laplace smoothing, alpha = 1")
    print("""
  One pseudo-count per cell and nothing is zero any more. Watch the
  denominators: Sky, Humidity, Wind and Forecast have d = 2 so they gain
  2, but AirTemp has THREE values (Warm, Cold, Hot) so it gains 3. Using
  one d everywhere is the classic exam mistake.""")

    # ---- step 3: the flip ----------------------------------------------
    print()
    print("=" * 70)
    print("STEP 3  The smoothing changed the answer")
    print("=" * 70)
    print("  unsmoothed : Yes %.8f   No %.8f   -> %s"
          % (float(nb_score("Yes", 0)), float(nb_score("No", 0)), predict(0)))
    print("  alpha = 1  : Yes %.8f   No %.8f   -> %s"
          % (float(nb_score("Yes", 1)), float(nb_score("No", 1)), predict(1)))
    assert predict(0) == "No" and predict(1) == "Yes", \
        "expected the prediction to flip -- check your TODOs"
    print("""
  Same model, same data, opposite conclusions. Whether you smooth is not
  a footnote you may choose silently -- here it IS the answer. Say which
  you used, every time.""")

    # ---- step 4: how much smoothing? -----------------------------------
    print()
    print("=" * 70)
    print("STEP 4  alpha is a real hyperparameter, not a magic 1")
    print("=" * 70)
    print("     alpha        Yes          No      predicts")
    for a in (0, 0.1, 0.15, 0.2, 0.5, 1, 2, 5, 9, 10, 50):
        print("  %8.2f   %.8f   %.8f    %s"
              % (a, float(nb_score("Yes", a)), float(nb_score("No", a)),
                 predict(a)))

    def bisect(lo, hi):
        p0 = predict(lo)
        for _ in range(200):
            m = (lo + hi) / 2
            if predict(m) == p0: lo = m
            else: hi = m
        return (lo + hi) / 2

    lo, hi = bisect(0.0, 1.0), bisect(5.0, 20.0)
    print()
    print("  the prediction flips at alpha = %.6f and again at %.6f" % (lo, hi))
    print("  so the usable band on this query is roughly %.3f < alpha < %.2f"
          % (lo, hi))
    print("""
  Why does it swing BACK to No? As alpha grows, every estimate is dragged
  towards 1/d -- the same value for both classes. The likelihoods cancel
  and the decision is handed to the prior, which favours No (4/7 vs 3/7).
  Check that limit directly:""")
    big = 1e9
    print("    alpha = 1e9 : Yes %.8f   No %.8f"
          % (float(nb_score("Yes", big)), float(nb_score("No", big))))
    print("    prior ratio : 3/7 = %.8f, 4/7 = %.8f" % (3 / 7, 4 / 7))
    print("    ratio of the two scores: %.6f   (3/4 = 0.750000)"
          % (float(nb_score("Yes", big)) / float(nb_score("No", big))))

    # ---- step 5: against a library -------------------------------------
    print()
    print("=" * 70)
    print("STEP 5  Cross-check against scikit-learn")
    print("=" * 70)
    try:
        import numpy as np
        from sklearn.naive_bayes import CategoricalNB
        enc = {a: {v: i for i, v in enumerate(DVALS[a])} for a in ATTR}
        X = np.array([[enc[a][r[i]] for i, a in enumerate(ATTR)] for r in ROWS])
        y = np.array([1 if r[5] == "Yes" else 0 for r in ROWS])
        q = np.array([[enc[a][QUERY[i]] for i, a in enumerate(ATTR)]])
        m = CategoricalNB(alpha=1.0, force_alpha=True).fit(X, y)
        jl = np.exp(m.predict_joint_log_proba(q)[0])
        print("  sklearn  : Yes %.8f   No %.8f   -> %s"
              % (jl[1], jl[0], "Yes" if m.predict(q)[0] == 1 else "No"))
        print("  yours    : Yes %.8f   No %.8f   -> %s"
              % (float(nb_score("Yes", 1)), float(nb_score("No", 1)),
                 predict(1)))
        ok = (abs(jl[1] - float(nb_score("Yes", 1))) < 1e-9 and
              abs(jl[0] - float(nb_score("No", 1))) < 1e-9)
        print("  identical to 1e-9:", ok)
        assert ok, "your smoothed scores should match CategoricalNB exactly"
    except ImportError:
        print("  (scikit-learn not installed -- skipping)")


    # ---- step 6: what the naive assumption actually costs ---------------
    print()
    print("=" * 70)
    print("STEP 6  Correlated features: when does the assumption bite?")
    print("=" * 70)
    print("""  Take two features -- one we duplicate k times, one rival we leave
  alone -- and build the data ONCE so only k changes. Duplicated
  features are the worst possible violation of conditional
  independence: each copy adds nothing and they are perfectly
  correlated given the class.""")
    for p_dup, p_riv, label in ((0.75, 0.60, "A: duplicate the STRONGER feature"),
                                (0.60, 0.85, "B: duplicate the WEAKER feature")):
        print()
        print("  CASE %s   (duplicated %.0f%% reliable, rival %.0f%% reliable)"
              % (label, p_dup * 100, p_riv * 100))
        print("     k   accuracy   confidence")
        for k, acc, conf, _ in dup_experiment(ks=(1, 2, 4, 5, 10, 30),
                                              p_dup=p_dup, p_riv=p_riv):
            print("  %4d   %8.4f   %10.4f" % (k, acc, conf))
    print("""
  Case A: accuracy does not move by a single prediction, while the
  model's confidence climbs to 1.0000 -- certain of everything, wrong
  about a quarter of it. The copies only widened a gap that had
  already decided every case.

  Case B: accuracy holds to k = 4 and then COLLAPSES at k = 5. Here
  the rival was the better feature, and five mediocre votes outnumber
  one good vote. Naive Bayes does not weigh evidence, it counts it --
  and the same evidence entered the count five times.

  So the folklore ("naive Bayes is robust to correlated features") is
  only half true. The probabilities are always wrecked. The decisions
  survive only when the redundant group was already carrying them.
  De-duplicate your features before trusting the vote.""")

    print("""
=======================================================================
What you built
=======================================================================
  * Naive Bayes from nothing but counts -- no optimiser, no iterations.
  * The zero-frequency failure, seen rather than described: one empty
    cell out of ten vetoed an entire class.
  * Laplace smoothing, with the per-attribute d that most people get
    wrong, reproducing scikit-learn's CategoricalNB to nine decimals.
  * The real lesson about alpha: too little leaves the zero, too much
    erases the data and lets the prior decide. There is a band, and you
    should find it by cross-validation, not by trusting the default.
  * And what the naive assumption really costs: always the
    probabilities, and the decisions too whenever a redundant group of
    features outvotes a better one.
""")


if __name__ == "__main__":
    main()
