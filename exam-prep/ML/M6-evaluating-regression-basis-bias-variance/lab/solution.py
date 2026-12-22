"""
ML M6 LAB -- SOLUTION. Scoring a model, and catching it cheating.

Today you build the scoreboard, and then watch a model achieve a PERFECT
score on it while being the worst model you have.

By the end you will have:

  * written R-squared and adjusted R-squared from the definition;
  * reproduced the lecture's four-cars-three-degrees table exactly;
  * watched R-squared rise when you add a column of PURE RANDOM NUMBERS;
  * measured the U-curve, and found the true model complexity with it;
  * measured how much more data is worth.

This is the worked version. Try lab.py first.

    python3 solution.py
"""

import random

# the deck's four cars: (mileage kmpl, price crore)
CARS   = [(9.80, 10.48), (9.12, 1.75), (9.50, 6.95), (10.00, 2.51)]
# the deck's two unseen cars
UNSEEN = [(7.50, 9.25), (10.00, 6.50)]


# ----------------------------------------------------------------------
# given: a least-squares solver. Nothing to do here.
# ----------------------------------------------------------------------
def solve(A, b):
    """Solve the normal equations (A'A)w = A'b by Gaussian elimination."""
    n, k = len(A), len(A[0])
    M = [[sum(A[i][r] * A[i][c] for i in range(n)) for c in range(k)]
         + [sum(A[i][r] * b[i] for i in range(n))] for r in range(k)]
    for c in range(k):
        p = max(range(c, k), key=lambda r: abs(M[r][c]))
        M[c], M[p] = M[p], M[c]
        if abs(M[c][c]) < 1e-14:
            M[c][c] = 1e-14                      # singular: nudge it
        for r in range(k):
            if r != c:
                f = M[r][c] / M[c][c]
                M[r] = [u - f * v for u, v in zip(M[r], M[c])]
    return [M[i][k] / M[i][i] for i in range(k)]


def fit(A, y):
    """Least-squares fit; returns a function that predicts from a design row."""
    w = solve(A, y)
    return w, (lambda row: sum(wj * xj for wj, xj in zip(w, row)))


# ======================================================================
# TODO 1 -- the design matrix for a polynomial of the given degree
# ----------------------------------------------------------------------
# One ROW per example. The row for x should be
#
#       [ 1, (x-c), (x-c)^2, ..., (x-c)^degree ]
#
# The 1 is the intercept column (M4's leading column of ones).
#
# WHY SUBTRACT c: with mileages near 10, x^3 is near 1000 and the normal
# equations become badly conditioned. Centring on c fixes that without
# changing the fitted curve at all -- it is the same model, re-parameterised.
# c is passed in for you.
# ======================================================================
def design(xs, degree, c):
    return [[(x - c) ** j for j in range(degree + 1)] for x in xs]


# ======================================================================
# TODO 2 -- R-squared
# ----------------------------------------------------------------------
#       SS_tot = SUM (y_i - ybar)^2      how much y varies at all
#       SS_res = SUM (y_i - pred_i)^2    what the model failed to explain
#       R2     = 1 - SS_res / SS_tot
#
# Use the mean of THIS y list for ybar.
# Return 0.0 if SS_tot is 0 (every y identical -- nothing to explain).
# ======================================================================
def r2(y, pred):
    ybar = sum(y) / len(y)
    ss_tot = sum((yi - ybar) ** 2 for yi in y)
    ss_res = sum((yi - pi) ** 2 for yi, pi in zip(y, pred))
    return 0.0 if ss_tot == 0 else 1.0 - ss_res / ss_tot


# ======================================================================
# TODO 3 -- adjusted R-squared
# ----------------------------------------------------------------------
#       R2_adj = 1 - (1 - R2) * (n - 1) / (n - k - 1)
#
# n = number of examples, k = number of FEATURES (not counting the
# intercept). Return float('nan') when n - k - 1 <= 0, because with that
# many features the quantity is not defined.
# ======================================================================
def adj_r2(r2_value, n, k):
    if n - k - 1 <= 0:
        return float("nan")
    return 1.0 - (1.0 - r2_value) * (n - 1) / (n - k - 1)


# ----------------------------------------------------------------------
# given: helpers
# ----------------------------------------------------------------------
def sse(y, pred):
    return sum((yi - pi) ** 2 for yi, pi in zip(y, pred))


def poly(train, degree):
    """Fit a polynomial of the given degree; return a predict() for raw x."""
    xs = [p[0] for p in train]
    ys = [p[1] for p in train]
    c = sum(xs) / len(xs)
    w, f = fit(design(xs, degree, c), ys)
    return lambda x: f([(x - c) ** j for j in range(degree + 1)])


def bar(v, lo, hi, width=30):
    if hi <= lo:
        return ""
    k = int(round((v - lo) / (hi - lo) * width))
    return "#" * max(0, min(width, k))


def main():
    ok = lambda c: "ok " if c else "NO "
    X = [p[0] for p in CARS]
    Y = [p[1] for p in CARS]

    # ---------------- step 1: the scoreboard --------------------------
    print("=" * 66)
    print("STEP 1 -- score the best straight line through the four cars")
    print("=" * 66)
    p1 = poly(CARS, 1)
    pred = [p1(x) for x in X]
    ybar = sum(Y) / len(Y)
    print(f"  mean price  ybar = {ybar:.4f}")
    print()
    print("   mileage    price    predicted    y-ybar     y-pred")
    for x, y, p in zip(X, Y, pred):
        print(f"   {x:7.2f}  {y:7.2f}  {p:10.3f}  {y-ybar:+9.3f}  {y-p:+9.3f}")
    sst = sum((y - ybar) ** 2 for y in Y)
    ssr = sse(Y, pred)
    print()
    print(f"   SS_tot = {sst:.4f}      SS_res = {ssr:.4f}")
    print(f"   R2     = 1 - {ssr:.4f}/{sst:.4f} = {r2(Y, pred):.4f}")
    print()
    print(f"  {ok(abs(sst-49.8815) < 0.01)}SS_tot matches the lecture's 49.88")
    print(f"  {ok(abs(r2(Y, pred)-0.0966) < 0.002)}R2 matches the lecture's 0.097")
    print()
    print("  READ IT: the best possible straight line explains under a TENTH")
    print("  of why these four prices differ. That is not a failure of least")
    print("  squares -- no line does better. It is a fact about the data:")
    print("  mileage barely predicts price here. Go and find another feature.")

    # ---------------- step 2: the demonstration -----------------------
    print()
    print("=" * 66)
    print("STEP 2 -- now fit a parabola, then a cubic")
    print("=" * 66)
    print("   degree      train SSE    train R2     UNSEEN SSE")
    rows = []
    for d in (1, 2, 3):
        f = poly(CARS, d)
        tr = sse(Y, [f(x) for x in X])
        r = r2(Y, [f(x) for x in X])
        un = sse([p[1] for p in UNSEEN], [f(p[0]) for p in UNSEEN])
        rows.append((d, tr, r, un))
        print(f"     {d}      {tr:11.4f}  {r:10.4f}  {un:15,.0f}")
    print()
    print(f"  {ok(rows[2][1] < 1e-6)}the cubic's training SSE is {rows[2][1]:.2e} -- EXACTLY zero")
    print(f"  {ok(abs(rows[2][2]-1.0) < 1e-6)}the cubic's training R2 is {rows[2][2]:.6f} -- a PERFECT score")
    print(f"  {ok(rows[2][3] > 1000*rows[0][3])}and on unseen data it is {rows[2][3]/rows[0][3]:,.0f}x worse than the line")
    print()
    print("  WHY THE CUBIC SCORES 1.000: it has four parameters and there are")
    print("  four data points. Four equations, four unknowns -- the system has")
    print("  an exact solution, so the curve is FORCED through every point.")
    print("  The zero is arithmetic, not insight.")
    print()
    print("  WHAT IT ACTUALLY LEARNED: not the relationship between mileage and")
    print("  price. It learned THESE FOUR CARS, including whatever accidents of")
    print("  history set their individual prices.")
    print()
    print("  >>> A model that fits the training data perfectly has not learned")
    print("      the pattern. It has MEMORISED the data, and the two are")
    print("      opposites. This is the single most important sentence in the")
    print("      unit, and this table is the proof.")

    # ---------------- step 3: R2 rewards nonsense ---------------------
    print()
    print("=" * 66)
    print("STEP 3 -- watch R2 reward a column of pure random numbers")
    print("=" * 66)
    print("  A bigger, honest dataset: 25 cars where price really does depend")
    print("  on mileage. Then we add junk features, one at a time, and watch.")
    print()
    rng = random.Random(20260517)
    n = 25
    bx = [rng.uniform(8.0, 18.0) for _ in range(n)]
    by = [42.0 - 2.1 * x + rng.gauss(0, 1.6) for x in bx]
    print("   extra junk       R2        adjusted R2    verdict")
    cols = [[1.0] * n, bx[:]]
    prev_adj = None
    for j in range(0, 9):
        if j:
            cols.append([rng.gauss(0, 1) for _ in range(n)])
        A = [[c[i] for c in cols] for i in range(n)]
        _, f = fit(A, by)
        pr = [f(r) for r in A]
        rr = r2(by, pr)
        k = len(cols) - 1
        aa = adj_r2(rr, n, k)
        if prev_adj is None:
            verdict = "(baseline)"
        elif aa > prev_adj:
            verdict = "adj went UP"
        else:
            verdict = "adj went DOWN  <-- honest"
        print(f"   {j:^12}  {rr:8.5f}     {aa:8.5f}     {verdict}")
        prev_adj = aa
    print()
    print("  Every one of those extra columns is GAUSSIAN NOISE. It has nothing")
    print("  to do with price. And plain R2 went UP every single time.")
    print()
    print("  >>> R2 CAN NEVER DECREASE WHEN YOU ADD A FEATURE. In the worst")
    print("      case the model gives the useless column a weight of zero and")
    print("      R2 stays put; usually it finds some accidental correlation")
    print("      and R2 creeps up. So R2 ALWAYS PREFERS THE BIGGER MODEL, and")
    print("      cannot be used to choose between models of different sizes.")
    print()
    print("  Adjusted R2 charges rent for each feature, so it can fall -- and")
    print("  above, it mostly does. That is the number to compare on.")

    # ---------------- step 4: the U-curve -----------------------------
    print()
    print("=" * 66)
    print("STEP 4 -- find the true complexity with the U-curve")
    print("=" * 66)
    print("  A quadratic truth, hidden under noise. We do not tell the")
    print("  procedure the degree -- we make it find out.")
    print()
    rng = random.Random(4242)
    truth = lambda x: 1.4 - 2.2 * x + 2.4 * x * x
    SIG, NTRAIN, REPS = 0.10, 16, 120
    tr_avg, te_avg = {}, {}
    for d in range(1, 10):
        ta = te = 0.0
        for _ in range(REPS):
            xs = sorted(rng.uniform(0, 1) for _ in range(NTRAIN))
            ys = [truth(x) + rng.gauss(0, SIG) for x in xs]
            f = poly(list(zip(xs, ys)), d)
            ta += sse(ys, [f(x) for x in xs]) / NTRAIN
            tx = [rng.uniform(0, 1) for _ in range(120)]
            ty = [truth(x) + rng.gauss(0, SIG) for x in tx]
            te += sse(ty, [f(x) for x in tx]) / 120
        tr_avg[d], te_avg[d] = ta / REPS, te / REPS
    import math
    lo = min(te_avg.values()); hi = max(te_avg.values())
    lg = lambda v: math.log10(v)
    print("   degree   train MSE      test MSE    (bar is log-scaled)")
    for d in sorted(te_avg):
        mark = "  <-- lowest" if te_avg[d] == lo else ""
        print(f"     {d}    {tr_avg[d]:10.5f}  {te_avg[d]:12.4f}"
              f"  {bar(lg(te_avg[d]), lg(lo), lg(hi))}{mark}")
    best = min(te_avg, key=te_avg.get)
    print()
    print(f"  {ok(best == 2)}the test error bottoms out at degree {best}")
    print("      -- and the function that made the data was a QUADRATIC.")
    print("      The U-curve found the truth without being told it.")
    print()
    print(f"  the noise floor is sigma^2 = {SIG**2:.4f}")
    print(f"  the best model reaches     = {lo:.4f}")
    print("  No model of any kind gets below the noise floor. Chasing an error")
    print("  lower than that is not ambition -- it is overfitting with extra")
    print("  steps, and the right-hand side of this table is what it costs.")
    print()
    print("  NOTICE THE ASYMMETRY. One degree too simple costs you a factor of")
    print(f"  {te_avg[1]/lo:.1f}. A few degrees too complex costs you a factor of")
    print(f"  {te_avg[max(te_avg)]/lo:,.0f}. WHEN YOU ARE UNSURE, ERR SIMPLE.")

    # ---------------- step 5: more data -------------------------------
    print()
    print("=" * 66)
    print("STEP 5 -- the same model, more data")
    print("=" * 66)
    print("  Degree 9 every time. Only the number of training points changes.")
    print()
    rng = random.Random(77)
    print("   training points    typical test MSE")
    results = {}
    for n in (12, 40, 300):
        acc = []
        for _ in range(60):
            xs = sorted(rng.uniform(0, 1) for _ in range(n))
            ys = [truth(x) + rng.gauss(0, 0.11) for x in xs]
            f = poly(list(zip(xs, ys)), 9)
            tx = [rng.uniform(0, 1) for _ in range(200)]
            ty = [truth(x) + rng.gauss(0, 0.11) for x in tx]
            acc.append(sse(ty, [f(x) for x in tx]) / 200)
        acc.sort()
        results[n] = acc[len(acc) // 2]      # median, so one bad draw cannot dominate
        print(f"       {n:>4}            {results[n]:12.4f}")
    print()
    print(f"  {ok(results[300] < results[40] < results[12])}more data, lower error -- the deck's way 1, measured")
    print()
    print("  A NOTE ON THAT FIRST NUMBER. Run this again with a different seed")
    print("  and the 12-point figure will move by a factor of two or more,")
    print("  while the 300-point one barely budges. The lecture's version of")
    print("  this table says about 170 where yours says something else -- and")
    print("  THAT INSTABILITY IS ITSELF THE POINT. An overfitted model's error")
    print("  depends violently on which particular sample it was trained on.")
    print("  That is the definition of high variance, and you are watching it")
    print("  rather than reading about it.")
    print()
    print("  THE SAME MODEL. We never simplified it. We never regularized it.")
    print("  We just gave it more evidence, and it stopped being able to")
    print("  invent explanations.")
    print()
    print("  Overfitting is a MISMATCH between how much freedom the model has")
    print("  and how much evidence constrains it. A degree-9 polynomial has ten")
    print("  parameters: give it twelve points and it is barely pinned down.")
    print("  Give it three hundred and the data outvotes it everywhere.")
    print()
    print("  So you can close the gap from EITHER side -- take freedom away")
    print("  from the model, or add evidence. Same fix, opposite ends.")
    print()
    print(f"  But look at the sizes. 12 -> 40 buys a factor of {results[12]/results[40]:,.0f}.")
    print(f"  40 -> 300 buys a factor of {results[40]/results[300]:.1f}. The first few examples do")
    print("  nearly all the work -- encouraging, and a warning against assuming")
    print("  that ten times the data means ten times the model.")


if __name__ == "__main__":
    main()
