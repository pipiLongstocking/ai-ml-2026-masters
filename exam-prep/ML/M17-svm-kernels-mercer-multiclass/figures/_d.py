# Shared data for M17. Every number in the companion comes from here.
import math
import numpy as np
from sklearn.svm import SVC

# ---- Example-1 (slides 71-84) -------------------------------------------
BLUE = [(1, 1), (-1, 1), (-1, -1), (1, -1)]      # y = -1, inner square
RED  = [(2, 0), (0, 2), (-2, 0), (0, -2)]        # y = +1, outer diamond

def Phi(p):
    """The deck's explicit mapping: a radial gate, then a shift-and-square."""
    x1, x2 = p
    if math.hypot(x1, x2) >= 2:
        return (6 - x1 + (x1 - x2) ** 2, 6 - x2 + (x1 - x2) ** 2)
    return (x1, x2)

SV = [(8, 10), (10, 8), (1, 1)]                  # the deck's three choices

def aug(s):
    return np.array([s[0], s[1], 1.0])

def ex1_system():
    S = [aug(s) for s in SV]
    A = np.array([[S[j] @ S[i] for j in range(3)] for i in range(3)])
    return A, np.array([1.0, 1.0, -1.0])

def ex1_alphas():
    A, r = ex1_system()
    return np.linalg.solve(A, r)

def ex1_wb():
    al = ex1_alphas()
    wt = sum(al[i] * aug(SV[i]) for i in range(3))
    return wt[:2], wt[2]

# ---- the three kernel identities ----------------------------------------
def phi_deg2_2d(x):
    """slide 63: (a1^2, sqrt2 a1 a2, a2^2) -- gives (a.b)^2"""
    return np.array([x[0] ** 2, math.sqrt(2) * x[0] * x[1], x[1] ** 2])

def phi_deg2_3d(x):
    """slide 64: all nine products x_i x_j -- also gives (x.y)^2"""
    return np.array([x[i] * x[j] for i in range(3) for j in range(3)])

def phi_inhomog_2d(x):
    """slides 65/67: (1 + x.z)^2 -- six features including the constant"""
    s = math.sqrt(2)
    return np.array([1.0, x[0] ** 2, s * x[0] * x[1], x[1] ** 2,
                     s * x[0], s * x[1]])

def explicit_dims(d, p):
    """How many features a degree-p polynomial map needs in d dimensions."""
    return math.comb(d + p, p)

# ---- the ring data, for the kernel comparison ---------------------------
def rings(m, seed):
    g = np.random.default_rng(seed)
    t = g.uniform(0, 2 * math.pi, m); r = g.normal(1.0, 0.22, m)
    a = np.c_[r * np.cos(t), r * np.sin(t)]
    t2 = g.uniform(0, 2 * math.pi, m); r2 = g.normal(2.6, 0.28, m)
    b = np.c_[r2 * np.cos(t2), r2 * np.sin(t2)]
    return np.vstack([a, b]), np.array([-1] * m + [1] * m)

def kernel_table():
    X, Y = rings(60, 3)
    XT, YT = rings(800, 777)
    rows = []
    m = SVC(kernel='linear', C=1).fit(X, Y)
    rows.append(('linear', m.score(X, Y), m.score(XT, YT), len(m.support_)))
    for p in (2, 3):
        m = SVC(kernel='poly', degree=p, coef0=1, C=1).fit(X, Y)
        rows.append(('poly d=%d' % p, m.score(X, Y), m.score(XT, YT), len(m.support_)))
    for g in (0.01, 0.1, 1, 10, 100, 1000):
        m = SVC(kernel='rbf', gamma=g, C=1).fit(X, Y)
        rows.append(('rbf g=%g' % g, m.score(X, Y), m.score(XT, YT), len(m.support_)))
    return rows

# ---- Mercer -------------------------------------------------------------
MERCER_PTS = np.array([[0., 0.], [1., 0.], [0., 1.], [1., 1.], [2., 1.]])

def gram(f, pts=None):
    pts = MERCER_PTS if pts is None else pts
    return np.array([[f(a, b) for b in pts] for a in pts])

CANDIDATES = [
    ("linear  $x^\\top z$",            lambda a, b: a @ b),
    ("poly    $(1+x^\\top z)^2$",      lambda a, b: (1 + a @ b) ** 2),
    ("rbf     $e^{-\\|x-z\\|^2}$",     lambda a, b: math.exp(-((a - b) @ (a - b)))),
    ("bogus   $x^\\top z - 1$",        lambda a, b: a @ b - 1),
    ("bogus   $\\sin(x^\\top z)$",     lambda a, b: math.sin(a @ b)),
]

def min_eig(f):
    G = gram(f)
    return float(np.linalg.eigvalsh((G + G.T) / 2).min())
