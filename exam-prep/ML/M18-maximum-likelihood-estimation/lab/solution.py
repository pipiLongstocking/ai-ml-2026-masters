"""
ML L18 lab (SOLUTION) -- maximum likelihood estimation.

All three TODOs filled in. Run the file, and read what it prints.
You will watch least squares and cross-entropy both fall out of the
same three-step recipe, and then watch MLE fail on sparse data.

    python3 lab.py
"""
import math
import numpy as np
from scipy.optimize import minimize

# the deck's discrete example (slides 22-24)
OBS = [3, 0, 2, 1, 3, 2, 1, 0, 2, 1]
PMF = {0: lambda t: 2 * t / 3,
       1: lambda t: t / 3,
       2: lambda t: 2 * (1 - t) / 3,
       3: lambda t: (1 - t) / 3}


# =====================================================================
# TODO 1 -- the log-likelihood of the discrete example
#
# LL(theta) = sum over the observations of log P(X = x | theta).
# Use the PMF dict above. Return -inf for theta outside (0, 1), since
# a probability of zero or a negative probability has no logarithm.
# =====================================================================
def LL_pmf(t):
    if t <= 0 or t >= 1:
        return float("-inf")
    return sum(math.log(PMF[x](t)) for x in OBS)


# =====================================================================
# TODO 2 -- the Gaussian log-likelihood for linear regression
#
#   y_i | x_i ; theta  ~  N(theta . x_i , sigma^2)
#
# so, with r = y - X @ theta,
#
#   LL = -n * log(sigma * sqrt(2*pi))  -  (r . r) / (2 * sigma^2)
#
# Return that single number.
# =====================================================================
def LL_gauss(X, y, th, sig):
    r = y - X @ th
    n = len(y)
    return -n * math.log(sig * math.sqrt(2 * math.pi)) - float(r @ r) / (2 * sig * sig)


# =====================================================================
# TODO 3 -- the Bernoulli log-likelihood for logistic regression
#
#   LL = sum_i [ y_i * log h_i  +  (1 - y_i) * log(1 - h_i) ]
#   where h_i = sigmoid(X[i] . w)
#
# Compute it in the NUMERICALLY STABLE form, which avoids log(0):
#
#   y*z - log(1 + e^z)      with z = X @ w
#
# np.logaddexp(0, z) computes log(1 + e^z) without overflowing.
# =====================================================================
def LL_bern(X, y, w):
    z = X @ w
    return float(np.sum(y * z - np.logaddexp(0, z)))


# =====================================================================
#                      nothing below here needs editing
# =====================================================================
def grad_pmf(t):
    """The deck's analytic gradient, for comparison."""
    return -2 / (1 - t) + 2 / t - 3 / (1 - t) + 3 / t


def main():
    print("=" * 68)
    print("STEP 1  --  is the deck's PMF even legal?")
    print("=" * 68)
    print("  the four probabilities must add to 1 for EVERY theta:")
    for t in (0.1, 0.37, 0.5, 0.9):
        s = sum(PMF[k](t) for k in (0, 1, 2, 3))
        print("    theta = %.2f  ->  sum = %.10f" % (t, s))
    print("  Thirty seconds, and it rules out a whole class of")
    print("  transcription errors before you spend twenty minutes on them.")

    print()
    print("=" * 68)
    print("STEP 2  --  MLE on the discrete example, three ways")
    print("=" * 68)
    from collections import Counter
    c = Counter(OBS)
    print("  observations: %s" % OBS)
    print("  counts: X=0 x%d, X=1 x%d, X=2 x%d, X=3 x%d  (%d in all)"
          % (c[0], c[1], c[2], c[3], len(OBS)))
    print("  so L(t) = (2t/3)^%d * (t/3)^%d * (2(1-t)/3)^%d * ((1-t)/3)^%d"
          % (c[0], c[1], c[2], c[3]))
    g = np.linspace(1e-4, 1 - 1e-4, 200001)
    v = np.array([LL_pmf(t) for t in g])
    best = g[v.argmax()]
    print()
    print("  (a) brute force over 200,000 values of theta:  %.6f" % best)
    print("  (b) the deck's algebra:  (5 - 10t)/((1-t)t) = 0  ->  %.6f" % 0.5)
    print("  (c) the analytic gradient against a numerical one:")
    for t in (0.2, 0.5, 0.8):
        ana = grad_pmf(t)
        num = (LL_pmf(t + 1e-6) - LL_pmf(t - 1e-6)) / 2e-6
        print("        t=%.1f   analytic %+10.5f   numerical %+10.5f   %s"
              % (t, ana, num, "agree" if abs(ana - num) < 1e-3 else "DIFFER"))
    print()
    print("  Why 0.5, intuitively? Outcomes {0,1} carry total probability t")
    print("  and {2,3} carry 1-t. In the data {0,1} appeared %d times and"
          % (c[0] + c[1]))
    print("  {2,3} appeared %d. Five and five, so t = 0.5." % (c[2] + c[3]))

    print()
    print("=" * 68)
    print("STEP 3  --  MLE for linear regression IS least squares")
    print("=" * 68)
    rng = np.random.default_rng(1)
    n = 60
    X = np.c_[np.ones(n), rng.normal(0, 2, n)]
    sig = 0.9
    y = X @ np.array([3.0, -1.7]) + rng.normal(0, sig, n)
    ols = np.linalg.lstsq(X, y, rcond=None)[0]
    mle = minimize(lambda th: -LL_gauss(X, y, th, sig), [0.0, 0.0],
                   method="Nelder-Mead",
                   options={"xatol": 1e-10, "fatol": 1e-12,
                            "maxiter": 20000}).x
    print("  ordinary least squares          : %s" % np.round(ols, 8))
    print("  maximising the Gaussian log-lik : %s" % np.round(mle, 8))
    print("  identical to 6 dp: %s" % np.allclose(ols, mle, atol=1e-6))
    print()
    print("  and does the sigma^2 we threw away matter?")
    for s2 in (0.01, 1.0, 100.0):
        m = minimize(lambda th: float((y - X @ th) @ (y - X @ th)) / (2 * s2),
                     [0.0, 0.0], method="Nelder-Mead",
                     options={"xatol": 1e-10, "fatol": 1e-12,
                              "maxiter": 20000}).x
        print("    sigma^2 = %7.2f  ->  theta = %s" % (s2, np.round(m, 6)))
    print("  No -- it is a positive constant, so it scales the objective")
    print("  without moving its minimum. Legitimate FOR THE ARGMAX ONLY:")
    print("  to estimate sigma^2 itself, or compare models by likelihood,")
    print("  you would need it back.")

    print()
    print("=" * 68)
    print("STEP 4  --  MLE for logistic regression IS cross-entropy")
    print("=" * 68)
    from sklearn.linear_model import LogisticRegression
    rng = np.random.default_rng(5)
    n = 200
    Xl = np.c_[np.ones(n), rng.normal(0, 1.5, n)]
    p = 1 / (1 + np.exp(-(Xl @ np.array([0.4, 2.1]))))
    yl = (rng.random(n) < p).astype(float)
    w = minimize(lambda w: -LL_bern(Xl, yl, w), [0.0, 0.0], method="BFGS").x
    sk = LogisticRegression(C=1e12, fit_intercept=False, tol=1e-12,
                            max_iter=5000).fit(Xl, yl)
    print("  maximising sum log P(y|x)       : %s" % np.round(w, 6))
    print("  sklearn, regularisation off     : %s" % np.round(sk.coef_[0], 6))
    print("  identical to 4 dp: %s" % np.allclose(w, sk.coef_[0], atol=1e-4))
    h = 1 / (1 + np.exp(-(Xl @ w)))
    ce = -np.mean(yl * np.log(h) + (1 - yl) * np.log(1 - h))
    print()
    print("  negative log-likelihood at the optimum : %.6f" % (-LL_bern(Xl, yl, w)))
    print("  n x mean cross-entropy                 : %.6f" % (n * ce))
    print("  the SAME objective: %s" % (abs(-LL_bern(Xl, yl, w) - n * ce) < 1e-8))

    print()
    print("=" * 68)
    print("STEP 5  --  where MLE runs out")
    print("=" * 68)
    print("  (a) with almost no data, MLE returns EXACTLY zero")
    rng = np.random.default_rng(3)
    print("       n     measured      theory (1-p)^n   (true p = 0.3)")
    for n in (1, 2, 5, 20, 200):
        est = np.array([rng.binomial(n, 0.3) / n for _ in range(40000)])
        print("    %5d     %7.3f%%     %10.3f%%"
              % (n, 100 * (est == 0).mean(), 100 * 0.7 ** n))
    print("""
      p-hat = 0 is not a slightly-off estimate. It is a model that
      assigns probability ZERO to ever seeing a head again, and one
      such zero annihilates a whole product of probabilities. This is
      the hole a prior fills (next unit) and the hole Laplace
      smoothing fills (the unit after).""")
    print()
    print("  (b) the MLE of a variance is biased, by exactly (n-1)/n")
    print("       n     mean sigma^2-hat   true   ratio   (n-1)/n")
    for n in (2, 5, 20, 100):
        runs = [np.var(rng.normal(5.0, 2.0, n)) for _ in range(8000)]
        m = float(np.mean(runs))
        print("    %5d   %14.4f   %4.1f  %6.4f  %8.4f"
              % (n, m, 4.0, m / 4.0, (n - 1) / n))
    print("""
      MLE measures spread around x-bar, which was itself computed from
      the same data and is pulled towards the points. The distances come
      out a little too short. Dividing by n-1 corrects exactly this.

      Note what this does NOT say: MLE is not wrong, it is BIASED --
      a precise and different thing -- and it is also CONSISTENT, so
      the bias vanishes as n grows. Nobody worries at n = 10,000.
      Everybody should at n = 5.""")


if __name__ == "__main__":
    main()
