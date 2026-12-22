"""M26 lab -- Gaussian mixtures and EM, by hand.

Fill in the three TODOs, then run:  python3 lab.py

Reproduce the lecture's worked example, then watch it destroy itself.
Run:  python3 solution.py
"""
import numpy as np

DOCS  = np.array([[2., 2.], [4., 5.], [7., 2.]])
NAMES = ["Doc1", "Doc2", "Doc3"]
MU0   = [np.array([3., 3.]), np.array([4., 4.])]
SD0   = [np.array([4., 0.707]), np.array([0.5, 0.707])]
PI0   = [0.5, 0.5]


# ---------------------------------------------------------------- TODO 1
def gauss_diag(x, mu, var):
    """Density of a diagonal-covariance Gaussian at x.

    Off-diagonal terms are zero, so the joint density is the product of
    one-dimensional Gaussians, one per feature.
    """
    # TODO 1: one line. For each feature i, the 1-D Gaussian density is
    #     exp(-(x_i - mu_i)^2 / (2 * var_i)) / sqrt(2 * pi * var_i)
    # Multiply them together with np.prod. Note `var` is the VARIANCE,
    # not the standard deviation -- the whole unit turns on that.
    raise NotImplementedError("TODO 1")


# ---------------------------------------------------------------- TODO 2
def e_step(X, mu, var, pi):
    """Return (weighted, total, gamma, loglik).

    weighted[n, k] = pi_k * N(x_n | mu_k, var_k)
    gamma[n, k]    = weighted[n, k] / sum over k      (equation 3)
    loglik         = sum_n log(total[n])              (equation 7)
    """
    # TODO 2: build weighted[n, k] = pi[k] * gauss_diag(X[n], mu[k], var[k]),
    # sum across k to get total[n], divide to get gamma, and sum the logs
    # of total for the log-likelihood. Divide by total[:, None] so the
    # broadcast goes down the rows, not across them.
    raise NotImplementedError("TODO 2")


# ---------------------------------------------------------------- TODO 3
def m_step(X, gamma):
    """Return (N, mu, var, pi) -- equations 4, 5, 6 and 8.

    Every one is an ordinary statistic with gamma used as the weights.
    """
    # TODO 3: N[k] is the column sum of gamma -- the effective count.
    # mu[k] is the gamma-weighted mean of X, divided by N[k].
    # var[k] is the gamma-weighted mean of (X - mu[k])**2, divided by N[k].
    # pi[k] is N[k] / len(X).
    # gamma[:, k:k + 1] keeps the column 2-D so it broadcasts over both
    # features of X.
    raise NotImplementedError("TODO 3")


def main():
    var0 = [s * s for s in SD0]          # the table gives sigma; we need sigma^2

    print("=" * 68)
    print("STEP 1  one density by hand")
    print("=" * 68)
    g = gauss_diag(DOCS[0], MU0[0], var0[0])
    print("  pi_1 * N(Doc1 | mu_1, Sigma_1) = %.5f" % (PI0[0] * g))
    print("  the slide says 0.01004")
    assert abs(PI0[0] * g - 0.01004) < 5e-5

    print()
    print("=" * 68)
    print("STEP 2  the E-step: a responsibility for every document")
    print("=" * 68)
    W, S, R, ll = e_step(DOCS, MU0, var0, PI0)
    print("  %-6s %14s %14s %12s %9s %9s" %
          ("", "pi1*N1", "pi2*N2", "sum", "g(zn1)", "g(zn2)"))
    for n in range(3):
        print("  %-6s %14.6f %14.3e %12.6f %9.4f %9.4f" %
              (NAMES[n], W[n, 0], W[n, 1], S[n], R[n, 0], R[n, 1]))
    print()
    print("  Each row sums to 1 ACROSS clusters -- it splits that document up.")
    print("  Doc2 is 99.4% cluster 2. Doc1 and Doc3 are essentially all cluster 1.")
    assert abs(R[1, 0] - 0.006) < 5e-4 and abs(R[1, 1] - 0.994) < 5e-4

    print()
    print("=" * 68)
    print("STEP 3  the log-likelihood")
    print("=" * 68)
    print("  ln(%.6f) + ln(%.6f) + ln(%.6f)" % tuple(S))
    print("    = %.4f  +  %.4f  +  %.4f" % tuple(np.log(S)))
    print("    = %.3f          the slide says -12.16" % ll)
    rounded = np.log(0.010) + np.log(0.083) + np.log(0.006)
    print()
    print("  The slide writes it as ln(0.010)+ln(0.083)+ln(0.006), but those")
    print("  three ROUNDED numbers give %.2f, not -12.16. Logs of small" % rounded)
    print("  numbers are brutally sensitive: rounding 0.006277 to 0.006 alone")
    print("  moves its log by %.3f." % abs(np.log(0.006277) - np.log(0.006)))
    assert abs(ll + 12.16) < 0.02

    print()
    print("=" * 68)
    print("STEP 4  the M-step")
    print("=" * 68)
    N, mu, var, pi = m_step(DOCS, R)
    print("  N1 = %.4f + %.4f + %.4f = %.4f   (the slide says 2.0059)"
          % (R[0, 0], R[1, 0], R[2, 0], N[0]))
    print("  N2 = %.4f                        and N1 + N2 = %.1f = N"
          % (N[1], N[0] + N[1]))
    print("  An EFFECTIVE count: it does not have to be a whole number.")
    print()
    for k in range(2):
        print("  cluster %d   mean (%.4f, %.4f)   variance (%.6f, %.6f)   pi %.4f"
              % (k + 1, mu[k][0], mu[k][1], var[k][0], var[k][1], pi[k]))
    print()
    print("  the slide's iteration-2 table:")
    print("    Cluster 1   (4.49, 2)      SDs (6.32, 0.03)     weight 0.67")
    print("    Cluster 2   (3.99, 4.99)   SDs (0.001, 0.001)   weight 0.33")
    assert abs(N[0] - 2.0059) < 5e-4
    assert abs(mu[0][0] - 4.49) < 0.01 and abs(mu[1][1] - 4.99) < 0.01

    print()
    print("=" * 68)
    print("STEP 5  that column is not standard deviations")
    print("=" * 68)
    print("  %-10s %12s %12s %14s" % ("slide", "our var", "our sd", "which is closer"))
    for quoted, v in ((6.32, var[0][0]), (0.03, var[0][1])):
        sd = np.sqrt(v)
        print("  %-10.3f %12.4f %12.4f %14s"
              % (quoted, v, sd, "VARIANCE" if abs(quoted - v) < abs(quoted - sd)
                 else "sd"))
    print()
    print("  The quoted figures are VARIANCES. But the starting table's (4, 0.707)")
    print("  went into the formula as sigma -- as 2*4^2 in the exponent.")
    print("  The deck changes convention between going in and coming out.")
    print("  Feed 6.32 back as sigma and you use a variance of %.1f instead of"
          % (6.32 ** 2))
    print("  %.2f -- six times too big, and everything after it is wrong." % var[0][0])

    print()
    print("=" * 68)
    print("STEP 6  now keep going, as the slide tells you to")
    print("=" * 68)
    print("  %-5s %14s %28s" % ("iter", "log-likelihood", "cluster-2 variance"))
    mu_, var_, pi_ = MU0, var0, PI0
    for t in range(3):
        _, _, R_, ll_ = e_step(DOCS, mu_, var_, pi_)
        print("  %-5d %14.3f %28s"
              % (t + 1, ll_, "(%.6f, %.6f)" % tuple(var_[1])))
        _, mu_, var_, pi_ = m_step(DOCS, R_)
        if np.min(np.concatenate(var_)) <= 0:
            print()
            print("  *** cluster 2's variance is now EXACTLY ZERO ***")
            print("  The next E-step divides by it. The log-likelihood is +infinity.")
            break
    print()
    print("  'Repeat until convergence' never happens here. Cluster 2 owns one")
    print("  document (Doc2, at 0.994), so the M-step parks its mean on that")
    print("  document and sets its variance to the spread of a single point: 0.")
    print("  A Gaussian's peak height is 1/(sigma*sqrt(2pi)), which grows without")
    print("  bound as sigma -> 0. The density at Doc2 runs away to infinity.")
    print()
    print("  Notice the log-likelihood was already POSITIVE at iteration 2.")
    print("  These are DENSITIES, not probabilities -- a density may exceed 1, so")
    print("  that is legal. On three points in two iterations, it is a warning.")

    print()
    print("=" * 68)
    print("STEP 7  stop the fall: a variance floor")
    print("=" * 68)
    print("  %-12s %18s %24s" % ("floor", "log-lik @ 60", "cluster-2 variance"))
    for floor in (1e-6, 1e-3, 1e-2, 1e-1):
        mu_, var_, pi_ = MU0, [s * s for s in SD0], PI0
        ll_ = None
        for t in range(60):
            _, _, R_, ll_ = e_step(DOCS, mu_, var_, pi_)
            _, mu_, var_, pi_ = m_step(DOCS, R_)
            var_ = [np.maximum(v, floor) for v in var_]
        print("  %-12g %18.3f %24s"
              % (floor, ll_, "(%.6f, %.6f)" % tuple(var_[1])))
    print()
    print("  Every run is finite now. But look at the column: the smaller the")
    print("  floor you allow, the higher the likelihood climbs -- and none of")
    print("  that climb is learning anything about the data. The floor is not a")
    print("  tuning knob you optimise. It is a guardrail. scikit-learn calls it")
    print("  reg_covar and defaults it to 1e-6.")

    print()
    print("=" * 68)
    print("STEP 8  where a mixture genuinely beats k-means")
    print("=" * 68)
    try:
        from sklearn.mixture import GaussianMixture
        from sklearn.cluster import KMeans
    except ImportError:
        print("  (scikit-learn not installed -- skipping)")
        return
    import warnings
    warnings.filterwarnings("ignore")
    rng = np.random.default_rng(7)
    n, M = 300, np.array([[6., 0.], [0., 0.35]])
    X = np.vstack([rng.normal(0, 1, (n, 2)) @ M,
                   rng.normal(0, 1, (n, 2)) @ M + np.array([0, 3.0])])
    truth = np.r_[np.zeros(n), np.ones(n)]
    acc = lambda p: max((p == truth).mean(), 1 - (p == truth).mean())

    print("  Two flat stripes, 300 points each, 17x wider than they are tall,")
    print("  separated in y so cleanly the bands do not overlap at all.")
    print()
    km = KMeans(2, n_init=10, random_state=0).fit(X)
    print("  k-means                        accuracy %.3f" % acc(km.labels_))
    print("    -- and it never can do better. Its boundary is the perpendicular")
    print("       bisector of two centroids, so it cuts the stripes down the")
    print("       middle instead of apart.")
    print()
    for tol in (1e-3, 1e-8):
        g = GaussianMixture(2, n_init=10, random_state=0, max_iter=1000, tol=tol).fit(X)
        print("  GMM, tol=%-6g accuracy %.3f  log-lik %.4f  converged_=%s  after %d steps"
              % (tol, acc(g.predict(X)), g.score(X), g.converged_, g.n_iter_))
    print()
    print("  Same model, same data, same seed. One keyword argument apart, and")
    print("  the default is the one that returns a chance-level answer -- while")
    print("  reporting converged_ = True.")
    print()
    print("  Its rule is 'stop when the log-likelihood improves by less than tol'.")
    print("  EM crawls across a long plateau here, buying less than 1e-3 a round,")
    print("  then speeds up and climbs much higher. The default tolerance cannot")
    print("  tell a plateau from a summit.")
    print()
    print("  covariance_type, all at tol=1e-8:")
    for ct in ("full", "diag", "tied", "spherical"):
        g = GaussianMixture(2, covariance_type=ct, n_init=10, random_state=0,
                            max_iter=1000, tol=1e-8).fit(X)
        print("    %-10s accuracy %.3f" % (ct, acc(g.predict(X))))
    print()
    print("  'spherical' fails even with everything else perfect: round components")
    print("  cannot describe a stripe. Restricting the covariance is a modelling")
    print("  decision, and the wrong restriction costs you the answer outright.")

    print()
    print("=" * 68)
    print("  Done. The method is six lines of arithmetic. Everything that went")
    print("  wrong today went wrong in the bookkeeping around it: which spread")
    print("  is which, when to stop, and what shape you allowed.")
    print("=" * 68)


if __name__ == "__main__":
    main()
