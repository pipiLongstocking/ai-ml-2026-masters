"""
ML L16 lab (SOLUTION) -- SVM I: margins, duality and the soft margin.

All three TODOs filled in. Run the file, and read every block of output
against the companion. Everything here is numpy only, except the final
cross-check which uses scikit-learn to confirm your hand-rolled answers.

    python3 lab.py
"""
import numpy as np
from itertools import combinations

np.set_printoptions(suppress=True, precision=4)

# ---------------------------------------------------------------- data
# The deck's example (slides 36-40). Two features; labels are +/- 1.
PTS = np.array([[0, 1], [-1, 3], [1, 3], [-1, 4], [1, 4],
                [-1, 0], [1, 0], [0, -1]], float)
LAB = np.array([-1, 1, 1, 1, 1, -1, -1, -1], float)
SV_IDX = [0, 1, 2]              # the deck tells us which three are support vectors


# =====================================================================
# TODO 1 -- the margin, from w alone.
#
# Under the canonical scaling the two margin planes are w.x + b = +1 and
# w.x + b = -1, and the companion derives (Section 2) that the distance
# between them is 2 / ||w||.
#
# Return that number. One line.
# =====================================================================
def margin_width(w):
    return 2.0 / np.linalg.norm(w)


# =====================================================================
# TODO 2 -- solve the dual for the alphas.
#
# For each support vector i the margin condition holds with equality, so
#     sum_j  alpha_j * y_j * <x_i, x_j>  =  y_i
# which is a square linear system A @ alpha = y_sv, where
#     A[i][j] = y_sv[j] * dot(x_sv[i], x_sv[j])
#
# `xs` already has the bias feature appended (a column of ones), exactly
# as the deck does -- so there is no separate b to solve for, and the
# constraint sum(alpha*y)=0 does NOT apply here. See the companion's
# watchout in Section 6.
#
# Build A, then return np.linalg.solve(A, ys).
# =====================================================================
def solve_alphas(xs, ys):
    A = np.array([[ys[j] * xs[i] @ xs[j] for j in range(len(xs))]
                  for i in range(len(xs))])
    return np.linalg.solve(A, ys)


# =====================================================================
# TODO 3 -- the hinge loss / slack variable.
#
#     xi_i = max(0, 1 - y_i * f(x_i))        where f(x) = w.x + b
#
# Return an array of xi, one per row of X. Vectorised, one line.
# =====================================================================
def hinge(X, Y, w, b):
    return np.maximum(0.0, 1.0 - Y * (X @ w + b))


# ----------------------------------------------------- helpers (given)
def brute_force_optimum(P, L):
    """Enumerate every boundary pinned by three points; keep the best feasible one."""
    best = None
    for combo in combinations(range(len(P)), 3):
        M = np.array([[L[i] * P[i][0], L[i] * P[i][1], L[i]] for i in combo])
        if abs(np.linalg.det(M)) < 1e-9:
            continue
        sol = np.linalg.solve(M, np.ones(3))
        w, b = sol[:2], sol[2]
        if np.all(L * (P @ w + b) >= 1 - 1e-9):
            n = w @ w
            if best is None or n < best[0] - 1e-12:
                best = (n, w, b, combo)
    return best


def main():
    print("=" * 70)
    print("STEP 1  --  solve the deck's example by hand")
    print("=" * 70)
    xs = np.hstack([PTS[SV_IDX], np.ones((3, 1))])      # append the bias feature
    ys = LAB[SV_IDX]
    print("  support vectors, with the bias feature appended:")
    for x, y in zip(xs, ys):
        print("    %-14s  y = %+d" % (x.astype(int), y))

    al = solve_alphas(xs, ys)
    print("\n  alphas  =", np.round(al, 4))
    print("  the deck says 3.5, 0.75, 0.75")

    w3 = (al * ys) @ xs
    w, b = w3[:2], w3[2]
    print("\n  w (bias folded in) =", np.round(w3, 4))
    print("  so  w = %s   b = %.4f" % (np.round(w, 4), b))
    print("  boundary:  %g*x + %g*y %+g = 0   ->   y = %g"
          % (w[0], w[1], b, -b / w[1]))
    print("  margin width = %.4f" % margin_width(w))

    print("\n  Now check the constraint you may have memorised:")
    print("    sum(alpha * y) = %.4f" % float(al @ ys))
    print("    It is NOT zero -- and nothing is wrong. That constraint comes")
    print("    from differentiating w.r.t. b, and here b was folded into w,")
    print("    so there is no separate b to differentiate. See Section 6.")

    print("\n" + "=" * 70)
    print("STEP 2  --  check every point, and confirm optimality")
    print("=" * 70)
    marg = LAB * (PTS @ w + b)
    print("  point        y     f(x)    y*f(x)   status")
    for p, y, m in zip(PTS, LAB, marg):
        st = "SUPPORT VECTOR" if abs(m - 1) < 1e-9 else "slack, alpha = 0"
        print("  (%+.0f,%+.0f)    %+d   %+6.2f   %+6.2f   %s"
              % (p[0], p[1], y, p @ w + b, m, st))
    print("\n  every margin >= 1 :", bool(np.all(marg >= 1 - 1e-9)))
    print("  support vectors   :", int(np.sum(np.abs(marg - 1) < 1e-9)))

    n, bw, bb, combo = brute_force_optimum(PTS, LAB)
    print("\n  brute force over every boundary pinned by three points:")
    print("    best w = %s,  b = %.4f,  ||w||^2 = %.4f"
          % (np.round(bw, 4), bb, n))
    print("    active set =", [tuple(PTS[i].astype(int)) for i in combo])
    print("    matches your answer:",
          bool(np.allclose(bw, w, atol=1e-6) and abs(bb - b) < 1e-6))

    print("\n" + "=" * 70)
    print("STEP 3  --  the sparsity claim, tested")
    print("=" * 70)
    from sklearn.svm import SVC

    def fit(P, L):
        m = SVC(kernel="linear", C=1e7).fit(P, L)
        return m.coef_[0], m.intercept_[0]

    w0, b0 = fit(PTS, LAB)
    print("  all 8 points        ->  w = %s  b = %+.4f" % (np.round(w0, 3), b0))
    w1, b1 = fit(PTS[SV_IDX], LAB[SV_IDX])
    print("  the 3 SVs only      ->  w = %s  b = %+.4f   same: %s"
          % (np.round(w1, 3), b1, np.allclose(w0, w1, atol=1e-3)))
    print("\n  dropping each NON-support point in turn:")
    for i in range(len(PTS)):
        if i in SV_IDX:
            continue
        keep = [j for j in range(len(PTS)) if j != i]
        wi, bi = fit(PTS[keep], LAB[keep])
        print("    drop (%+.0f,%+.0f)  ->  unchanged: %s"
              % (PTS[i][0], PTS[i][1],
                 np.allclose(w0, wi, atol=1e-3) and abs(b0 - bi) < 1e-3))
    print("\n  and dropping a REAL support vector:")
    for i in SV_IDX:
        keep = [j for j in range(len(PTS)) if j != i]
        wi, bi = fit(PTS[keep], LAB[keep])
        print("    drop (%+.0f,%+.0f)  ->  w = %s  b = %+.4f   unchanged: %s"
              % (PTS[i][0], PTS[i][1], np.round(wi, 3), bi,
                 np.allclose(w0, wi, atol=1e-3) and abs(b0 - bi) < 1e-3))

    print("\n" + "=" * 70)
    print("STEP 4  --  slack variables: three zones, not two")
    print("=" * 70)
    rng = np.random.default_rng(4)
    nn = 40
    X = np.vstack([rng.normal([-1.8, 0], 0.62, (nn, 2)),
                   rng.normal([1.8, 0], 0.62, (nn, 2))])
    Y = np.array([-1.0] * nn + [1.0] * nn)
    X[1] = [1.7, 0.5]; X[5] = [1.2, -0.7]            # four planted
    X[nn + 2] = [-1.7, 0.4]; X[nn + 6] = [-1.3, -0.5]   # wrong-side points

    m = SVC(kernel="linear", C=1.0).fit(X, Y)
    wS, bS = m.coef_[0], m.intercept_[0]
    xi = hinge(X, Y, wS, bS)
    print("  80 points, 4 of them planted deep in the wrong class, C = 1\n")
    print("    xi = 0        (correct, outside the margin) : %3d" % int((xi <= 1e-9).sum()))
    print("    0 < xi <= 1   (correct, INSIDE the margin)  : %3d"
          % int(((xi > 1e-9) & (xi <= 1)).sum()))
    print("    xi > 1        (genuinely misclassified)     : %3d" % int((xi > 1).sum()))
    print("\n    total sum of xi = %.4f" % xi.sum())
    print("    objective 0.5||w||^2 + C*sum(xi) = %.4f + %.4f = %.4f"
          % (0.5 * wS @ wS, xi.sum(), 0.5 * wS @ wS + xi.sum()))
    print("\n  Note the middle row. Those points are classified CORRECTLY and")
    print("  still charged, because the penalty starts at the margin edge, not")
    print("  at the boundary. Counting 'xi > 0' as errors overstates them by")
    print("  %d here." % int(((xi > 1e-9) & (xi <= 1)).sum()))

    print("\n" + "=" * 70)
    print("STEP 5  --  what C actually buys")
    print("=" * 70)
    print("      C      margin   SVs   train errors   sum(xi)")
    first = last = None
    for Cv in (0.01, 0.1, 1, 10, 100, 1000):
        mm = SVC(kernel="linear", C=Cv).fit(X, Y)
        ww, bbv = mm.coef_[0], mm.intercept_[0]
        xx = hinge(X, Y, ww, bbv)
        err = int((mm.predict(X) != Y).sum())
        row = (Cv, margin_width(ww), len(mm.support_), err, xx.sum())
        if first is None:
            first = row
        last = row
        print("  %7.2f  %8.3f  %4d   %10d  %8.2f" % row)
    print("""
  The margin collapses from %.2f to %.2f and the support vectors fall from
  %d to %d -- but the error count never moves off %d. Those four planted
  points sit so deep in the wrong class that no straight line rescues
  them, so here C cannot buy accuracy however high you push it.

  Now the other regime: genuinely overlapping clusters, where the
  violating points ARE rescuable by a tighter boundary.""" % (
        first[1], last[1], first[2], last[2], last[3]))
    rng2 = np.random.default_rng(9)
    X2 = np.vstack([rng2.normal([-0.75, 0], 0.95, (nn, 2)),
                    rng2.normal([0.75, 0], 0.95, (nn, 2))])
    Y2 = np.array([-1.0] * nn + [1.0] * nn)
    print("\n      C      margin   SVs   train errors")
    for Cv in (0.01, 0.1, 1, 10, 100, 1000):
        mm = SVC(kernel="linear", C=Cv).fit(X2, Y2)
        print("  %7.2f  %8.3f  %4d   %10d"
              % (Cv, margin_width(mm.coef_[0]), len(mm.support_),
                 int((mm.predict(X2) != Y2).sum())))
    print("""
  Here the errors DO fall as C rises. So 'large C means fewer training
  errors' is conditional, not automatic: C always trades margin width
  against total slack, but whether that purchases ACCURACY depends on
  whether a tighter boundary can rescue the violating points at all.""")


if __name__ == "__main__":
    main()
