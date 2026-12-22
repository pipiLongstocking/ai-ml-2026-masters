"""
ML M7 lab -- SOLUTION. Regularization: ridge, lasso, and what lambda actually does.

Three TODOs. Fill each in, run the file, and read the output against the
companion. Everything here uses numpy only.

    python3 solution.py     <- this file, fully worked
    python3 lab.py          <- the version with the TODOs left open

What you will see, in order:
  1. the deck's own CHD exercise, worked three ways -- and why it explodes
  2. the same problem at a learning rate that works
  3. ridge versus lasso on eight features, four of which are noise
  4. the regularization path: watch coefficients switch off
  5. choosing lambda honestly, on data the model did not fit
"""
import numpy as np

np.set_printoptions(precision=5, suppress=True, floatmode="fixed")


# ---------------------------------------------------------------- TODO 1
def ridge_step(w, X, y, alpha, lam):
    """One gradient-descent iteration of RIDGE (L2) regression.

    w     : (d+1,) current weights; w[0] is the INTERCEPT
    X     : (n, d+1) design matrix whose first column is all ones
    y     : (n,) targets
    alpha : learning rate
    lam   : regularization constant

    Return the new weight vector.

    The companion's rewritten form, for j >= 1:

        w_j  <-  w_j * (1 - alpha*lam)  -  (alpha/n) * sum_i (err_i * X[i,j])

    and for the intercept j = 0, with NO shrink factor:

        w_0  <-  w_0  -  (alpha/n) * sum_i err_i

    where err = X @ w - y.

    Hint: `g = X.T @ (X @ w - y)` gives you all the sums at once, with
    g[0] being sum(err) because X's first column is ones.
    """
    n = len(y)
    g = X.T @ (X @ w - y)
    new = w - (alpha / n) * g
    new[1:] = w[1:] * (1 - alpha * lam) - (alpha / n) * g[1:]
    return new


# ---------------------------------------------------------------- TODO 2
def lasso_step(w, X, y, alpha, lam):
    """One gradient-descent iteration of LASSO (L1) regression.

    Same shape as ridge_step. The only difference is the shrink: instead of
    MULTIPLYING by (1 - alpha*lam), you SUBTRACT a fixed amount in the
    direction of the weight's own sign, for j >= 1:

        w_j  <-  w_j - alpha*lam*sign(w_j)  -  (alpha/n)*sum_i(err_i*X[i,j])

    The intercept is again left alone.

    `np.sign` does what you want and returns 0 for an input of 0.
    """
    n = len(y)
    g = X.T @ (X @ w - y)
    new = w - (alpha / n) * g
    new[1:] = w[1:] - alpha * lam * np.sign(w[1:]) - (alpha / n) * g[1:]
    return new


# ---------------------------------------------------------------- TODO 3
def soft_threshold(w, t):
    """Shrink every entry of w towards zero by t, STOPPING at zero.

    This is what real libraries use in place of the naive sign step, and it
    is the fix for the overshoot the companion shows.

        |w| > t   ->  sign(w) * (|w| - t)
        |w| <= t  ->  exactly 0.0

    Vectorised, in one line:
        np.sign(w) * np.maximum(np.abs(w) - t, 0.0)

    Return a new array; do not modify w in place.
    """
    return np.sign(w) * np.maximum(np.abs(w) - t, 0.0)


# =====================================================================
#  helpers you do not need to change
# =====================================================================
def plain_step(w, X, y, alpha, lam=0.0):
    n = len(y)
    return w - (alpha / n) * (X.T @ (X @ w - y))


def mse(w, X, y):
    e = X @ w - y
    return float(e @ e) / (2 * len(y))


def prox_lasso_step(w, X, y, alpha, lam):
    """Lasso done properly: gradient step, then soft threshold."""
    n = len(y)
    v = w - (alpha / n) * (X.T @ (X @ w - y))
    v[1:] = soft_threshold(v[1:], alpha * lam)
    return v


def bar(v, lo, hi, width=34):
    """A tiny log-scale bar, for printing."""
    import math
    v = max(v, lo)
    f = (math.log10(v) - math.log10(lo)) / (math.log10(hi) - math.log10(lo))
    return "#" * max(1, int(round(f * width)))


def rule(title=""):
    print("\n" + "=" * 70)
    if title:
        print(title)
        print("=" * 70)


# =====================================================================
#  step 1 -- the deck's own exercise, exactly as written
# =====================================================================
def step1():
    rule("STEP 1  the deck's CHD exercise, exactly as the slide specifies")
    X = np.array([[1.0, 35, 80], [1.0, 25, 80], [1.0, 30, 100]])
    y = np.array([1.81, 1.22, 1.71])
    w0 = np.array([5.0, -0.03, -0.03])
    alpha, lam = 0.02, 5.0

    print("  data:   BMI  DP     risk")
    for i in range(3):
        print(f"          {X[i,1]:4.0f} {X[i,2]:4.0f}    {y[i]:.2f}")
    print(f"\n  start w = {w0}")
    print(f"  alpha = {alpha}   lambda = {lam}")
    print(f"  shrink factor (1 - alpha*lam) = {1 - alpha*lam:.4f}")
    print(f"  alpha/n = {alpha/3:.6f}\n")

    g = X.T @ (X @ w0 - y)
    print(f"  the three sums at the start:")
    print(f"     sum(err)        = {g[0]:+.4f}")
    print(f"     sum(err * BMI)  = {g[1]:+.4f}")
    print(f"     sum(err * DP)   = {g[2]:+.4f}\n")

    print("  AFTER ONE ITERATION")
    print("                  w0          w1          w2")
    rows = {}
    for name, fn in (("plain", plain_step), ("ridge", ridge_step), ("lasso", lasso_step)):
        w = fn(w0.copy(), X, y, alpha, lam)
        rows[name] = w
        print(f"     {name:6s}  {w[0]:+10.6f}  {w[1]:+10.6f}  {w[2]:+10.6f}")

    print("\n  Compare ridge with plain: both w1 and w2 are LARGER by 0.003.")
    print("  Shrinking a NEGATIVE weight towards zero moves it UP. 'Shrink'")
    print("  always means 'towards zero', never 'downwards'.")
    print(f"     ridge w1 - plain w1 = {rows['ridge'][1]-rows['plain'][1]:+.6f}"
          f"   (= 0.1 x 0.03)")

    print("\n  Now look at lasso. The weight was -0.03 and the fixed shrink")
    print(f"  step is alpha*lam = {alpha*lam:.2f} -- more than three times its size.")
    print(f"     lasso w1 = {rows['lasso'][1]:+.6f}   it LEAPT OVER zero.")

    print("\n  TWO ITERATIONS, which is what the exercise asks for:")
    print("                  w0          w1          w2            cost")
    for name, fn in (("plain", plain_step), ("ridge", ridge_step), ("lasso", lasso_step)):
        w = w0.copy()
        for _ in range(2):
            w = fn(w, X, y, alpha, lam)
        print(f"     {name:6s}  {w[0]:+10.4f}  {w[1]:+10.4f}  {w[2]:+10.4f}   {mse(w,X,y):14.2f}")

    print("\n  >>> THE INTERPRETATION THE EXERCISE ASKS FOR.")
    print("  This run DIVERGES, and regularization has nothing to do with it.")
    print("  All three explode together. The cause is M5's lesson: alpha = 0.02")
    print("  is far too large for unscaled features where DP reaches 100, so")
    print("  DP^2 = 10,000 enters the curvature. M5's lab measured the largest")
    print("  workable alpha on this very data at about 2e-4.")
    print("\n  The first iteration -- all the slide displays -- looks fine.")
    print("  The second one leaves the planet. That is why it asked for two.")
    return X, y, w0


# =====================================================================
#  step 2 -- the same problem at a learning rate that works
# =====================================================================
def step2(X, y, w0):
    rule("STEP 2  the identical problem at alpha = 2e-4")
    alpha, lam, iters = 2e-4, 5.0, 400
    print(f"  {iters} iterations, lambda = {lam}\n")
    print("                  w0          w1          w2        plain cost")
    out = {}
    for name, fn in (("plain", plain_step), ("ridge", ridge_step),
                     ("lasso", lasso_step), ("lasso*", prox_lasso_step)):
        w = w0.copy()
        for _ in range(iters):
            w = fn(w, X, y, alpha, lam)
        out[name] = w
        print(f"     {name:6s}  {w[0]:+10.5f}  {w[1]:+10.5f}  {w[2]:+10.5f}   {mse(w,X,y):11.6f}")
    print("\n     lasso*  = the soft-threshold version from TODO 3")

    print("\n  Now the exercise says what it was meant to say:")
    print(f"     plain  w1 = {out['plain'][1]:+.5f}")
    print(f"     ridge  w1 = {out['ridge'][1]:+.5f}   <- shrunk, but alive")
    print(f"     lasso  w1 = {out['lasso'][1]:+.5f}   <- looks like zero...")
    print(f"     lasso* w1 = {out['lasso*'][1]:+.5f}   <- and this one IS zero")
    print("\n  Lasso decided that with lambda = 5, BMI does not earn its keep")
    print("  once diastolic pressure is in the model, and dropped it. Three")
    print("  patients is far too few to believe that conclusion -- but the")
    print("  MECHANISM is exactly what the companion promised.")

    print("\n  >>> BUT LOOK AT WHICH LASSO ROW ACTUALLY REACHES ZERO.")
    print(f"      the deck's own update:  w1 = {out['lasso'][1]:+.8f}")
    print(f"      soft-thresholded:       w1 = {out['lasso*'][1]:+.8f}"
          f"   exactly zero? {out['lasso*'][1] == 0.0}")
    print("\n      The naive update NEVER SETTLES. Watch w1 over the last")
    print("      hundred iterations:")
    w = w0.copy()
    band = []
    for i in range(400):
        w = lasso_step(w, X, y, alpha, lam)
        if i >= 300:
            band.append(w[1])
    print(f"         min {min(band):+.6f}    max {max(band):+.6f}")
    print(f"         band width {max(band)-min(band):.6f}"
          f"     2*alpha*lambda = {2*alpha*lam:.6f}")
    print("\n      The band is 2*alpha*lambda wide, exactly as predicted. Each")
    print("      step subtracts a fixed alpha*lambda in the direction of the")
    print("      weight's sign; the weight is smaller than that, so it crosses")
    print("      zero and gets thrown back. For ever.")
    print("\n      It PRINTED as 0.00000 only because iteration 400 happened to")
    print("      catch it mid-crossing. Stop at 399 instead and you get")
    w = w0.copy()
    for _ in range(399):
        w = lasso_step(w, X, y, alpha, lam)
    print(f"      w1 = {w[1]:+.6f}.")
    print("\n  >>> SO THE DECK'S OWN EQUATION CANNOT GIVE YOU SPARSITY.")
    print("      Only the clamped version can. That is not a quibble about")
    print("      numerics -- it is the whole reason real libraries implement")
    print("      L1 with soft thresholding or coordinate descent rather than")
    print("      plain gradient descent, and it is the practical content of")
    print("      the deck's own bullet about non-differentiability.")

    print("\n  And note that lasso's plain cost is the HIGHEST of the four.")
    print("  That is correct. Lasso is not minimising the plain error; it is")
    print("  minimising error PLUS a penalty, and it has accepted a slightly")
    print("  worse fit for a simpler model. If the penalised method had the")
    print("  lowest plain error, something would be wrong.")


# =====================================================================
#  the wider dataset, shared by steps 3-5
# =====================================================================
def make_data(seed=5):
    rng = np.random.default_rng(seed)
    n, d = 60, 8
    Z = rng.normal(0, 1, (n, d))
    Z[:, 3] = Z[:, 0] * 0.93 + rng.normal(0, 0.18, n)     # a near-copy of x0
    true = np.array([2.6, -1.9, 1.3, 0, 0, 0, 0, 0])
    yy = Z @ true + rng.normal(0, 0.55, n)
    Zc = Z - Z.mean(0)
    X = np.hstack([np.ones((n, 1)), Zc])
    return X, yy - yy.mean(), true


def fit(X, y, lam, kind, alpha=0.02, iters=9000):
    w = np.zeros(X.shape[1])
    step = {"ridge": ridge_step, "lasso": prox_lasso_step, "plain": plain_step}[kind]
    for _ in range(iters):
        w = step(w, X, y, alpha, lam)
    return w


# =====================================================================
#  step 3 -- ridge versus lasso where four features are pure noise
# =====================================================================
def step3():
    rule("STEP 3  eight features, three real, one near-copy, four pure noise")
    X, y, true = make_data()
    print("  true weights:", true)
    print("  x3 is built as 0.93*x0 + noise -- almost the same column.\n")
    for lam in (0.0, 0.2, 1.2):
        wr = fit(X, y, lam, "ridge")
        wl = fit(X, y, lam, "lasso")
        zr = int((np.abs(wr[1:]) < 1e-9).sum())
        zl = int((np.abs(wl[1:]) < 1e-9).sum())
        print(f"  lambda = {lam:5.2f}")
        print(f"     ridge  {np.round(wr[1:],3)}   exact zeros: {zr}")
        print(f"     lasso  {np.round(wl[1:],3)}   exact zeros: {zl}")
    print("\n  >>> RIDGE NEVER PRODUCES AN EXACT ZERO, at any lambda. It shrinks")
    print("      every weight proportionally, and a proportion of a small number")
    print("      is still not zero.")
    print("  >>> LASSO PRODUCES THEM, and it produces them on exactly the four")
    print("      features that are pure noise. That is feature selection.")
    return X, y, true


# =====================================================================
#  step 4 -- the regularization path
# =====================================================================
def step4(X, y, true):
    rule("STEP 4  the regularization path -- watch them switch off")
    LAM = [0, 0.02, 0.05, 0.1, 0.2, 0.5, 1.2, 1.8, 2.2, 2.5]
    print("   lambda   alive   |w| sum    which features survive")
    for lam in LAM:
        w = fit(X, y, lam, "lasso")[1:]
        alive = [j for j in range(8) if abs(w[j]) > 1e-9]
        print(f"   {lam:6.2f}   {len(alive):^5d}  {np.abs(w).sum():8.4f}    {alive}")
    print("\n   (the genuinely useful features are 0, 1, 2 -- and 3 is 0's twin)")
    print("\n  >>> Read down the 'alive' column. Features drop out ONE AT A TIME")
    print("      as the price of a weight rises, and the ones that go first are")
    print("      the ones that were never earning anything. Past a certain")
    print("      lambda even the real features cannot pay, and the model")
    print("      collapses to predicting the mean.")
    print("\n  The same sweep under ridge, for contrast:")
    print("   lambda   alive   |w| sum")
    for lam in LAM:
        w = fit(X, y, lam, "ridge")[1:]
        alive = int((np.abs(w) > 1e-9).sum())
        print(f"   {lam:6.2f}   {alive:^5d}  {np.abs(w).sum():8.4f}")
    print("\n  >>> Eight alive, every time. The sum shrinks steadily; the COUNT")
    print("      never moves.")

    print("\n  >>> A TRAP WORTH KNOWING, and it is easy to hit.")
    print("      The ridge shrink factor is (1 - alpha*lam). For the method to")
    print("      shrink at all, that number must sit strictly between 0 and 1,")
    print("      which means")
    print("")
    print("            alpha * lambda  <  1")
    print("")
    print("      At alpha = 0.02 that caps lambda below 50. Push past it and")
    print("      the factor goes NEGATIVE: the weight flips sign every single")
    print("      iteration and grows without bound. Try it -- set a lambda of")
    print("      100 in the list above and watch the sums reach 1e+130.")
    print("      It looks like a bug in the penalty. It is arithmetic.")


# =====================================================================
#  step 5 -- choosing lambda honestly
# =====================================================================
def step5():
    rule("STEP 5  choosing lambda -- and why training error cannot do it")
    X, y, true = make_data(seed=5)
    n = len(y)
    rng = np.random.default_rng(11)
    idx = rng.permutation(n)
    tr, va = idx[:40], idx[40:]
    Xtr, ytr, Xva, yva = X[tr], y[tr], X[va], y[va]
    print(f"  40 examples to fit on, {len(va)} held out to score on.\n")
    LAM = [0, 0.02, 0.05, 0.1, 0.2, 0.5, 1.0, 2.0, 4.0, 10.0]
    print("   lambda    TRAIN error    VALIDATION error")
    best, bl = 1e18, None
    rows = []
    for lam in LAM:
        w = fit(Xtr, ytr, float(lam), "ridge")
        a, b = mse(w, Xtr, ytr), mse(w, Xva, yva)
        rows.append((lam, a, b))
        if b < best:
            best, bl = b, lam
    lo = min(min(a, b) for _, a, b in rows)
    hi = max(max(a, b) for _, a, b in rows)
    for lam, a, b in rows:
        mark = "  <-- best on validation" if lam == bl else ""
        print(f"   {lam:6.2f}   {a:10.5f}     {b:10.5f}  {bar(b, lo, hi, 22)}{mark}")

    print(f"\n  TRAIN error is lowest at lambda = {min(rows, key=lambda r: r[1])[0]}"
          "  -- and it always will be.")
    print("  lambda = 0 IS the minimiser of training error, by definition: the")
    print("  penalty can only move you away from least squares' own minimum.")
    print("  So choosing lambda on training error always gives you zero, which")
    print("  defeats the entire method.")
    print(f"\n  VALIDATION error is lowest at lambda = {bl}. That is your answer.")
    print("  It is the same U-curve as M6, with lambda on the axis instead of")
    print("  polynomial degree -- because it is the same trade-off.")


if __name__ == "__main__":
    X, y, w0 = step1()
    step2(X, y, w0)
    Xb, yb, true = step3()
    step4(Xb, yb, true)
    step5()
    print("\n" + "=" * 70)
    print("Done. Compare every number above with the companion's section 6.")
    print("=" * 70)
