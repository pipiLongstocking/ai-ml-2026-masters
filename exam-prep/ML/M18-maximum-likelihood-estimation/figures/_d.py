# Shared data for M18. Every number in the companion comes from here.
import math
import numpy as np

# ---- the deck's discrete PMF example (slides 22-24) ---------------------
OBS = [3, 0, 2, 1, 3, 2, 1, 0, 2, 1]
PMF = {3: lambda t: (1 - t) / 3,
       0: lambda t: 2 * t / 3,
       2: lambda t: 2 * (1 - t) / 3,
       1: lambda t: t / 3}

def pmf_sum(t):
    """A sanity check: the four probabilities must add to 1 for any theta."""
    return sum(PMF[k](t) for k in (0, 1, 2, 3))

def LL_pmf(t):
    if t <= 0 or t >= 1:
        return float("-inf")
    return sum(math.log(PMF[x](t)) for x in OBS)

def grad_pmf(t):
    """The deck's gradient:  -2/(1-t) + 2/t - 3/(1-t) + 3/t."""
    return -2 / (1 - t) + 2 / t - 3 / (1 - t) + 3 / t

def argmax_pmf(n=200001):
    g = np.linspace(1e-4, 1 - 1e-4, n)
    v = np.array([LL_pmf(t) for t in g])
    return float(g[v.argmax()])

# ---- the regression data behind the least-squares figure ---------------
def reg_data(n=60, seed=1, sig=0.9):
    rng = np.random.default_rng(seed)
    X = np.c_[np.ones(n), rng.normal(0, 2, n)]
    true = np.array([3.0, -1.7])
    y = X @ true + rng.normal(0, sig, n)
    return X, y, true, sig

def ols(X, y):
    return np.linalg.lstsq(X, y, rcond=None)[0]

def gauss_LL(X, y, th, sig):
    r = y - X @ th
    n = len(y)
    return -n * math.log(sig * math.sqrt(2 * math.pi)) - (r @ r) / (2 * sig * sig)

def sse(X, y, th):
    r = y - X @ th
    return float(r @ r)

# ---- MLE on sparse data ------------------------------------------------
def coin_mle(n, reps, p=0.3, seed=3):
    rng = np.random.default_rng(seed)
    return np.array([rng.binomial(n, p) / n for _ in range(reps)])

def var_bias(n, reps=40000, mu=5.0, s2=4.0, seed=11):
    rng = np.random.default_rng(seed)
    return float(np.mean([np.var(rng.normal(mu, math.sqrt(s2), n))
                          for _ in range(reps)]))
