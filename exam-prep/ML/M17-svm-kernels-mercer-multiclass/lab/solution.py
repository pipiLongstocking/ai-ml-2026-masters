"""
ML L17 lab (SOLUTION) -- SVM II: kernels, Mercer, and the deck's Example-1.

All three TODOs filled in. Run the file, and read what it prints.
The companion's numbers are all reproduced here, including the two
places where the lecture slides are wrong.

    python3 lab.py
"""
import math
import numpy as np
from sklearn.svm import SVC

# ----------------------------------------------------------------- data
BLUE = [(1, 1), (-1, 1), (-1, -1), (1, -1)]      # y = -1, the inner square
RED  = [(2, 0), (0, 2), (-2, 0), (0, -2)]        # y = +1, the outer diamond
X8 = np.array(BLUE + RED, float)
Y8 = np.array([-1] * 4 + [1] * 4)


# =====================================================================
# TODO 1 -- the deck's feature map (slide 72)
#
#   Phi(x1, x2) = ( 6 - x1 + (x1-x2)^2 ,  6 - x2 + (x1-x2)^2 )   if ||x|| >= 2
#               = ( x1 , x2 )                                    otherwise
#
# Return a plain tuple of two floats.
# =====================================================================
def Phi(p):
    x1, x2 = p
    if math.hypot(x1, x2) >= 2:
        d = (x1 - x2) ** 2
        return (6 - x1 + d, 6 - x2 + d)
    return (x1, x2)


# =====================================================================
# TODO 2 -- the polynomial kernel and its explicit feature map
#
# (a) poly_kernel(x, z, p) should return (1 + x.z) ** p
# (b) phi_quadratic(x) should return the SIX-element feature vector that
#     makes (1 + x.z)^2 an inner product, for 2-D x:
#
#         ( 1, x1^2, sqrt2*x1*x2, x2^2, sqrt2*x1, sqrt2*x2 )
#
# If you get both right, phi_quadratic(x) . phi_quadratic(z) will equal
# poly_kernel(x, z, 2) for every pair -- which is the kernel trick.
# =====================================================================
def poly_kernel(x, z, p=2):
    return (1 + np.dot(x, z)) ** p


def phi_quadratic(x):
    r2 = math.sqrt(2)
    return np.array([1.0, x[0] ** 2, r2 * x[0] * x[1], x[1] ** 2,
                     r2 * x[0], r2 * x[1]])


# =====================================================================
# TODO 3 -- the Mercer test
#
# Build the Gram matrix G[i][j] = k(pts[i], pts[j]) and return its
# smallest eigenvalue. A valid kernel never produces a negative one.
#
# Hint: np.linalg.eigvalsh wants a symmetric matrix; pass (G + G.T) / 2
# so that a slightly asymmetric candidate does not crash it.
# =====================================================================
def min_eigenvalue(k, pts):
    G = np.array([[k(a, b) for b in pts] for a in pts])
    return float(np.linalg.eigvalsh((G + G.T) / 2).min())


# =====================================================================
#                      nothing below here needs editing
# =====================================================================
def aug(s):
    return np.array([s[0], s[1], 1.0])


def main():
    print("=" * 68)
    print("STEP 1  --  a line cannot do this")
    print("=" * 68)
    m = SVC(kernel="linear", C=1e6).fit(X8, Y8)
    wrong = int((m.predict(X8) != Y8).sum())
    print("  a hard-margin linear SVM on the eight raw points")
    print("  gets %d of 8 wrong -- the same as guessing." % wrong)
    print("  Yet every blue point is %.3f from the origin and every red"
          % math.hypot(1, 1))
    print("  point is exactly 2.000. The structure is radial, not linear.")

    print()
    print("=" * 68)
    print("STEP 2  --  lift the data with Phi")
    print("=" * 68)
    for p in RED:
        print("  Phi(%-8s) = %s" % (str(p), "(%g, %g)" % Phi(p)))
    for p in BLUE:
        assert Phi(p) == tuple(p), "blue points must not move"
    print("  all four blue points are left exactly where they were")
    XT = np.array([Phi(p) for p in BLUE + RED], float)
    m2 = SVC(kernel="linear", C=1e6).fit(XT, Y8)
    print("  after mapping, a linear SVM gets %d of 8 wrong"
          % int((m2.predict(XT) != Y8).sum()))

    print()
    print("=" * 68)
    print("STEP 3  --  solve the deck's 3x3 system by hand")
    print("=" * 68)
    SV = [(8, 10), (10, 8), (1, 1)]
    S = [aug(s) for s in SV]
    A = np.array([[S[j] @ S[i] for j in range(3)] for i in range(3)])
    rhs = np.array([1.0, 1.0, -1.0])
    print("  the system (the deck prints exactly these numbers):")
    for i in range(3):
        print("    %6.0f a1  %+7.0f a2  %+7.0f a3  =  %+.0f"
              % (A[i, 0], A[i, 1], A[i, 2], rhs[i]))
    al = np.linalg.solve(A, rhs)
    print()
    print("  solved:  a1 = a2 = %.7f      a3 = %.7f" % (al[0], al[2]))
    print("  the deck says  a1 = a2 = 0.859   a3 = -1.4219")
    print("  -> a3 matches. a1 and a2 do NOT: the slide is 10x too large.")
    chk = 19 * 0.859 + 19 * 0.859 + 3 * (-1.4219)
    chk2 = 19 * al[0] + 19 * al[1] + 3 * al[2]
    print("  substitute the SLIDE's values into equation 3: %+.3f  (want -1)" % chk)
    print("  substitute the CORRECT values into equation 3: %+.3f  (want -1)" % chk2)

    wt = sum(al[i] * S[i] for i in range(3))
    w, b = wt[:2], wt[2]
    print()
    print("  w = %s,  b = %.4f" % (np.round(w, 6), b))
    print("  so the boundary is  u1 + u2 = %.1f" % (-b / w[0]))
    print("  the deck normalises w to (1,1) and prints b = -10.057;")
    print("  the exact value is %.1f -- -10.057 is what you get by" % (b / w[0]))
    print("  dividing by a 4-dp-rounded w1 instead of the exact 0.125.")
    print()
    print("  every point, scored:")
    for p, y in zip(BLUE + RED, Y8):
        q = np.array(Phi(p), float)
        f = q @ w + b
        tag = "  <- support vector" if abs(abs(f) - 1) < 1e-9 else ""
        print("    %-9s -> %-10s  f = %+6.3f   y = %+d%s"
              % (str(p), "(%d, %d)" % (round(q[0]), round(q[1])), f, y, tag))

    print()
    print("=" * 68)
    print("STEP 4  --  the kernel trick, both routes")
    print("=" * 68)
    rng = np.random.default_rng(0)
    worst = 0.0
    for _ in range(2000):
        x, z = rng.normal(size=2), rng.normal(size=2)
        worst = max(worst, abs(phi_quadratic(x) @ phi_quadratic(z)
                               - poly_kernel(x, z, 2)))
    print("  largest gap between the explicit route and the kernel,")
    print("  over 2000 random pairs: %.3e" % worst)
    x, z = np.array([2.0, 3.0]), np.array([-1.0, 4.0])
    print("  worked:  x=(2,3), z=(-1,4)")
    print("    kernel   (1 + x.z)^2 = (1 + %.0f)^2 = %.0f"
          % (x @ z, poly_kernel(x, z, 2)))
    print("    explicit phi(x).phi(z)          = %.0f"
          % (phi_quadratic(x) @ phi_quadratic(z)))
    print("    the explicit route touched 6 features; the kernel touched 0.")
    print()
    print("  what that saves as the dimension grows:")
    print("     d    degree    explicit features    kernel cost")
    for d, p in ((2, 2), (10, 2), (100, 2), (10, 5), (100, 5)):
        print("  %4d    %4d    %17s    %11d"
              % (d, p, format(math.comb(d + p, p), ","), d))

    print()
    print("=" * 68)
    print("STEP 5  --  Mercer: which functions are allowed")
    print("=" * 68)
    pts = np.array([[0., 0.], [1., 0.], [0., 1.], [1., 1.], [2., 1.]])
    cands = [
        ("linear   x.z",           lambda a, b: a @ b),
        ("poly     (1+x.z)^2",     lambda a, b: (1 + a @ b) ** 2),
        ("rbf      exp(-|x-z|^2)", lambda a, b: math.exp(-((a - b) @ (a - b)))),
        ("BOGUS    x.z - 1",       lambda a, b: a @ b - 1),
        ("BOGUS    sin(x.z)",      lambda a, b: math.sin(a @ b)),
    ]
    print("     candidate                  min eigenvalue   valid kernel?")
    for nm, f in cands:
        e = min_eigenvalue(f, pts)
        print("  %-26s %15.4f   %s"
              % (nm, e, "yes" if e > -1e-9 else "NO"))
    print()
    print("  A negative eigenvalue PROVES no feature map exists, because")
    print("  a matrix of inner products can never have one. The dual then")
    print("  stops being concave and the global-optimum guarantee is gone.")

    print()
    print("=" * 68)
    print("STEP 6  --  gamma is a complexity knob, and it has a cliff")
    print("=" * 68)

    def rings(m, seed):
        g = np.random.default_rng(seed)
        t = g.uniform(0, 2 * math.pi, m); r = g.normal(1.0, 0.22, m)
        a = np.c_[r * np.cos(t), r * np.sin(t)]
        t2 = g.uniform(0, 2 * math.pi, m); r2 = g.normal(2.6, 0.28, m)
        c = np.c_[r2 * np.cos(t2), r2 * np.sin(t2)]
        return np.vstack([a, c]), np.array([-1] * m + [1] * m)

    Xr, Yr = rings(60, 3)
    Xh, Yh = rings(800, 777)
    print("  two concentric rings: 120 training points, 1600 held out")
    print()
    print("     kernel            train     test     SVs")
    rows = []
    m = SVC(kernel="linear", C=1).fit(Xr, Yr)
    rows.append(("linear", m.score(Xr, Yr), m.score(Xh, Yh), len(m.support_)))
    for p in (2, 3):
        m = SVC(kernel="poly", degree=p, coef0=1, C=1).fit(Xr, Yr)
        rows.append(("poly d=%d" % p, m.score(Xr, Yr), m.score(Xh, Yh),
                     len(m.support_)))
    for g in (0.01, 0.1, 1, 10, 100, 1000):
        m = SVC(kernel="rbf", gamma=g, C=1).fit(Xr, Yr)
        rows.append(("rbf g=%g" % g, m.score(Xr, Yr), m.score(Xh, Yh),
                     len(m.support_)))
    for nm, tr, te, ns in rows:
        flag = "   <-- memorised it" if tr > 0.999 and te < 0.7 else ""
        print("  %-16s %8.3f %8.3f %7d%s" % (nm, tr, te, ns, flag))
    best = max(rows, key=lambda r: r[2])
    print()
    print("  best held-out score: %s at %.3f" % (best[0], best[2]))
    print("  The last rbf row has the BEST training accuracy in the table")
    print("  and the worst model in it. Every point became a support")
    print("  vector, which is the warning sign. Watch the held-out column.")


if __name__ == "__main__":
    main()
