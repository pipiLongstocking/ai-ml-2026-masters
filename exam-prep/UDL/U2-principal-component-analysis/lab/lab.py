"""
UDL U2 LAB — PCA from scratch, and what every shortcut costs
============================================================

Twenty minutes. Fill in each TODO, run `python3 lab.py`, read the output.
Check yourself with `python3 lab.py --solution`.

You will rebuild PCA by hand on the unit's own worked example, prove the
variance identity numerically, see what forgetting to centre does, and
measure exactly where randomized and incremental PCA lose accuracy.
"""
import sys
import numpy as np

USE_SOLUTION = "--solution" in sys.argv
if USE_SOLUTION:
    from solution import *

np.set_printoptions(precision=6, suppress=True)
PASS = FAILED = 0


def check(label, got, want, tol=1e-6):
    global PASS, FAILED
    if got is None:
        print(f"  [    ] {label}: not implemented yet"); FAILED += 1; return
    try:
        ok = np.allclose(np.asarray(got, float), np.asarray(want, float), atol=tol)
    except Exception:
        ok = (got == want)
    g = np.round(np.asarray(got, float), 6) if not isinstance(got, (int, bool)) else got
    print(f"  [{'PASS' if ok else 'FAIL'}] {label}: got {g}, want {np.round(np.asarray(want,float),6)}")
    PASS += ok; FAILED += not ok


def safe(fn, *a, **k):
    try:
        r = fn(*a, **k)
        return None if r is None else r
    except Exception:
        return None


def head(t):
    print("\n" + "=" * 70); print("  " + t); print("=" * 70)


# The unit's worked example.
C_SENSOR = np.array([[2., 0., 2.],
                     [0., 4., 3.],
                     [2., 3., 8.]])

# A small 2-D dataset used throughout.
DATA = np.array([[2.5, 2.4], [0.5, 0.7], [2.2, 2.9], [1.9, 2.2], [3.1, 3.0],
                 [2.3, 2.7], [2.0, 1.6], [1.0, 1.1], [1.5, 1.6], [1.1, 0.9]])


# ------------------------------------------------------------------ 1
if not USE_SOLUTION:
    def centre(X):
        """Subtract the column means. Return (Xc, mean)."""
        # TODO
        return None

    def covariance(Xc, ddof=1):
        """Covariance of already-centred data: Xc.T @ Xc / (n - ddof)."""
        # TODO
        return None

    def eig_sorted(S):
        """Eigenvalues and eigenvectors, LARGEST FIRST. Use np.linalg.eigh,
        then sort descending. Flip each vector so its largest-magnitude
        entry is positive (so your signs match the reference)."""
        # TODO
        return None


head("1. THE WORKED EXAMPLE, BY MACHINE")
print("""
  The companion solves this 3x3 covariance by hand. Confirm it.

     C = [[2, 0, 2],
          [0, 4, 3],
          [2, 3, 8]]
""")

r = safe(eig_sorted, C_SENSOR)
if r:
    w, V = r
    print(f"  eigenvalues: {w}")
    print(f"  trace of C = {np.trace(C_SENSOR):.0f},  sum of eigenvalues = {w.sum():.6f}")
    print(f"  det of C   = {np.linalg.det(C_SENSOR):.0f},  product        = {np.prod(w):.6f}\n")
    for i in range(3):
        v = V[:, i]
        small = v / np.abs(v).min()
        print(f"  PC{i+1}  lambda = {w[i]:5.2f}   unit = {v}")
        print(f"       which is {np.round(small,4)} / sqrt({np.round(small@small,4)})")

check("eigenvalues are 10, 3, 1", safe(lambda: eig_sorted(C_SENSOR)[0]), [10., 3., 1.])
check("they sum to the trace", safe(lambda: eig_sorted(C_SENSOR)[0].sum()), 14.)
check("PC1 is (1,2,4)/sqrt(21)",
      safe(lambda: eig_sorted(C_SENSOR)[1][:, 0]), np.array([1., 2., 4.]) / np.sqrt(21))
check("the components are orthogonal",
      safe(lambda: (eig_sorted(C_SENSOR)[1].T @ eig_sorted(C_SENSOR)[1])), np.eye(3))

x = np.array([3., 1., 2.])
if r:
    z = V.T @ x
    print(f"""
  SCORES OF x = (3, 1, 2):  {np.round(z, 6)}
  exact forms: 13/sqrt(21) = {13/np.sqrt(21):.6f},  -5/sqrt(14) = {-5/np.sqrt(14):.6f},
               5/sqrt(6) = {5/np.sqrt(6):.6f}

  SUM OF SQUARED SCORES = {(z**2).sum():.6f}   and   ||x||^2 = {x@x:.0f}

  THAT IS NOT A COINCIDENCE. An orthonormal basis preserves length, so the
  squared scores must add to the squared norm. It is the cheapest possible
  check on an exam, and almost nobody does it.""")
check("PC1 score of (3,1,2)", safe(lambda: (eig_sorted(C_SENSOR)[1].T @ x)[0]), 13/np.sqrt(21))
check("squared scores sum to ||x||^2",
      safe(lambda: ((eig_sorted(C_SENSOR)[1].T @ x) ** 2).sum()), 14.)


# ------------------------------------------------------------------ 2
head("2. CENTRING IS NOT OPTIONAL")
print("""
  The same data, shifted far from the origin. PCA is run twice: once
  correctly, once without centring.
""")

# Shift PERPENDICULAR to the true PC1, so the failure is visible.
SHIFT = np.array([40., -40.])
rc = safe(centre, DATA)
if rc:
    Xc, mu = rc
    S = covariance(Xc)
    w1, V1 = eig_sorted(S)
    Xs = DATA + SHIFT
    S_bad = Xs.T @ Xs / (len(Xs) - 1)          # NOT centred
    w2, V2 = eig_sorted(S_bad)
    dirn = (mu + SHIFT) / np.linalg.norm(mu + SHIFT)
    ang_true = np.degrees(np.arccos(min(1, abs(V1[:, 0] @ V2[:, 0]))))
    ang_mean = np.degrees(np.arccos(min(1, abs(V2[:, 0] @ dirn))))
    print(f"  CORRECT (centred):      PC1 = {V1[:,0]},  explains {100*w1[0]/w1.sum():.2f}%")
    print(f"  WRONG (not centred):    PC1 = {V2[:,0]},  explains {100*w2[0]/w2.sum():.2f}%")
    print(f"\n  direction from origin to the data's mean = {dirn}")
    print(f"  angle between the UNCENTRED PC1 and that direction: {ang_mean:.4f} degrees")
    print(f"  angle between the uncentred PC1 and the TRUE PC1:   {ang_true:.4f} degrees")
    print(f"""
  THE UNCENTRED "PC1" IS THE DIRECTION TO THE MEAN, to within
  {ang_mean:.3f} degrees. It has learned where the data IS, not how it is SHAPED.

  AND IT IS {ang_true:.1f} DEGREES AWAY FROM THE TRUE PC1 -- here, very nearly
  perpendicular to it. The one direction PCA was supposed to find is the
  one direction this answer throws away.

  AND LOOK AT THE VARIANCE EXPLAINED: {100*w2[0]/w2.sum():.2f}%. The number looks
  SPECTACULAR, which is exactly why this mistake survives code review.
  A huge "explained variance" on uncentred data means nothing at all.""")

check("centring gives mean zero", safe(lambda: centre(DATA)[0].mean(axis=0)), [0., 0.])
check("the returned mean is right", safe(lambda: centre(DATA)[1]), [1.81, 1.91])
check("covariance matches numpy",
      safe(lambda: covariance(centre(DATA)[0])), np.cov(DATA.T))


# ------------------------------------------------------------------ 3
if not USE_SOLUTION:
    def project(Xc, V, k):
        """Scores: the first k coordinates in the component basis."""
        # TODO
        return None

    def reconstruct(Z, V, k, mu):
        """Map scores back to the original space (and add the mean back)."""
        # TODO
        return None

    def recon_error(X, Xhat):
        """Mean squared reconstruction error PER POINT."""
        # TODO
        return None


head("3. THE VARIANCE IDENTITY, MEASURED")
print("""
  total variance = variance kept + reconstruction error

  The companion proves this. Here it is as arithmetic.
""")

if rc and safe(project, Xc, V1, 1) is not None:
    tot = np.var(Xc, axis=0).sum()
    print(f"  {'k':>3}  {'variance kept':>16}  {'recon error':>14}  {'sum':>12}")
    print("  " + "-" * 52)
    for k in (1, 2):
        Z = project(Xc, V1, k)
        Xh = reconstruct(Z, V1, k, mu)
        err = recon_error(DATA, Xh)
        kept = np.var(Z, axis=0).sum()
        print(f"  {k:>3}  {kept:>16.8f}  {err:>14.8f}  {kept+err:>12.8f}")
    print(f"\n  total variance of the data = {tot:.8f}\n")
    print("""  EVERY ROW SUMS TO THE SAME NUMBER. That is the whole proof, visible.
  Keeping one more component moves variance from the right column to
  the left and changes nothing else.""")

check("rank-1 error equals the discarded eigenvalue mass",
      safe(lambda: recon_error(DATA, reconstruct(project(Xc, V1, 1), V1, 1, mu))),
      safe(lambda: eig_sorted(covariance(centre(DATA)[0]))[0][1] * 9 / 10))
check("rank-2 reconstruction is exact",
      safe(lambda: recon_error(DATA, reconstruct(project(Xc, V1, 2), V1, 2, mu))), 0.0)


# ------------------------------------------------------------------ 4
if not USE_SOLUTION:
    def pca_via_svd(Xc):
        """Components and eigenvalues from np.linalg.svd of Xc.
        Return (w, V) with w = sv**2 / (n-1), V = Vt.T, signs fixed as before."""
        # TODO
        return None


head("4. THE SVD ROUTE GIVES THE SAME ANSWER")
rs = safe(pca_via_svd, Xc) if rc else None
if rs:
    ws, Vs = rs
    print(f"  eigenvalues from the covariance : {w1}")
    print(f"  eigenvalues from the SVD        : {ws}")
    print(f"  PC1 from the covariance : {V1[:,0]}")
    print(f"  PC1 from the SVD        : {Vs[:,0]}")
    print(f"\n  largest disagreement: {np.max(np.abs(ws-w1)):.2e}")
    print("""
  THEY ARE THE SAME DECOMPOSITION. S = V (Sigma^2/(n-1)) V^T falls straight
  out of substituting the SVD into the covariance.

  SO WHY DO LIBRARIES USE THE SVD? Because forming Xc^T Xc SQUARES the
  condition number. The next block measures that.""")

check("SVD eigenvalues match", safe(lambda: pca_via_svd(Xc)[0]),
      safe(lambda: eig_sorted(covariance(Xc))[0]))
check("SVD PC1 matches", safe(lambda: pca_via_svd(Xc)[1][:, 0]),
      safe(lambda: eig_sorted(covariance(Xc))[1][:, 0]))

if rs:
    print("""
  CONDITIONING, ON A MATRIX WITH NEARLY IDENTICAL COLUMNS.

  The Lauchli matrix has three columns that agree except for a tiny eps
  on the diagonal. Its two small singular values are EXACTLY eps, so the
  covariance's small eigenvalues should be EXACTLY eps^2. We know the
  right answer, so we can see who gets it.
""")
    print(f"  {'eps':>8} {'exact eps^2':>14} {'via SVD':>14} {'via covariance':>18}")
    print("  " + "-" * 58)
    for e in (1e-4, 1e-6, 1e-7, 1e-8, 1e-9):
        A = np.vstack([np.ones(3), e * np.eye(3)])
        sv = np.linalg.svd(A, compute_uv=False)
        wcov = np.sort(np.linalg.eigvalsh(A.T @ A))
        flag = "  <- NEGATIVE" if wcov[0] < 0 else ""
        print(f"  {e:>8.0e} {e**2:>14.3e} {sv[-1]**2:>14.3e} {wcov[0]:>+18.3e}{flag}")
    print("""
  THE SVD IS EXACT IN EVERY ROW. The covariance route tracks it until
  eps = 1e-7 and then returns a NEGATIVE NUMBER -- which cannot be a
  variance, and is the same wrong value no matter how small eps gets.

  WHY: forming Xc^T Xc squares the condition number. Once eps^2 drops
  below the rounding error of the 1's in the matrix, the information is
  gone before the eigenvalue solver ever sees it. No eigenvalue algorithm
  can recover what the multiplication destroyed.

  THIS IS THE WHOLE REASON sklearn's PCA is implemented with an SVD.""")


# ------------------------------------------------------------------ 5
if not USE_SOLUTION:
    def randomized_eigs(Xc, k, p=5, q=0, seed=0):
        """Top-k eigenvalues by randomized SVD:
        Om = random (d, k+p);  Y = Xc @ Om;  repeat q times: Y = Xc @ (Xc.T @ Y);
        Q = qr(Y)[0];  B = Q.T @ Xc;  return svd(B) singular values**2/(n-1), top k."""
        # TODO
        return None


head("5. RANDOMIZED PCA: WHAT THE POWER ITERATIONS BUY")
rs2 = np.random.default_rng(0)
BIG = (rs2.standard_normal((400, 120))
       @ np.diag(np.linspace(10, 0.05, 120))
       @ rs2.standard_normal((120, 120)))
BIG -= BIG.mean(0)
TRUE = np.sort(np.linalg.svd(BIG, compute_uv=False) ** 2)[::-1] / (len(BIG) - 1)

if safe(randomized_eigs, BIG, 10, 5, 0, 1) is not None:
    print("  A 400x120 matrix with a SLOWLY DECAYING spectrum -- the hard case.\n")
    print(f"  {'q':>3}  {'max rel. error, top 10':>24}  {'data sweeps':>12}")
    print("  " + "-" * 44)
    for q in (0, 1, 2, 3, 4):
        est = randomized_eigs(BIG, 10, 5, q, 1)
        e = np.max(np.abs(est - TRUE[:10]) / TRUE[:10])
        print(f"  {q:>3}  {100*e:>23.1f}%  {1+2*q:>12}")
    print("""
  q = 0 IS NOT A ROUNDING ERROR, it is the wrong answer. Libraries default
  to q = 4 or 7 for exactly this reason.

  WHY IT WORKS: (Xc Xc^T)^q Xc has singular values sigma_i^(2q+1), so the
  RATIO between any two is raised to that power. A spectrum that decays
  slowly is forced to decay fast, and the random sketch can then separate
  the top directions.""")

    print("\n  NOW A SPECTRUM WITH A CLEAR GAP:\n")
    GAP = (rs2.standard_normal((400, 120))
           @ np.diag([10.]*5 + [0.1]*115)
           @ rs2.standard_normal((120, 120)))
    GAP -= GAP.mean(0)
    TG = np.sort(np.linalg.svd(GAP, compute_uv=False) ** 2)[::-1] / (len(GAP) - 1)
    for q in (0, 2):
        est = randomized_eigs(GAP, 5, 5, q, 1)
        e = np.max(np.abs(est - TG[:5]) / TG[:5])
        print(f"   q = {q}:  max relative error on the top 5 = {100*e:.3f}%")
    print("""
  WITH A GAP, q = 0 IS ALREADY FINE. So the accuracy of randomized PCA is
  a property of YOUR DATA'S SPECTRUM, not just of k and p. That is the
  part the one-line description never tells you.""")

check("randomized q=4 is within 10% on the top 10",
      safe(lambda: bool(np.max(np.abs(randomized_eigs(BIG, 10, 5, 4, 1) - TRUE[:10])
                               / TRUE[:10]) < 0.10)), True)


# ------------------------------------------------------------------ 6
if not USE_SOLUTION:
    def merge_scatter(TA, muA, nA, TB, muB, nB):
        """Chan's formula. T = TA + TB + outer(d,d)*nA*nB/(nA+nB) where
        d = muB - muA. Return (T, combined mean, combined count)."""
        # TODO
        return None


head("6. WHY INCREMENTAL PCA IS APPROXIMATE (IT IS NOT THE BATCHING)")
rs3 = np.random.default_rng(3)
STREAM = rs3.standard_normal((2000, 40)) @ np.diag(np.linspace(5, 0.2, 40))
STREAM -= STREAM.mean(0)
FW, FV = eig_sorted(np.cov(STREAM.T)) if rc else (None, None)

if FW is not None and safe(merge_scatter, np.zeros((40, 40)), np.zeros(40), 0,
                           np.zeros((40, 40)), np.zeros(40), 1) is not None:
    def batched_exact(bs):
        T = np.zeros((40, 40)); mu_ = np.zeros(40); n_ = 0
        for s in range(0, len(STREAM), bs):
            blk = STREAM[s:s+bs]
            m = blk.mean(0); nb = len(blk)
            Tb = (blk - m).T @ (blk - m)
            T, mu_, n_ = merge_scatter(T, mu_, n_, Tb, m, nb)
        return T / (n_ - 1)

    def truncated(bs, k):
        U = S_ = None; mu_ = np.zeros(40); n_ = 0
        for s in range(0, len(STREAM), bs):
            blk = STREAM[s:s+bs]; nb = len(blk); m = blk.mean(0); d = m - mu_
            nm = (mu_ * n_ + m * nb) / (n_ + nb)
            M = (blk - m) if U is None else np.vstack(
                [S_[:, None] * U, blk - m,
                 (np.sqrt(n_ * nb / (n_ + nb)) * d)[None, :]])
            _, sv, Vt = np.linalg.svd(M, full_matrices=False)
            U, S_ = Vt[:k], sv[:k]; mu_ = nm; n_ += nb
        return U, S_, n_

    print(f"  {'batch':>7}  {'FULL covariance':>22}  {'top-10 truncated':>22}")
    print("  " + "-" * 56)
    for bs in (50, 200, 1000):
        Ce = batched_exact(bs)
        we, Ve = eig_sorted(Ce)
        a1 = np.degrees(np.arccos(min(1, abs(Ve[:, 0] @ FV[:, 0]))))
        U, S_, n_ = truncated(bs, 10)
        a2 = np.degrees(np.arccos(min(1, abs(U[0] @ FV[:, 0]))))
        print(f"  {bs:>7}  {a1:>19.6f} deg  {a2:>19.6f} deg")
    print("""
  READ THE TWO COLUMNS. Accumulating the FULL covariance in batches is
  EXACT -- those numbers are floating-point noise, not error. A covariance
  is a SUM, and Chan's merge formula is algebra, not approximation.

  THE ERROR IS ALL IN THE SECOND COLUMN, and it comes from keeping only
  the top 10 directions between batches and DISCARDING the rest. That
  truncation is what holds memory at O(d*k) instead of O(d^2) -- it is
  the point of the method AND the source of its error.

  NOTE ALSO that the truncated column IMPROVES with larger batches,
  because there are fewer truncations in total. Two dials, not one.""")

check("merge_scatter is exact on a split dataset",
      safe(lambda: batched_exact(200)), np.cov(STREAM.T))


# ------------------------------------------------------------------ 7
if not USE_SOLUTION:
    def explained_ratio(w):
        """Fraction of total variance per eigenvalue."""
        # TODO
        return None

    def n_components_for(w, threshold):
        """Smallest k whose cumulative explained variance reaches threshold."""
        # TODO
        return None


head("7. CHOOSING k IS A DECISION, NOT A DISCOVERY")
if safe(explained_ratio, np.array([10., 3., 1.])) is not None:
    lam = np.array([10., 3., 1.])
    ratio = explained_ratio(lam)
    print(f"  eigenvalues        {lam}")
    print(f"  explained ratio    {np.round(ratio,6)}")
    print(f"  cumulative         {np.round(np.cumsum(ratio),6)}\n")
    for th in (0.70, 0.80, 0.90, 0.95, 0.99):
        print(f"  threshold {th:.0%}  ->  keep {n_components_for(lam, th)} component(s)")
    print("""
  THE DATA NEVER CHANGED. Only the threshold did, and it moved the answer
  from one component to all three. There is no k hiding in the eigenvalues
  waiting to be discovered -- there is only a trade you have to make.

  THE ONLY RULE WITH A DEFENSIBLE CRITERION is to try several k and measure
  the task you actually care about. Every other rule is a heuristic that
  saves you that compute.""")

check("explained ratio of (10,3,1)", safe(explained_ratio, np.array([10., 3., 1.])),
      [10/14, 3/14, 1/14])
check("90% needs 2 components",
      safe(n_components_for, np.array([10., 3., 1.]), 0.90), 2)
check("95% needs 3 components",
      safe(n_components_for, np.array([10., 3., 1.]), 0.95), 3)
check("71% needs 1 component",
      safe(n_components_for, np.array([10., 3., 1.]), 0.71), 1)


# ------------------------------------------------------------------ done
head(f"{PASS} passed, {FAILED} failed")
if FAILED and not USE_SOLUTION:
    print("""
  Fill in the TODOs above, then run again.
  Stuck? `python3 lab.py --solution` runs the reference answers.
""")
