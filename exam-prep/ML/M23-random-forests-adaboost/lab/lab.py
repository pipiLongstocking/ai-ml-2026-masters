"""
ML M23 LAB -- AdaBoost by hand, and the invariant that catches the bug
======================================================================

Run me:      python3 lab.py
Stuck?       the finished version is in solution.py

You will implement AdaBoost's three formulas on the lecture's own ten-point
dataset, reproduce the deck's numbers, and then find out why they are wrong.

There are THREE TODOs. Fill them in top to bottom; each step prints a check.
"""
import math

# --------------------------------------------------------------------------
# The data: the same ten points as the bagging unit.
# Positives at BOTH ends, negatives in the middle -- no single threshold
# can separate them, so no stump can score better than 7/10.
# --------------------------------------------------------------------------
X = [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0]
Y = [1, 1, 1, -1, -1, -1, -1, 1, 1, 1]
N = len(X)

# The three stumps the lecture fits, as (threshold, left class, right class).
# Round 2's threshold of 0.05 is below every data point, so C2 says +1 on
# everything -- it is the "always yes" classifier.
RULES = [(0.75, -1, 1), (0.05, 1, 1), (0.30, 1, -1)]


def predict(rule, xs=None):
    """Apply a stump to a list of x values."""
    k, lc, rc = rule
    return [lc if x <= k else rc for x in (X if xs is None else xs)]


# ==========================================================================
# TODO 1 -- the weighted error
#
#   eps = sum of the weights of the rows this classifier got WRONG
#
#       eps = SUM_j  w[j] * 1[ pred[j] != y[j] ]
#
# The weights always sum to 1, so eps is already a proportion. Do NOT
# divide by N -- that is exactly the mistake this lab is about.
# ==========================================================================
def weighted_error(w, pred, y):
    """Total weight sitting on the misclassified rows."""
    # TODO 1: replace the line below.
    # Hint: one line with sum() and zip(), or a plain for-loop.
    raise NotImplementedError("TODO 1: weighted_error")


# ==========================================================================
# TODO 2 -- the vote
#
#       alpha = 0.5 * ln( (1 - eps) / eps )
#
# Half the log-odds of being right. Large when eps is small; exactly 0 at
# eps = 0.5; negative above it.
# ==========================================================================
def alpha_of(eps):
    """Turn a weighted error into the classifier's vote."""
    # TODO 2: replace the line below.
    raise NotImplementedError("TODO 2: alpha_of")


# ==========================================================================
# TODO 3 -- the weight update
#
#   w_new[j] = w[j] * exp(+alpha)   if the row was WRONG
#   w_new[j] = w[j] * exp(-alpha)   if the row was RIGHT
#
# then divide every entry by Z = sum(w_new) so they add to 1 again.
# Return the NORMALISED list.
# ==========================================================================
def reweight(w, pred, y, alpha):
    """Push weight onto the missed rows; return the normalised weights."""
    # TODO 3: replace the line below.
    raise NotImplementedError("TODO 3: reweight")


# --------------------------------------------------------------------------
# Everything below is written for you.
# --------------------------------------------------------------------------
def run_adaboost(divide_by_n=False, verbose=True):
    """Run three rounds. divide_by_n=True reproduces the lecture's slides."""
    w = [1.0 / N] * N
    alphas = []
    for i, rule in enumerate(RULES):
        pred = predict(rule)
        eps = weighted_error(w, pred, Y)
        if divide_by_n:
            eps = eps / N          # <-- the deck's extra division
        a = alpha_of(eps)
        alphas.append(a)
        w_new = reweight(w, pred, Y, a)
        missed = [j for j in range(N) if pred[j] != Y[j]]
        mass = sum(w_new[j] for j in missed)
        if verbose:
            print("  round %d: rule x <= %.2f -> %+d / %+d" % (i + 1, rule[0], rule[1], rule[2]))
            print("    missed %d rows, at x = %s"
                  % (len(missed), ", ".join("%.1f" % X[j] for j in missed)))
            print("    eps = %.6f    alpha = %.4f" % (eps, a))
            print("    weights out: %s" % " ".join("%.4f" % v for v in w_new))
            print("    weight now on the missed rows: %.4f %s"
                  % (mass, "<-- EXACTLY one half" if abs(mass - 0.5) < 1e-9 else ""))
            print()
        w = w_new
    return alphas


def ensemble(alphas, x):
    """The signed weighted vote. Its sign is the prediction."""
    return sum(a * (lc if x <= k else rc)
               for a, (k, lc, rc) in zip(alphas, RULES))


def score(alphas):
    return sum(1 for x, y in zip(X, Y) if (1 if ensemble(alphas, x) > 0 else -1) == y)


def best_single_stump():
    best = (-1, None)
    ks = [0.05] + [round((X[i] + X[i + 1]) / 2, 3) for i in range(N - 1)] + [1.05]
    for k in ks:
        for lc in (1, -1):
            for rc in (1, -1):
                acc = sum(1 for p, y in zip(predict((k, lc, rc)), Y) if p == y)
                if acc > best[0]:
                    best = (acc, (k, lc, rc))
    return best


def line(t):
    print("\n" + "=" * 70); print(t); print("=" * 70)


if __name__ == "__main__":
    # ---------------- step 1 ----------------
    line("STEP 1  Your three functions, on round 1")
    w0 = [1.0 / N] * N
    p1 = predict(RULES[0])
    e1 = weighted_error(w0, p1, Y)
    print("  C1 misses x = 0.1, 0.2, 0.3 -- three rows, each weighing 0.1")
    print("  your weighted_error  = %.4f   (should be 0.3000)" % e1)
    assert abs(e1 - 0.3) < 1e-9, "TODO 1 is wrong"
    a1 = alpha_of(e1)
    print("  your alpha           = %.4f   (should be 0.4236)" % a1)
    assert abs(a1 - 0.4236489) < 1e-6, "TODO 2 is wrong"
    w1 = reweight(w0, p1, Y, a1)
    print("  your new weights     = %s" % " ".join("%.4f" % v for v in w1))
    print("  they should be 1/6 = %.4f on the three missed rows," % (1 / 6))
    print("                 1/14 = %.4f on the other seven." % (1 / 14))
    assert abs(sum(w1) - 1.0) < 1e-9, "TODO 3: weights must sum to 1"
    assert abs(w1[0] - 1 / 6) < 1e-9 and abs(w1[3] - 1 / 14) < 1e-9, "TODO 3 is wrong"
    print("  all three correct.")

    # ---------------- step 2 ----------------
    line("STEP 2  The invariant: where does the weight land?")
    print("  Add up the new weights on the rows round 1 got WRONG:")
    missed = [j for j in range(N) if p1[j] != Y[j]]
    print("    %s = %.6f" % (" + ".join("%.4f" % w1[j] for j in missed),
                             sum(w1[j] for j in missed)))
    print()
    print("  Exactly one half. Not approximately -- exactly, and not by luck:")
    print("  the alpha formula is CHOSEN to make this happen. Section 4 of the")
    print("  companion proves it in four lines. It holds every round, for any")
    print("  eps, for any N.")
    print()
    print("  This is your free correctness check. If the weight on the missed")
    print("  rows is not 0.5, your alpha is wrong, which means your eps is wrong.")

    # ---------------- step 3 ----------------
    line("STEP 3  Three rounds of correct AdaBoost")
    A_true = run_adaboost(divide_by_n=False)
    print("  alphas: %s" % ", ".join("%.4f" % a for a in A_true))

    # ---------------- step 4 ----------------
    line("STEP 4  Does the committee actually beat its members?")
    acc, rule = best_single_stump()
    print("  best single stump on this data : %d/10  (x <= %.2f -> %+d / %+d)"
          % (acc, rule[0], rule[1], rule[2]))
    print("  the three-stump ensemble       : %d/10" % score(A_true))
    print()
    print("  %-7s %6s %9s %9s %9s %9s" % ("x", "y", "a1*C1", "a2*C2", "a3*C3", "sum"))
    print("  " + "-" * 54)
    for x, y in zip(X, Y):
        parts = [A_true[i] * (RULES[i][1] if x <= RULES[i][0] else RULES[i][2])
                 for i in range(3)]
        s = sum(parts)
        print("  %-7.1f %+6d %9.4f %9.4f %9.4f %9.4f  %s"
              % (x, y, parts[0], parts[1], parts[2], s,
                 "ok" if (s > 0) == (y > 0) else "WRONG"))
    print()
    print("  Look at the last three rows. The ensemble gets them right by")
    print("  %.4f -- C3 votes against them at %.4f and it takes BOTH other"
          % (abs(ensemble(A_true, 0.9)), A_true[2]))
    print("  classifiers together (%.4f) to just barely outvote it."
          % (A_true[0] + A_true[1]))

    # ---------------- step 5 ----------------
    line("STEP 5  Now reproduce the lecture's slides")
    print("  The deck writes eps with an extra 1/N in front:")
    print()
    print("      eps = (1/N) * SUM_j w[j] * 1[wrong]")
    print()
    print("  The weights already sum to 1, so that divides the error rate by N")
    print("  a SECOND time. Here is what the deck's own arithmetic produces:")
    print()
    A_deck = run_adaboost(divide_by_n=True)
    print("  alphas: %s" % ", ".join("%.4f" % a for a in A_deck))
    print()
    print("  The deck prints 1.7380, 2.7784, 4.1195 -- so this reproduces its")
    print("  slides exactly. The deck is internally consistent. It is the")
    print("  convention itself that is wrong.")
    print()
    print("  And look at the 'weight now on the missed rows' lines above:")
    print("  0.93, 0.91, 0.91 instead of 0.50. The invariant is broken, which")
    print("  is precisely the symptom you would use to catch this.")

    # ---------------- step 6 ----------------
    line("STEP 6  Why nobody notices")
    print("  %-10s %12s %12s" % ("", "correct", "deck"))
    print("  " + "-" * 36)
    for x in (0.65, 0.15, 0.45, 0.95):
        print("  %-10s %12s %12s"
              % ("x = %.2f" % x,
                 "%+d" % (1 if ensemble(A_true, x) > 0 else -1),
                 "%+d" % (1 if ensemble(A_deck, x) > 0 else -1)))
    print()
    print("  training accuracy: correct %d/10, deck %d/10"
          % (score(A_true), score(A_deck)))
    print()
    print("  Every answer agrees. Only the SIGN of the weighted sum matters,")
    print("  and scaling all the alphas up by roughly the same factor does not")
    print("  change a sign. The example works perfectly and the formula is")
    print("  still wrong.")

    # ---------------- step 7 ----------------
    line("STEP 7  EXPERIMENT -- what does alpha do at the extremes?")
    print("  %-10s %10s %14s" % ("eps", "alpha", "e^alpha"))
    print("  " + "-" * 36)
    for e in (0.001, 0.05, 0.2, 0.35, 0.49, 0.5, 0.51, 0.7, 0.95):
        a = alpha_of(e)
        print("  %-10.3f %10.4f %14.4f" % (e, a, math.exp(a)))
    print()
    print("  Three things to notice:")
    print("   - at eps = 0.5 the vote is exactly 0.0000. A coin gets no say.")
    print("   - above 0.5 the vote goes NEGATIVE: the ensemble believes the")
    print("     opposite of whatever that classifier says. Which is correct")
    print("     behaviour for a reliably wrong source.")
    print("   - as eps -> 0 the vote runs away to infinity. A single perfect")
    print("     classifier would drown out everyone else -- which is why a")
    print("     round that achieves eps = 0 has to be special-cased in real")
    print("     implementations.")

    # ---------------- step 8 ----------------
    line("STEP 8  EXPERIMENT -- boosting chases noise")
    print("  Flip the label at x = 0.5 to +1, so it now contradicts its")
    print("  neighbours. This is a mislabelled row -- the kind of thing that")
    print("  exists in every real dataset. Run 30 rounds, refitting the best")
    print("  stump each time, and watch where the weight goes.")
    print()
    Yn = list(Y); Yn[4] = 1
    KS = [0.05] + [round((X[i] + X[i + 1]) / 2, 3) for i in range(N - 1)] + [1.05]

    def greedy_rounds(labels, rounds):
        """Refit the lowest-weighted-error stump each round; return the
        weight vector after every round."""
        w = [1.0 / N] * N
        hist = []
        for _ in range(rounds):
            best = (2.0, None)
            for k in KS:
                for lc in (1, -1):
                    for rc in (1, -1):
                        e = weighted_error(w, predict((k, lc, rc)), labels)
                        if e < best[0]:
                            best = (e, (k, lc, rc))
            e, rule = best
            e = min(max(e, 1e-10), 1 - 1e-10)
            w = reweight(w, predict(rule), labels, alpha_of(e))
            hist.append(list(w))
        return hist

    R = 30
    noisy = greedy_rounds(Yn, R)
    clean = greedy_rounds(Y, R)

    print("  first ten rounds:")
    print("  %-7s %12s %12s %12s" % ("round", "w[x=0.5]", "max other", "heaviest?"))
    print("  " + "-" * 46)
    for r in range(10):
        w = noisy[r]
        mo = max(w[j] for j in range(N) if j != 4)
        print("  %-7d %12.4f %12.4f %12s"
              % (r + 1, w[4], mo, "yes" if w[4] >= mo else ""))
    print()
    print("  It does NOT climb steadily -- it oscillates. Each time the bad")
    print("  row gets heavy, the next stump is chosen to get it right, which")
    print("  immediately makes it light again. Then it is wrong once more.")
    print("  Boosting never resolves it; it gets stuck in a tug-of-war.")
    print()

    avg_bad = sum(h[4] for h in noisy) / R
    avg_others = sum(sum(h[j] for j in range(N) if j != 4) / (N - 1)
                     for h in noisy) / R
    avg_same_clean = sum(h[4] for h in clean) / R
    heaviest = sum(1 for h in noisy if h[4] == max(h))
    print("  averaged over all %d rounds:" % R)
    print("    the flipped row                      : %.4f   (%.1fx the uniform %.1f)"
          % (avg_bad, avg_bad / (1.0 / N), 1.0 / N))
    print("    the other nine rows                  : %.4f" % avg_others)
    print("    the SAME row with its true label     : %.4f   (%.1fx uniform)"
          % (avg_same_clean, avg_same_clean / (1.0 / N)))
    print()
    print("    so one flipped label makes that row %.1fx heavier than it"
          % (avg_bad / avg_same_clean))
    print("    would otherwise be, and it is the single heaviest row in")
    print("    %d of %d rounds (%.0f%%) where chance would give %.0f%%."
          % (heaviest, R, 100.0 * heaviest / R, 100.0 / N))
    print()
    print("  A fifth of the ensemble's attention, permanently, on one row")
    print("  that is simply wrong in the data. Bagging has no mechanism that")
    print("  can do this -- a bad row is just one row in each bootstrap")
    print("  sample, and the other members never hear about it.")
    print()

    print()
    print("  But try flipping a DIFFERENT row and the story changes:")
    print()
    print("  %-8s %12s %12s %10s  %s" % ("flip x", "its weight", "clean self", "ratio", "verdict"))
    print("  " + "-" * 62)
    heavy, lightr = [], []
    for q in range(N):
        Yq = list(Y); Yq[q] = -Yq[q]
        hq = greedy_rounds(Yq, R)
        aq = sum(h[q] for h in hq) / R
        cq = sum(h[q] for h in clean) / R
        r = aq / cq
        v = "HEAVIER" if r > 1.3 else ("lighter" if r < 0.95 else "no change")
        if r > 1.3: heavy.append(X[q])
        if r < 0.95: lightr.append(X[q])
        print("  %-8.1f %12.4f %12.4f %9.2fx  %s" % (X[q], aq, cq, r, v))
    print()
    print("  heavier: %s" % ", ".join("%.1f" % v for v in heavy))
    print("  lighter: %s" % ", ".join("%.1f" % v for v in lightr))
    print()
    print("  Look at which is which. The data is three blocks:")
    print("     + + +   - - - -   + + +")
    print("    .1 .2 .3  .4 ... .7  .8 .9 1.0")
    print()
    print("  The rows that get HEAVY are the ones in the MIDDLE of a block")
    print("  (0.2, 0.5, 0.6, 0.9). The rows that get LIGHTER are the ones at")
    print("  a block EDGE (0.1, 0.3, 0.8, 1.0) -- flipping those just moves a")
    print("  boundary, and a stump can sit on the new boundary perfectly well.")
    print()
    print("  So 'boosting chases noise' is sharper than it sounds:")
    print("  BOOSTING CHASES WHATEVER IT CANNOT FIT. A mislabelled row that")
    print("  happens to be fittable costs nothing at all. One that is not")
    print("  costs a large and permanent share of the ensemble. And you")
    print("  cannot tell which kind you have by looking at the labels.")
    print("  THIS is the practical reason to prefer bagging on noisy labels.")

    line("DONE")
    print("  You implemented AdaBoost's three formulas, proved the half-weight")
    print("  invariant numerically, reproduced the lecture's slides exactly,")
    print("  found the extra 1/N that makes them wrong, saw why the error is")
    print("  invisible in the final answer, and watched boosting chase a bad")
    print("  label. Now read Section 7 of the companion.")
