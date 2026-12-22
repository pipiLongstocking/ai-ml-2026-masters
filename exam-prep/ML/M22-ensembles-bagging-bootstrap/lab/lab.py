"""
ML M22 -- Ensembles and Bagging
================================================================
Fill in the three TODOs, then run:      python3 lab.py
Stuck? solution.py has the answers. All three are short.

You will rebuild the deck's bagging example from scratch and then
find out which members of the committee actually matter.
"""
import math
import random
from collections import Counter

# ---------------------------------------------------------------- data
# Slide 25's one-dimensional dataset.
X = [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0]
Y = [1, 1, 1, -1, -1, -1, -1, 1, 1, 1]

# The ten bootstrap samples the deck drew (slides 26-27).
BAGS = [
 ([0.1,0.2,0.2,0.3,0.4,0.4,0.5,0.6,0.9,0.9],[1,1,1,1,-1,-1,-1,-1,1,1]),
 ([0.1,0.2,0.3,0.4,0.5,0.5,0.9,1.0,1.0,1.0],[1,1,1,-1,-1,-1,1,1,1,1]),
 ([0.1,0.2,0.3,0.4,0.4,0.5,0.7,0.7,0.8,0.9],[1,1,1,-1,-1,-1,-1,-1,1,1]),
 ([0.1,0.1,0.2,0.4,0.4,0.5,0.5,0.7,0.8,0.9],[1,1,1,-1,-1,-1,-1,-1,1,1]),
 ([0.1,0.1,0.2,0.5,0.6,0.6,0.6,1.0,1.0,1.0],[1,1,1,-1,-1,-1,-1,1,1,1]),
 ([0.2,0.4,0.5,0.6,0.7,0.7,0.7,0.8,0.9,1.0],[1,-1,-1,-1,-1,-1,-1,1,1,1]),
 ([0.1,0.4,0.4,0.6,0.7,0.8,0.9,0.9,0.9,1.0],[1,-1,-1,-1,-1,1,1,1,1,1]),
 ([0.1,0.2,0.5,0.5,0.5,0.7,0.7,0.8,0.9,1.0],[1,1,-1,-1,-1,-1,-1,1,1,1]),
 ([0.1,0.3,0.4,0.4,0.6,0.7,0.7,0.8,1.0,1.0],[1,1,-1,-1,-1,-1,-1,1,1,1]),
 ([0.1,0.1,0.1,0.1,0.3,0.3,0.8,0.8,0.9,0.9],[1,1,1,1,1,1,1,1,1,1]),
]

# What the deck says each round's stump turned out to be:
#   (split point, class on the left, class on the right)
DECK = [(0.35,1,-1), (0.70,1,1), (0.35,1,-1), (0.30,1,-1), (0.35,1,-1),
        (0.75,-1,1), (0.75,-1,1), (0.75,-1,1), (0.75,-1,1), (0.05,1,1)]


# ------------------------------------------------------------- TODO 1
def entropy(labels):
    """Binary entropy of a list of +1/-1 labels, in bits.

    An empty list has entropy 0. A pure list has entropy 0.
    A 50/50 list has entropy 1.
    """
    if not labels:
        return 0.0
    # TODO: for each class, p = count/total, and subtract p*log2(p).
    # Hint:  for v in Counter(labels).values(): p = v/len(labels) ...
    raise NotImplementedError("TODO 1")


# ------------------------------------------------------------- TODO 2
def weighted_entropy(xs, ys, k):
    """Entropy after splitting at k, weighted by how many rows land each side.

    Left side is x <= k, right side is x > k.
    """
    # TODO: build the two label lists, then return
    #       (len(L)*entropy(L) + len(R)*entropy(R)) / len(ys)
    raise NotImplementedError("TODO 2")


# ------------------------------------------------------------- TODO 3
def vote(rows, members=None):
    """Sum the +1/-1 predictions of the chosen members at each point.

    rows    -- a list of per-member prediction lists
    members -- indices to include; None means all of them

    Return (sums, predictions) where a prediction is +1 if the sum is
    positive, -1 if negative, and 0 for an exact tie.
    """
    idx = range(len(rows)) if members is None else members
    # TODO: sums[j] = total of rows[i][j] over i in idx
    #       pred[j] = 1 if sums[j] > 0 else (-1 if sums[j] < 0 else 0)
    raise NotImplementedError("TODO 3")


# ------------------------------------------------------ given to you
def candidates(xs):
    """Every threshold worth trying: midway between neighbouring values,
    plus one below everything and one above everything."""
    u = sorted(set(xs))
    out = [round(u[0] - 0.05, 4)]
    out += [round((a + b) / 2, 4) for a, b in zip(u, u[1:])]
    out.append(round(u[-1] + 0.05, 4))
    return out


def majority(labels, tie=1):
    if not labels:
        return tie
    c = Counter(labels)
    return tie if c[1] == c[-1] else (1 if c[1] > c[-1] else -1)


def best_stump(xs, ys):
    """The entropy-optimal stump for one bootstrap sample."""
    best = (float("inf"), None)
    for k in candidates(xs):
        h = weighted_entropy(xs, ys, k)
        if h < best[0] - 1e-12:
            L = [y for x, y in zip(xs, ys) if x <= k]
            R = [y for x, y in zip(xs, ys) if x > k]
            best = (h, (k, majority(L), majority(R)))
    return best


def predict(stump, xs):
    k, lc, rc = stump
    return [lc if x <= k else rc for x in xs]


def accuracy(pred):
    return sum(1 for p, y in zip(pred, Y) if p == y)


def bar(n, total=10, width=20):
    f = int(round(width * n / total))
    return "#" * f + "." * (width - f)


# ===================================================================
def main():
    line = "=" * 70

    print(line)
    print("STEP 1  How good can ONE stump possibly be?")
    print(line)
    best = (-1, None)
    for k in candidates(X):
        for lc in (1, -1):
            for rc in (1, -1):
                a = accuracy(predict((k, lc, rc), X))
                if a > best[0]:
                    best = (a, (k, lc, rc))
    print("  the data:   x  " + " ".join("%4.1f" % x for x in X))
    print("              y  " + " ".join("%4d" % y for y in Y))
    print()
    print("  searching every threshold and both label assignments...")
    print("  best single stump: %d/10 correct, at x <= %.2f" % (best[0], best[1][0]))
    print()
    print("  The labels are + + + - - - - + + +. One threshold cuts the line")
    print("  in one place, so a stump can only say 'positive left, negative")
    print("  right' or the reverse. Neither carves out a middle block.")
    print("  7/10 is the CEILING for every member of the ensemble.")
    print()

    print(line)
    print("STEP 2  Fit a stump to each bootstrap sample")
    print(line)
    print("  %-6s %-9s %-30s %s" % ("round", "split", "rule", "matches deck?"))
    print("  " + "-" * 66)
    stumps = []
    allmatch = True
    for i, (xs, ys) in enumerate(BAGS, 1):
        h, st = best_stump(xs, ys)
        stumps.append(st)
        k, lc, rc = st
        same = (abs(k - DECK[i-1][0]) < 1e-9 and lc == DECK[i-1][1]
                and rc == DECK[i-1][2])
        allmatch = allmatch and same
        rule = "x<=%.2f -> %+d,  x>%.2f -> %+d" % (k, lc, k, rc)
        print("  %-6d %-9.2f %-30s %s" % (i, k, rule, "yes" if same else "NO"))
    print()
    print("  every split matches the deck: %s" % allmatch)
    print("  Each split was chosen by minimising WEIGHTED ENTROPY. On this")
    print("  data that never contradicts error-counting -- but on rounds 2,")
    print("  5 and 10 several thresholds tie on error count and entropy is")
    print("  what breaks the tie. Round 2's 0.70 looks arbitrary until you")
    print("  compute it: 0.70 splits off a pure right side, which 0.35")
    print("  does not, and entropy rewards that.")
    print()

    print(line)
    print("STEP 3  What did we actually get?")
    print(line)
    rows = [predict(st, X) for st in stumps]
    print("  round |" + "".join("%6.1f" % x for x in X) + "  | acc")
    print("  " + "-" * 74)
    for i, r in enumerate(rows, 1):
        flag = "   <- one class everywhere" if len(set(r)) == 1 else ""
        print("  %5d |" % i + "".join("%6d" % v for v in r) +
              "  | %d/10%s" % (accuracy(r), flag))
    accs = [accuracy(r) for r in rows]
    print()
    print("  mean member accuracy: %.2f/10      best member: %d/10"
          % (sum(accs) / len(accs), max(accs)))
    deg = [i for i, r in enumerate(rows) if len(set(r)) == 1]
    print("  degenerate members (predict one class everywhere): rounds %s"
          % [i + 1 for i in deg])
    print()
    print("  The ten stumps are really only THREE distinct things: four split")
    print("  near 0.3, four split at 0.75, and two are degenerate.")
    print()

    print(line)
    print("STEP 4  Vote")
    print(line)
    sums, pred = vote(rows)
    print("  x      " + " ".join("%5.1f" % x for x in X))
    print("  sum    " + " ".join("%5d" % s for s in sums))
    print("  pred   " + " ".join("%5d" % p for p in pred))
    print("  truth  " + " ".join("%5d" % y for y in Y))
    print()
    print("  deck's sum row : 2 2 2 -6 -6 -6 -6 2 2 2")
    print("  ours           : %s" % " ".join(str(s) for s in sums))
    print("  match: %s" % (sums == [2, 2, 2, -6, -6, -6, -6, 2, 2, 2]))
    print()
    print("  ENSEMBLE: %d/10        best possible member: %d/10"
          % (accuracy(pred), best[0]))
    print()
    print("  No stump can represent this shape -- it is not in a stump's")
    print("  hypothesis space at all. A SUM of stumps can. Averaging weak")
    print("  models does not only cancel their noise; it enlarges what the")
    print("  model can express.")
    print()

    print(line)
    print("STEP 5  Prune the two worst members -- what could go wrong?")
    print(line)
    useful = [i for i in range(len(rows)) if i not in deg]
    s8, p8 = vote(rows, useful)
    print("  Rounds %s score only 6/10 each and predict one class" % [i+1 for i in deg])
    print("  everywhere. They look like the obvious ones to drop.")
    print()
    print("  %-26s %s" % ("all 10 members:", " ".join("%4d" % s for s in sums)))
    print("  %-26s %s" % ("", " ".join("%4d" % p for p in pred)))
    print("  %-26s accuracy %d/10" % ("", accuracy(pred)))
    print()
    print("  %-26s %s" % ("the 8 'useful' ones:", " ".join("%4d" % s for s in s8)))
    print("  %-26s %s" % ("", " ".join("%4d" % p for p in p8)))
    print("  %-26s accuracy %d/10,  ties %d"
          % ("", accuracy(p8), sum(1 for s in s8 if s == 0)))
    print()
    print("  Dropping the two weakest members turns six points into 4-4 ties.")
    print("  They were breaking the deadlock at both ends all along.")
    print()
    print("  LESSON: do not prune ensemble members by their own accuracy.")
    print("  A member's worth is what it adds that the others do not.")
    print()

    print(line)
    print("STEP 6  Why 0.5 is the magic number")
    print(line)

    def ens_err(n, e):
        return sum(math.comb(n, i) * e**i * (1-e)**(n-i)
                   for i in range(n//2 + 1, n + 1))

    print("  n independent members, each with error e. The vote is wrong when")
    print("  MORE THAN HALF are wrong -- a binomial tail.")
    print()
    print("  %8s %14s %10s   %s" % ("e", "ensemble(25)", "ratio", ""))
    print("  " + "-" * 56)
    for e in (0.1, 0.2, 0.3, 0.4, 0.45, 0.5, 0.55, 0.6, 0.7):
        E = ens_err(25, e)
        verdict = "better" if E < e - 1e-12 else ("same" if abs(E-e) < 1e-12 else "WORSE")
        print("  %8.2f %14.6f %10.3f   %s" % (e, E, E/e, verdict))
    lo, hi = 0.4, 0.6
    for _ in range(200):
        m = (lo + hi) / 2
        if ens_err(25, m) < m:
            lo = m
        else:
            hi = m
    print()
    print("  crossing located numerically: e = %.10f" % ((lo + hi) / 2))
    print("  At e = 0.5 each member is a coin and 25 coins are still a coin.")
    print("  Above it, voting AMPLIFIES the error instead of cancelling it.")
    print()
    print("  more members, at e = 0.35:")
    for n in (3, 5, 11, 25, 101):
        print("    n=%-4d  %s  %.6f" % (n, bar(100*ens_err(n, 0.35), 30, 24),
                                        ens_err(n, 0.35)))
    print()

    print(line)
    print("STEP 7  What independence is worth")
    print(line)

    def sim(n=25, e=0.35, rho=0.0, trials=120000, seed=11):
        rnd = random.Random(seed)
        wrong = 0
        for _ in range(trials):
            if rnd.random() < rho:          # all members make the SAME call
                if rnd.random() < e:
                    wrong += 1
            else:                            # they decide independently
                k = sum(1 for _ in range(n) if rnd.random() < e)
                if k > n / 2:
                    wrong += 1
        return wrong / trials

    print("  25 members, each with error 0.35. rho = how often they move")
    print("  together instead of deciding independently. 120000 trials each.")
    print()
    print("  %6s %12s %10s   %s" % ("rho", "ens error", "2 s.e.", "verdict"))
    print("  " + "-" * 58)
    for rho in (0.0, 0.25, 0.5, 0.75, 1.0):
        v = sim(rho=rho)
        se = 2 * math.sqrt(v * (1 - v) / 120000)
        if v + se < 0.35:
            verd = "better than its members"
        elif v - se > 0.35:
            verd = "WORSE"
        else:
            verd = "no gain -- 0.35 is inside the bar"
        print("  %6.2f %12.5f %10.5f   %s" % (rho, v, se, verd))
    print()
    print("  rho=0 reproduces the binomial value %.5f." % ens_err(25, 0.35))
    print("  rho=1 means the members are copies of each other, and a")
    print("  committee of identical twins is one person with extra steps.")
    print()

    print(line)
    print("STEP 8  What a bootstrap sample really is")
    print(line)
    rnd = random.Random(7)
    T = 60000
    tot = 0
    counts = [0] * 11
    for _ in range(T):
        s = [rnd.randrange(10) for _ in range(10)]
        d = len(set(s))
        tot += d
        counts[d] += 1
    print("  Draw 10 rows WITH replacement from 10 rows, %d times:" % T)
    print()
    print("  mean distinct original rows per bag: %.4f" % (tot / T))
    print("  theory, 10*(1 - 0.9^10)            : %.4f" % (10 * (1 - 0.9**10)))
    print()
    for d, c in enumerate(counts):
        if c:
            print("    %2d distinct  %s %6.2f%%" % (d, bar(100*c/T, 40, 22), 100*c/T))
    print()
    dup = sum(c for d, c in enumerate(counts) if d < 10) / T
    print("  bags that repeat at least one row: %.4f" % dup)
    print()
    print("  P(a given row misses a bag of size N) = (1 - 1/N)^N:")
    for n in (10, 100, 1000, 100000):
        print("    N=%-8d %.6f" % (n, (1 - 1/n)**n))
    print("    limit     %.6f   = 1/e" % (1 / math.e))
    print()
    print("  THIS is where slide 31's 'about 37% smaller' comes from.")
    print("  A bag is not a subset -- it is the same SIZE as the original,")
    print("  with repeats. The duplication is what makes two bags disagree,")
    print("  and the disagreement is what makes voting worth doing.")
    print()

    print(line)
    print("What you built")
    print(line)
    print("  * Entropy and the entropy-optimal split, from scratch.")
    print("  * The deck's ten bagged stumps, reproduced exactly.")
    print("  * A majority vote that is perfect on data where no single")
    print("    member can score above 7/10.")
    print("  * Proof that pruning the two 'worst' members breaks it.")
    print("  * The e < 0.5 condition, located numerically at exactly 0.5.")
    print("  * The cost of correlation, and the 1/e behind the 37%.")


if __name__ == "__main__":
    main()
