# Shared data for M16. Every number in the companion comes from here.
import numpy as np
from sklearn.svm import SVC

# ---- the deck's worked example (slides 36-40) ----------------------------
# support vectors with a 1 appended, as the deck does to fold in the bias
SV   = np.array([[0, 1, 1], [-1, 3, 1], [1, 3, 1]], float)
SVY  = np.array([-1, 1, 1], float)
# every point in the slide-36 figure
PTS  = np.array([[0, 1], [-1, 3], [1, 3], [-1, 4], [1, 4],
                 [-1, 0], [1, 0], [0, -1]], float)
LAB  = np.array([-1, 1, 1, 1, 1, -1, -1, -1])

def dual_system():
    """The 3x3 system the deck writes on slide 38."""
    A = np.array([[SVY[j] * SV[i] @ SV[j] for j in range(3)] for i in range(3)])
    return A, SVY

def solve_alpha():
    A, rhs = dual_system()
    return np.linalg.solve(A, rhs)

def solve_wb():
    al = solve_alpha()
    w3 = (al * SVY) @ SV
    return w3[:2], w3[2]        # w, b

# ---- the soft-margin sweeps ---------------------------------------------
def regime_a(n=40, seed=4):
    """Well-separated clusters plus four irreducible wrong-side points."""
    r = np.random.default_rng(seed)
    X = np.vstack([r.normal([-1.8, 0], 0.62, (n, 2)),
                   r.normal([1.8, 0], 0.62, (n, 2))])
    Y = np.array([-1]*n + [1]*n)
    X[1] = [1.7, 0.5]; X[5] = [1.2, -0.7]
    X[n+2] = [-1.7, 0.4]; X[n+6] = [-1.3, -0.5]
    return X, Y

def regime_b(n=40, seed=9):
    """Heavily overlapping clusters -- errors a tighter margin can rescue."""
    r = np.random.default_rng(seed)
    X = np.vstack([r.normal([-0.75, 0], 0.95, (n, 2)),
                   r.normal([0.75, 0], 0.95, (n, 2))])
    return X, np.array([-1]*n + [1]*n)

def sweep(X, Y, Cs=(0.01, 0.1, 1, 10, 100, 1000)):
    out = []
    for C in Cs:
        m = SVC(kernel='linear', C=C).fit(X, Y)
        w, b = m.coef_[0], m.intercept_[0]
        nw = np.linalg.norm(w)
        xi = np.maximum(0, 1 - Y*(X @ w + b))
        out.append(dict(C=C, margin=2/nw, nsv=len(m.support_),
                        err=int((m.predict(X) != Y).sum()),
                        slack=float(xi.sum()), w=w, b=float(b)))
    return out
