# Shared data + experiments for M15. Every number in the companion comes
# from here, so the figures and the prose cannot drift apart.
import numpy as np

TRUE_ERR = 0.10

def winners_curse(N, n, reps=4000, seed=20261221):
    """N equally-good models (true error TRUE_ERR) measured on one test set
    of n rows; return the mean of the best measured error."""
    rng = np.random.default_rng(seed)
    return float(np.mean([ (rng.binomial(n, TRUE_ERR, N)/n).min()
                           for _ in range(reps) ]))

# a real selection problem: pick the polynomial degree
DEGS = list(range(1, 11))
TRUE_DEG = 3

def make(n, rs):
    r = np.random.default_rng(rs)
    x = r.uniform(-3, 3, n)
    y = 0.6*x**3 - 2.0*x + 1.5 + r.normal(0, 4.0, n)
    return x, y

def mse(c, x, y):
    return float(np.mean((np.polyval(c, x) - y)**2))

XTEST, YTEST = make(20000, 999)

def holdout_trial(v, rep, rng, retrain=True):
    """Split 120 rows, pick a degree on the validation set, return
    (chosen degree, test MSE of the final model)."""
    x, y = make(120, rep)
    idx = rng.permutation(120); vi, ti = idx[:v], idx[v:]
    best = None; bd = None; bc = None
    for d in DEGS:
        c = np.polyfit(x[ti], y[ti], d)
        e = mse(c, x[vi], y[vi])
        if best is None or e < best:
            best, bd, bc = e, d, c
    cf = np.polyfit(x, y, bd) if retrain else bc
    return bd, mse(cf, XTEST, YTEST)

def kfold_trial(k, rep, rng):
    x, y = make(120, rep)
    idx = rng.permutation(120); folds = np.array_split(idx, k)
    best = None; bd = None
    for d in DEGS:
        errs = []
        for f in folds:
            tr = np.setdiff1d(idx, f)
            errs.append(mse(np.polyfit(x[tr], y[tr], d), x[f], y[f]))
        e = float(np.mean(errs))
        if best is None or e < best:
            best, bd = e, d
    x2, y2 = make(120, rep)
    return bd, mse(np.polyfit(x2, y2, bd), XTEST, YTEST)

def fold_positives(strat, reps=2000, n=200, pos=20, k=10, seed=5):
    """Positives per fold, plain vs stratified."""
    r = np.random.default_rng(seed)
    y = np.array([1]*pos + [0]*(n-pos))
    out = []
    for _ in range(reps):
        if strat:
            ip = r.permutation(np.where(y == 1)[0])
            ineg = r.permutation(np.where(y == 0)[0])
            folds = [np.concatenate([a, b]) for a, b in
                     zip(np.array_split(ip, k), np.array_split(ineg, k))]
        else:
            folds = np.array_split(r.permutation(n), k)
        out.extend(int(y[f].sum()) for f in folds)
    return np.array(out)
