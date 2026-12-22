"""
M15 lab -- Model Selection and Cross-Validation.  SOLUTION.

The three TODOs filled in. Run it and read what it prints.

    python3 lab.py

You will reproduce the deck's 5% from pure noise, measure the squeeze that
slide 52 describes, and watch cross-validation escape it.
"""
import numpy as np

RNG = np.random.default_rng(20261221)

# A regression problem whose right answer we know: the data really is cubic,
# so degree 3 is correct and anything higher is overfitting.
TRUE_DEGREE = 3
DEGREES = list(range(1, 11))


def make(n, seed):
    r = np.random.default_rng(seed)
    x = r.uniform(-3, 3, n)
    y = 0.6*x**3 - 2.0*x + 1.5 + r.normal(0, 4.0, n)
    return x, y


def mse(coef, x, y):
    return float(np.mean((np.polyval(coef, x) - y)**2))


# A large fresh sample that stands in for "the real world".
X_WORLD, Y_WORLD = make(20000, 999)


# ---------------------------------------------------------------- TODO 1
def best_of_n(n_candidates, n_test, true_error=0.10):
    """The winner's curse, in four lines.

    Imagine `n_candidates` models that are ALL equally good: every one has a
    true error rate of `true_error`. Measure each on the same test set of
    `n_test` rows and return the LOWEST measured error.

    A model with true error p, measured on n rows, gets a binomial number of
    mistakes:  RNG.binomial(n_test, true_error)  gives the mistake count for
    ONE model; pass n_candidates as the `size` argument to get one count per
    model in a single call.

    Return the smallest measured ERROR RATE (mistakes / n_test).
    """
    rates = RNG.binomial(n_test, true_error, n_candidates) / n_test
    return float(rates.min())


# ---------------------------------------------------------------- TODO 2
def holdout_pick(x, y, n_val, rng):
    """Holdout model selection.

    1. Shuffle the indices (rng.permutation(len(x))).
    2. The first n_val are the validation set, the rest are the training set.
    3. For each degree in DEGREES: fit on the TRAINING rows with np.polyfit,
       score with mse() on the VALIDATION rows.
    4. Return the degree with the lowest validation error.

    Note what is NOT here: no peeking at X_WORLD. That is the whole point.
    """
    idx = rng.permutation(len(x))
    vi, ti = idx[:n_val], idx[n_val:]
    best = None; best_d = None
    for d in DEGREES:
        coef = np.polyfit(x[ti], y[ti], d)
        e = mse(coef, x[vi], y[vi])
        if best is None or e < best:
            best, best_d = e, d
    return best_d


# ---------------------------------------------------------------- TODO 3
def kfold_pick(x, y, k, rng):
    """K-fold cross-validated model selection.

    1. Shuffle the indices, then split them into k folds
       (np.array_split(idx, k) does exactly this).
    2. For each degree: for each fold, train on the OTHER k-1 folds
       (np.setdiff1d(idx, fold)) and score on this fold. Average the k scores.
    3. Return the degree with the lowest AVERAGE score.

    Every row is validated once and trained on k-1 times.
    """
    idx = rng.permutation(len(x))
    folds = np.array_split(idx, k)
    best = None; best_d = None
    for d in DEGREES:
        scores = []
        for f in folds:
            tr = np.setdiff1d(idx, f)
            scores.append(mse(np.polyfit(x[tr], y[tr], d), x[f], y[f]))
        e = float(np.mean(scores))
        if best is None or e < best:
            best, best_d = e, d
    return best_d


# ====================================================================
#  Everything below is written for you.
# ====================================================================

def banner(t):
    print("\n" + "=" * 70); print(t); print("=" * 70)


def step1():
    banner("STEP 1  --  where the deck's 5% actually came from")
    print("""  Slide 49: train 100 models with 100 hyperparameter values, keep the
  one with the lowest error on the test set -- 5% -- and ship it. In
  production it is worse.

  Here is the same experiment with models that are ALL EQUALLY GOOD.
  Every candidate has a true error rate of exactly 10%. There is nothing
  to choose between them.\n""")
    print("   candidates    best measured error    apparent improvement")
    for N in (1, 5, 20, 100, 1000):
        vals = [best_of_n(N, 200) for _ in range(3000)]
        m = float(np.mean(vals))
        print("   %8d          %7.4f              %s"
              % (N, m, "--" if N == 1 else "%.1f points" % (100*(0.10-m))))
    print("""
  Read the N=100 row again. A hundred models of IDENTICAL true quality,
  and the best of them measures about 5%.

  That is the deck's 5%, reproduced from nothing but noise. The model did
  not improve -- the SEARCH got luckier, and the luck was written down as
  performance. In production there is a fresh roll of the dice.""")


def step2():
    banner("STEP 2  --  a bigger test set does not remove it, only shrinks it")
    print("   test rows      N=10      N=100     N=1000")
    for n in (100, 200, 1000, 5000, 20000):
        row = [float(np.mean([best_of_n(N, n) for _ in range(1500)]))
               for N in (10, 100, 1000)]
        print("   %8d    %7.4f   %7.4f   %7.4f" % (n, *row))
    print("""
  The optimism falls as the test set grows and rises as you try more
  things. Both halves matter: the problem is not 'small data', it is the
  RATIO of how much you searched to how much you measured on.

  This is why the rule is not 'use a big test set'. It is: don't select
  on the set you report.""")


def step3():
    banner("STEP 3  --  the squeeze of slide 52, measured")
    print("""  120 rows. Hold out v for validation, fit degrees 1-10 on the rest,
  pick the best, retrain THAT degree on all 120 (slide 50, step 3), then
  score on 20,000 fresh rows. The right answer is degree 3.\n""")
    print("  (200 repetitions per row, so the percentages carry a couple of")
    print("   points of sampling noise -- expect them to wobble, and to differ")
    print("   slightly from the companion's tables, which used more reps.)\n")
    print("     v    trains on    picks d=3    final MSE")
    for v in (12, 24, 48, 60, 84, 102):
        hits = 0; errs = []
        for rep in range(200):
            x, y = make(120, rep)
            d = holdout_pick(x, y, v, RNG)
            hits += (d == TRUE_DEGREE)
            errs.append(mse(np.polyfit(x, y, d), X_WORLD, Y_WORLD))
        print("   %4d    %8d      %6.1f%%     %8.2f"
              % (v, 120-v, 100*hits/200, np.mean(errs)))
    print("""
  The trend is clear even though individual rows wobble: a tiny
  validation set picks the wrong degree, and a huge one picks well but
  leaves almost nothing to train on. Both ends are bad -- exactly the
  squeeze the slide describes.""")


def step4():
    banner("STEP 4  --  why the final error barely moved: step 3 is doing it")
    print("""  Same experiment, but compare retraining on all 120 against keeping
  the model that was fitted on the reduced training set.\n""")
    print("     v    retrained on all    kept reduced-set    cost of skipping")
    for v in (12, 36, 60, 84, 102):
        a = []; b = []
        for rep in range(200):
            x, y = make(120, rep)
            idx = RNG.permutation(120); vi, ti = idx[:v], idx[v:]
            best = None; bd = None; bc = None
            for d in DEGREES:
                c = np.polyfit(x[ti], y[ti], d)
                e = mse(c, x[vi], y[vi])
                if best is None or e < best:
                    best, bd, bc = e, d, c
            a.append(mse(np.polyfit(x, y, bd), X_WORLD, Y_WORLD))
            b.append(mse(bc, X_WORLD, Y_WORLD))
        print("   %4d        %9.2f           %9.2f          %+8.2f"
              % (v, np.mean(a), np.mean(b), np.mean(b)-np.mean(a)))
    print("""
  THAT is why step 3 is in the deck's list and not a footnote. Retraining
  on everything at the end refunds most of the cost of a large validation
  set. Skip it and the squeeze bites in full.

  Practical consequence: because the cost is refundable, you are much
  freer to make the validation set big enough to actually choose well.""")


def step5():
    banner("STEP 5  --  cross-validation escapes the trade-off")
    print("""  Same 120 rows, same ten candidate degrees. The only change is how
  the validation estimate is formed.\n""")
    print("     method                picks d=3     final MSE")
    rows = [("holdout, v=24", lambda x, y: holdout_pick(x, y, 24, RNG))]
    for k in (5, 10, 120):
        name = "LOOCV (k=n=120)" if k == 120 else "%d-fold CV" % k
        rows.append((name, (lambda kk: (lambda x, y: kfold_pick(x, y, kk, RNG)))(k)))
    for name, fn in rows:
        hits = 0; errs = []
        reps = 120 if "LOOCV" in name else 200
        for rep in range(reps):
            x, y = make(120, rep)
            d = fn(x, y)
            hits += (d == TRUE_DEGREE)
            errs.append(mse(np.polyfit(x, y, d), X_WORLD, Y_WORLD))
        print("     %-20s   %6.1f%%     %8.2f"
              % (name, 100*hits/reps, np.mean(errs)))
    print("""
  Cross-validation roughly DOUBLES the chance of choosing correctly, from
  the same data, with no extra labels.

  And notice what it is not: it is not a compromise between the two bad
  ends of step 3. Every row is used for training AND for validation, just
  never at the same time. It escapes the trade-off rather than balancing it.

  The returns flatten, though: 5-fold -> 10-fold -> LOOCV costs 5x, 10x
  and 120x the compute for steadily smaller gains. That is why 5 or 10
  is the usual answer.""")


def step6():
    banner("STEP 6  --  stratify, or measure nothing at all")
    r = np.random.default_rng(5)
    n, pos, k = 200, 20, 10
    y = np.array([1]*pos + [0]*(n-pos))
    print("  200 rows, 20 positives (10%), 10 folds of 20.")
    print("  Every fold SHOULD contain 2 positives.\n")
    for name, strat in (("plain 10-fold", False), ("stratified 10-fold", True)):
        counts = []
        for _ in range(2000):
            if strat:
                ip = r.permutation(np.where(y == 1)[0])
                ineg = r.permutation(np.where(y == 0)[0])
                folds = [np.concatenate([a, b]) for a, b in
                         zip(np.array_split(ip, k), np.array_split(ineg, k))]
            else:
                folds = np.array_split(r.permutation(n), k)
            counts.extend(int(y[f].sum()) for f in folds)
        c = np.array(counts)
        print("  %-20s  range %d-%d   sd %.3f   folds with NO positives: %.2f%%"
              % (name, c.min(), c.max(), c.std(), 100*(c == 0).mean()))
    print("""
  More than one plain fold in ten contains no positive example at all.
  On such a fold recall is undefined -- zero true positives out of zero
  actual positives. Most libraries hand back a 0 and a warning nobody
  reads, that 0 enters the average with full weight, and your
  cross-validated recall is quietly wrong.

  Stratifying costs nothing and removes the failure mode completely. On
  imbalanced data it is not a refinement, it is a requirement.""")


if __name__ == "__main__":
    step1(); step2(); step3(); step4(); step5(); step6()
    print("\n" + "=" * 70)
    print("Done. Four units asked you to choose k, a metric, a scaling, an")
    print("encoding, a bandwidth and a learning rate. This is the one")
    print("mechanism that answers all of them: hold data back, try the")
    print("options, and let unseen data decide.")
    print("=" * 70)
