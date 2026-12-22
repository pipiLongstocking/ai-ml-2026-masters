"""
UDL Unit 3 -- Kernel PCA, ICA, CCA and LLE
==========================================

Five methods, one hour. Fill in each TODO and run:

    python3 lab.py              # your version
    python3 lab.py --solution   # the worked answers

Every check prints PASS or FAIL. With nothing filled in you should see
0 passed and every check FAILing -- that is correct, and it is how you
know the checks are actually testing your code.
"""
import sys, numpy as np

SOLUTION = "--solution" in sys.argv
np.set_printoptions(precision=6, suppress=True)

# ===================================================================
#  PART 1 -- THE KERNEL TRICK
# ===================================================================

def phi2(x):
    """Degree-2 polynomial feature map in 2-D.

    Return the 3-vector (x1^2, sqrt(2)*x1*x2, x2^2) as a numpy array.
    The sqrt(2) is not decoration: it is exactly what makes the dot
    product of two feature vectors equal (x.y)^2.
    """
    if SOLUTION:
        return np.array([x[0]**2, np.sqrt(2)*x[0]*x[1], x[1]**2])
    # TODO: build and return the 3-vector described above.
    pass


def poly_kernel(x, y, degree=2, c=0.0):
    """The polynomial kernel: (x.y + c)^degree.

    One dot product and one power -- no feature vectors anywhere.
    """
    if SOLUTION:
        return (np.dot(x, y) + c)**degree
    # TODO: return (x dot y + c) raised to `degree`.
    pass


def rbf_kernel_matrix(X, gamma):
    """The n-by-n RBF kernel matrix: K[i,j] = exp(-gamma * ||xi - xj||^2).

    X has shape (n, d). Return shape (n, n).
    Hint: squared distances with broadcasting --
          ((X[:,None,:] - X[None,:,:])**2).sum(-1)
    """
    if SOLUTION:
        D = ((X[:, None, :] - X[None, :, :])**2).sum(-1)
        return np.exp(-gamma * D)
    # TODO: build the squared-distance matrix, then exponentiate.
    pass


def centre_kernel(K):
    """Centre a kernel matrix in feature space.

        Ktilde = K - 1n K - K 1n + 1n K 1n

    where 1n is the n-by-n matrix with every entry 1/n.
    After this every row and column of the result sums to zero.
    """
    if SOLUTION:
        n = len(K)
        one = np.ones((n, n)) / n
        return K - one @ K - K @ one + one @ K @ one
    # TODO: build `one`, then apply the four-term formula.
    pass


def kernel_pca(X, gamma, k=2):
    """Full kernel PCA. Return (scores, eigenvalues).

    1. K = rbf_kernel_matrix(X, gamma)
    2. Kt = centre_kernel(K)
    3. eigendecompose Kt (np.linalg.eigh), sort DESCENDING
    4. alpha_j = v_j / sqrt(lambda_j)          (the normalisation)
    5. scores = Kt @ alpha        -- shape (n, k)

    Return scores and the full sorted eigenvalue array.
    """
    if SOLUTION:
        Kt = centre_kernel(rbf_kernel_matrix(X, gamma))
        w, V = np.linalg.eigh(Kt)
        i = np.argsort(w)[::-1]
        w, V = w[i], V[:, i]
        A = V[:, :k] / np.sqrt(np.maximum(w[:k], 1e-12))
        return Kt @ A, w
    # TODO: the five steps above.
    pass


# ===================================================================
#  PART 2 -- INDEPENDENT COMPONENT ANALYSIS
# ===================================================================

def excess_kurtosis(z):
    """E[(z-mu)^4] / (E[(z-mu)^2])^2  -  3.

    Zero for a Gaussian, -1.2 for a uniform, +3 for a Laplace.
    """
    if SOLUTION:
        c = z - z.mean()
        return (c**4).mean() / ((c**2).mean()**2) - 3
    # TODO: centre, then take the ratio of the 4th to the squared 2nd moment,
    #       and subtract 3.
    pass


def fourth_order_dependence(Z):
    """E[x^2 y^2] - E[x^2] E[y^2] for a 2-column array Z.

    Zero when the two columns are fourth-order independent. This is the
    statistic that stays at zero for Gaussians under every rotation and
    does NOT for anything else.
    """
    if SOLUTION:
        x, y = Z[:, 0], Z[:, 1]
        return (x**2 * y**2).mean() - (x**2).mean() * (y**2).mean()
    # TODO: one line.
    pass


def whiten(X):
    """Centre X and transform it to have identity covariance.

    Using the eigendecomposition C = E D E^T of the covariance:
        W = E @ diag(D ** -0.5) @ E.T
        Z = Xc @ W
    Return (Z, W).
    """
    if SOLUTION:
        Xc = X - X.mean(0)
        C = np.cov(Xc.T)
        d, E = np.linalg.eigh(C)
        W = E @ np.diag(d**-0.5) @ E.T
        return Xc @ W, W
    # TODO: centre, covariance, eigh, build W, apply it.
    pass


def fastica_one(Z, w0, iters=300):
    """One FastICA component, with g = tanh.

        wx = Z @ w
        w+ = mean(Z * tanh(wx)[:,None], axis=0) - mean(1 - tanh(wx)**2) * w
        w  = w+ / ||w+||

    Start from w0 (normalise it first). Stop early when |w.w_new| is
    within 1e-12 of 1. Return the unit vector w.
    """
    if SOLUTION:
        w = w0 / np.linalg.norm(w0)
        for _ in range(iters):
            wx = Z @ w
            g = np.tanh(wx)
            gp = 1 - g**2
            wn = (Z * g[:, None]).mean(0) - gp.mean() * w
            wn /= np.linalg.norm(wn)
            if abs(abs(wn @ w) - 1) < 1e-12:
                return wn
            w = wn
        return w
    # TODO: the fixed-point iteration above.
    pass


# ===================================================================
#  PART 3 -- CANONICAL CORRELATION ANALYSIS
# ===================================================================

def inv_sqrt(M):
    """M^(-1/2) for a symmetric positive-definite M, via eigh."""
    if SOLUTION:
        w, V = np.linalg.eigh(M)
        return V @ np.diag(w**-0.5) @ V.T
    # TODO: eigh, invert the square roots of the eigenvalues, reassemble.
    pass


def cca(X, Y):
    """Canonical correlation analysis. Return (rhos, A, B).

    1. centre both views
    2. Sxx = cov(X), Syy = cov(Y), Sxy = X.T @ Y / (n-1)
    3. M = Sxx^(-1/2) @ Sxy @ Syy^(-1/2)
    4. U, s, Vt = svd(M)
    5. rhos = s;  A = Sxx^(-1/2) @ U;  B = Syy^(-1/2) @ Vt.T
    """
    if SOLUTION:
        n = len(X)
        X = X - X.mean(0); Y = Y - Y.mean(0)
        Sxx = np.cov(X.T); Syy = np.cov(Y.T); Sxy = X.T @ Y / (n - 1)
        iX, iY = inv_sqrt(Sxx), inv_sqrt(Syy)
        U, s, Vt = np.linalg.svd(iX @ Sxy @ iY)
        return s, iX @ U, iY @ Vt.T
    # TODO: the five steps above.
    pass


# ===================================================================
#  PART 4 -- LOCALLY LINEAR EMBEDDING
# ===================================================================

def lle_weights(X, k, reg=1e-3):
    """Step 2 of LLE: the local reconstruction weights.

    For each point i:
        nb  = indices of its k nearest neighbours (exclude itself)
        Z   = X[nb] - X[i]                      (neighbour offsets)
        G   = Z @ Z.T                           (local Gram matrix)
        G  += eye(k) * reg * trace(G)           (regularize)
        w   = solve(G, ones(k));  w /= w.sum()  (the sum-to-one constraint)
    Return the full (n, n) weight matrix.
    """
    if SOLUTION:
        n = len(X)
        D = ((X[:, None, :] - X[None, :, :])**2).sum(-1)
        np.fill_diagonal(D, np.inf)
        nb = np.argsort(D, 1)[:, :k]
        W = np.zeros((n, n))
        for i in range(n):
            Z = X[nb[i]] - X[i]
            G = Z @ Z.T
            G = G + np.eye(k) * reg * np.trace(G)
            w = np.linalg.solve(G, np.ones(k))
            W[i, nb[i]] = w / w.sum()
        return W
    # TODO: distances, neighbours, then the per-point closed form.
    pass


def lle_embed(W, d=2):
    """Step 3 of LLE: the embedding.

        M = (I - W).T @ (I - W)
    Take the eigenvectors of M with the SMALLEST eigenvalues, DISCARD
    the very smallest (it is the constant vector), and return the next
    d of them as an (n, d) array.
    """
    if SOLUTION:
        n = len(W)
        A = np.eye(n) - W
        M = A.T @ A
        w, V = np.linalg.eigh(M)
        idx = np.argsort(w)[1:d + 1]
        return V[:, idx]
    # TODO: build M, eigh, skip index 0, take the next d columns.
    pass


# ===================================================================
#  EXPERIMENTS
# ===================================================================

def safe(fn, *a, **kw):
    try:
        return fn(*a, **kw)
    except Exception:
        return None

PASS = FAILED = 0
def check(label, cond):
    global PASS, FAILED
    try:
        cond = cond is not None and bool(cond)
    except Exception:
        cond = False
    if cond is True:
        PASS += 1; print(f"    PASS  {label}")
    else:
        FAILED += 1; print(f"    FAIL  {label}")

def close(a, b, tol=1e-6):
    if a is None or b is None: return False
    try: return bool(np.allclose(np.asarray(a,float), np.asarray(b,float), atol=tol))
    except Exception: return False


print(__doc__)
rng = np.random.default_rng(7)

# ---- 1. the kernel trick -------------------------------------------
print("\n" + "="*68)
print("1. THE KERNEL TRICK -- the same number, two ways")
print("="*68)
a = np.array([1.0, 2.0]); b = np.array([3.0, -1.0])
pa, pb = safe(phi2, a), safe(phi2, b)
explicit = None if pa is None or pb is None else float(np.dot(pa, pb))
kern = safe(poly_kernel, a, b, 2, 0.0)
def f1(v): return "--" if v is None else (f"{float(v):.6f}" if np.ndim(v)==0 else str(np.asarray(v)))
print(f"  phi(a)                  = {f1(pa)}")
print(f"  phi(b)                  = {f1(pb)}")
print(f"  explicit phi(a).phi(b)  = {f1(explicit)}")
print(f"  kernel  (a.b)^2         = {f1(kern)}")
check("phi2 gives (1, 2*sqrt2, 4)", close(pa, [1, 2*np.sqrt(2), 4]))
check("the explicit dot product is 1", close(explicit, 1.0))
check("the kernel agrees with it", close(explicit, kern))
print("""
  You just computed a dot product in a 3-dimensional space using only
  2-dimensional arithmetic. Scale that up: for a 100-D input at degree 10
  the feature space has 42,634,215,112,710 dimensions and the kernel still
  costs one dot product.""")

# ---- 2. kernel PCA -------------------------------------------------
print("\n" + "="*68)
print("2. KERNEL PCA -- and the hyper-parameter that decides everything")
print("="*68)
n = 200
t = rng.uniform(0, 2*np.pi, n)
inner = np.stack([np.cos(t[:100]), np.sin(t[:100])], 1) + rng.normal(0, .08, (100, 2))
outer = np.stack([np.cos(t[100:])*3, np.sin(t[100:])*3], 1) + rng.normal(0, .14, (100, 2))
X2 = np.vstack([inner, outer]); y2 = np.r_[np.zeros(100), np.ones(100)]

K = safe(rbf_kernel_matrix, X2, 0.3)
Kt = safe(centre_kernel, K) if K is not None else None
if K is not None:
    print(f"  mean of K before centring  = {K.mean():.6f}")
    check("K has ones on the diagonal", close(np.diag(K), np.ones(len(K))))
else:
    check("K has ones on the diagonal", False)
if Kt is not None:
    print(f"  mean of K after centring   = {Kt.mean():.3e}")
    print(f"  largest |column sum|       = {np.abs(Kt.sum(0)).max():.3e}")
    check("every column of the centred K sums to zero",
          close(np.abs(Kt.sum(0)).max(), 0.0, tol=1e-9))
else:
    check("every column of the centred K sums to zero", False)

def sep(z):
    return abs(z[y2 == 0].mean() - z[y2 == 1].mean()) / np.sqrt(z.var())

Xc = X2 - X2.mean(0)
wl, Vl = np.linalg.eigh(np.cov(Xc.T)); il = np.argsort(wl)[::-1]
lin = sep(Xc @ Vl[:, il[0]])
print(f"\n  linear PCA separation      = {lin:.4f}")
print("\n  gamma    top eigenvalue    separation")
seps = {}
for g in (0.05, 0.3, 1.0):
    r = safe(kernel_pca, X2, g, 2)
    if r is None:
        print(f"  {g:>5}        --              --"); continue
    sc, ev = r
    seps[g] = sep(sc[:, 0])
    print(f"  {g:>5}   {ev[0]:>12.4f}      {seps[g]:>8.4f}")
check("kernel PCA at gamma=0.3 separates them (> 1.5)", seps.get(0.3, 0) > 1.5)
check("...and beats linear PCA by more than 100x",
      seps.get(0.3, 0) > 100 * lin)
check("gamma=0.05 is nearly as useless as linear (< 0.1)", 0 < seps.get(0.05, 9) < 0.1)
check("gamma=1.0 is also useless (< 0.2)", 0 < seps.get(1.0, 9) < 0.2)
if len(seps) == 3:
    print(f"""
  READ THE THREE NUMBERS. Linear PCA scores {lin:.4f} -- zero, as the geometry
  demands. Kernel PCA scores {seps[0.05]:.4f}, {seps[0.3]:.4f} and {seps[1.0]:.4f}.
  Two of those three are useless. The method did not separate the circles;
  a CORRECTLY TUNED kernel did. A 20x change in one number moved the result
  by a factor of {seps[0.3]/max(seps[0.05],1e-9):.0f}. Never report "kernel PCA
  works" without saying at which gamma.""")

# ---- 3. the centring you must not skip -----------------------------
print("\n" + "="*68)
print("3. WHAT SKIPPING THE CENTRING COSTS")
print("="*68)
if K is not None and Kt is not None:
    eu = np.sort(np.linalg.eigvalsh(K))[::-1]
    ec = np.sort(np.linalg.eigvalsh(Kt))[::-1]
    print(f"  top 3 eigenvalues, UNcentred : {eu[:3]}")
    print(f"  top 3 eigenvalues, centred   : {ec[:3]}")
    print(f"  ratio of the top eigenvalue  : {eu[0]/ec[0]:.3f}")
    check("the uncentred top eigenvalue is inflated (ratio > 2)", eu[0]/ec[0] > 2)
    print("""
  The uncentred top component is largely describing WHERE the data sits in
  feature space, not how it varies -- exactly what an uncentred linear PCA
  would do. This is the most common kernel PCA bug there is.""")
else:
    check("the uncentred top eigenvalue is inflated (ratio > 2)", False)

# ---- 4. why Gaussians are impossible -------------------------------
print("\n" + "="*68)
print("4. WHY ICA CANNOT SEPARATE TWO GAUSSIANS")
print("="*68)
m = 120000
r2 = np.random.default_rng(11)
G = r2.standard_normal((m, 2))
U = r2.uniform(-np.sqrt(3), np.sqrt(3), (m, 2))
print("                     rotated 0 deg   rotated 25 deg   rotated 45 deg")
got = {}
for name, D in (("two GAUSSIANS", G), ("two UNIFORMS", U)):
    vals = []
    for th in (0, 25, 45):
        c, s = np.cos(np.radians(th)), np.sin(np.radians(th))
        Z = D @ np.array([[c, -s], [s, c]]).T
        v = safe(fourth_order_dependence, Z)
        vals.append(v)
    got[name] = vals
    cells = "".join(f"{('%+.4f'%v) if v is not None else '--':>16}" for v in vals)
    print(f"  {name:<16}{cells}")
gv, uv = got["two GAUSSIANS"], got["two UNIFORMS"]
check("the Gaussian statistic stays at zero under rotation",
      all(v is not None and abs(v) < 0.02 for v in gv))
check("the uniform statistic does NOT",
      uv[2] is not None and abs(uv[2]) > 0.4)
if all(v is not None for v in gv + uv):
    print(f"""
  THE GAUSSIAN ROW MOVES BY {max(gv)-min(gv):.4f}; THE UNIFORM ROW BY {max(uv)-min(uv):.4f}.
  The Gaussian's joint density depends only on ||s||, so it is rotationally
  symmetric: A and A@R produce IDENTICALLY distributed data for every rotation
  R. There is no best answer for ICA to find -- not a hard search, no answer.
  The uniform has corners, so rotation is detectable, and ICA can work.""")

# ---- 5. kurtosis and the CLT ---------------------------------------
print("\n" + "="*68)
print("5. MIXING MAKES THINGS GAUSSIAN -- the engine of ICA")
print("="*68)
r3 = np.random.default_rng(3)
T = 20000
s1 = np.sign(np.sin(np.linspace(0, 160, T)))
s2 = r3.uniform(-1, 1, T)
S = np.stack([s1, s2], 1); S = (S - S.mean(0)) / S.std(0)
A = np.array([[1.0, 0.7], [0.45, 1.0]])
Xm = S @ A.T
ks = [safe(excess_kurtosis, S[:, j]) for j in range(2)]
kx = [safe(excess_kurtosis, Xm[:, j]) for j in range(2)]
def fmt(v): return "  ".join("--" if x is None else f"{x:+.4f}" for x in v)
print(f"  kurtosis of the SOURCES  : {fmt(ks)}")
print(f"  kurtosis of the MIXTURES : {fmt(kx)}")
check("the square wave has kurtosis -2 (the theoretical minimum)",
      close(ks[0], -2.0, tol=0.01))
check("the uniform has kurtosis -1.2", close(ks[1], -1.2, tol=0.02))
check("mixing moved BOTH kurtoses toward zero",
      all(k is not None and s is not None and abs(k) < abs(s)
          for k, s in zip(kx, ks)))
if all(v is not None for v in ks + kx):
    print(f"""
  The square wave went from {ks[0]:+.4f} to {kx[0]:+.4f}: mixing destroyed
  {100*(1-abs(kx[0])/abs(ks[0])):.0f}% of its distance from Gaussian. That is the Central Limit
  Theorem, and ICA is simply the act of undoing it: among all linear
  combinations of the mixtures, the LEAST Gaussian ones are the sources.""")

# ---- 6. a full ICA -------------------------------------------------
print("\n" + "="*68)
print("6. SEPARATING THE SOURCES")
print("="*68)
Z = safe(whiten, Xm)
if Z is not None:
    Zw, _ = Z
    print(f"  covariance after whitening:\n{np.cov(Zw.T)}")
    check("whitening gives identity covariance", close(np.cov(Zw.T), np.eye(2), tol=1e-8))
    w1 = safe(fastica_one, Zw, np.array([1.0, 0.0]))
    if w1 is not None:
        w2 = np.array([-w1[1], w1[0]])
        Y = np.stack([Zw @ w1, Zw @ w2], 1)
        C = np.abs(np.corrcoef(np.hstack([S, Y]).T)[:2, 2:])
        print(f"\n  |correlation| between true sources and recovered:\n{C}")
        print(f"  best match per source: {C.max(1)}")
        check("both sources recovered above 0.99", bool((C.max(1) > 0.99).all()))
        check("each recovered signal matches exactly ONE source",
              bool((C.min(1) < 0.05).all()))
        print(f"""
  Recovered kurtoses: {excess_kurtosis(Y[:,0]):+.4f}, {excess_kurtosis(Y[:,1]):+.4f}
  -- the sources' values, restored.

  NOTE which recovered signal matched which source, and the signs. Both are
  arbitrary: ICA returns sources UP TO PERMUTATION AND SCALING, because
  a_ij * s_j = (a_ij/c)(c*s_j) for any c, and permuting s and A's columns
  together leaves x = As unchanged. You cannot ask ICA for "component 1".""")
    else:
        check("both sources recovered above 0.99", False)
        check("each recovered signal matches exactly ONE source", False)
else:
    for lbl in ("whitening gives identity covariance",
                "both sources recovered above 0.99",
                "each recovered signal matches exactly ONE source"):
        check(lbl, False)

# ---- 7. CCA --------------------------------------------------------
print("\n" + "="*68)
print("7. TWO VIEWS, ONE LATENT CAUSE")
print("="*68)
r4 = np.random.default_rng(5); nc = 4000
z1 = r4.standard_normal(nc); z2 = r4.standard_normal(nc)
Xv = np.stack([z1 + .3*r4.standard_normal(nc),
               -z1 + .5*z2 + .3*r4.standard_normal(nc),
               .7*z2 + .4*r4.standard_normal(nc),
               r4.standard_normal(nc)], 1)
Yv = np.stack([2*z1 + .4*r4.standard_normal(nc),
               z2 + .3*r4.standard_normal(nc),
               r4.standard_normal(nc)], 1)
res = safe(cca, Xv, Yv)
best = max(abs(np.corrcoef(Xv[:, i], Yv[:, j])[0, 1])
           for i in range(4) for j in range(3))
print(f"  best correlation between any RAW pair of features: {best:.6f}")
if res is not None:
    rhos, Aw, Bw = res
    print(f"  canonical correlations: {rhos}")
    u = Xv @ Aw[:, 0]; v = Yv @ Bw[:, 0]
    u2 = Xv @ Aw[:, 1]
    print(f"  corr(u1, v1) = {np.corrcoef(u,v)[0,1]:.6f}   (should equal rho_1)")
    print(f"  corr(u1, u2) = {np.corrcoef(u,u2)[0,1]:+.2e}  (canonical variates are uncorrelated)")
    check("there are exactly 3 canonical correlations", len(rhos) == 3)
    check("all of them lie in [0, 1]", bool(((rhos >= -1e-9) & (rhos <= 1+1e-9)).all()))
    check("rho_1 IS corr(u1, v1)", close(abs(np.corrcoef(u, v)[0, 1]), rhos[0]))
    check("the third is ~0 -- only TWO shared factors exist", rhos[2] < 0.05)
    check("CCA beats the best raw pair", rhos[0] > best)
    check("different canonical variates are uncorrelated",
          abs(np.corrcoef(u, u2)[0, 1]) < 1e-8)
    rs = safe(cca, Xv*1000, Yv)
    if rs is not None:
        print(f"  after multiplying view X by 1000: {rs[0]}")
        check("CCA is invariant to rescaling a view", close(rs[0], rhos))
    else:
        check("CCA is invariant to rescaling a view", False)
    print(f"""
  The data was built from exactly TWO shared factors, and the canonical
  correlations came out {rhos[0]:.4f}, {rhos[1]:.4f}, {rhos[2]:.4f}. CCA
  counted the shared factors without being told -- the third pair is the two
  junk features finding nothing in each other.""")
else:
    for lbl in ("there are exactly 3 canonical correlations",
                "all of them lie in [0, 1]", "rho_1 IS corr(u1, v1)",
                "the third is ~0 -- only TWO shared factors exist",
                "CCA beats the best raw pair",
                "different canonical variates are uncorrelated",
                "CCA is invariant to rescaling a view"):
        check(lbl, False)

# ---- 8. LLE --------------------------------------------------------
print("\n" + "="*68)
print("8. UNROLLING THE SWISS ROLL -- and destroying it with one number")
print("="*68)
r5 = np.random.default_rng(1); NS = 900
tr = 1.5*np.pi*(1 + 2*r5.random(NS)); hh = 21*r5.random(NS)
SR = np.stack([tr*np.cos(tr), hh, tr*np.sin(tr)], 1)

def rank_corr(a, b):
    ra = np.argsort(np.argsort(a)).astype(float)
    rb = np.argsort(np.argsort(b)).astype(float)
    return abs(np.corrcoef(ra, rb)[0, 1])

W12 = safe(lle_weights, SR, 12)
if W12 is not None:
    print(f"  rows of W sum to 1: max deviation = {np.abs(W12.sum(1)-1).max():.2e}")
    check("every row of W sums to one", close(np.abs(W12.sum(1)-1).max(), 0, tol=1e-9))
    Mm = (np.eye(NS)-W12).T @ (np.eye(NS)-W12)
    ev, EV = np.linalg.eigh(Mm)
    const = np.ones(NS)/np.sqrt(NS)
    print(f"  smallest eigenvalue of M        = {ev[0]:.3e}")
    print(f"  |<its eigenvector, 1/sqrt(n)>|  = {abs(EV[:,0] @ const):.6f}")
    check("the smallest eigenvalue of M is zero", close(ev[0], 0, tol=1e-9))
    check("its eigenvector IS the constant vector",
          close(abs(EV[:, 0] @ const), 1.0, tol=1e-6))
    print("""
  That is WHY you discard it. Rows of W sum to 1, so (I - W) @ 1 = 0
  identically -- the constant vector is always an eigenvector with
  eigenvalue 0, and it says only "put every point in the same place".""")
else:
    for lbl in ("every row of W sums to one",
                "the smallest eigenvalue of M is zero",
                "its eigenvector IS the constant vector"):
        check(lbl, False)

def n_components(X, k):
    """How many pieces does the k-nearest-neighbour graph fall into?

    This is the diagnostic that tells LLE's two failure modes apart.
    """
    n = len(X)
    D = ((X[:, None, :] - X[None, :, :])**2).sum(-1)
    np.fill_diagonal(D, np.inf)
    nb = np.argsort(D, 1)[:, :k]
    adj = [set() for _ in range(n)]
    for i in range(n):
        for j in nb[i]:
            adj[i].add(int(j)); adj[int(j)].add(i)
    seen = [False]*n; c = 0
    for s in range(n):
        if seen[s]: continue
        c += 1; st = [s]; seen[s] = True
        while st:
            u = st.pop()
            for v in adj[u]:
                if not seen[v]: seen[v] = True; st.append(v)
    return c

print("\n  THE NEIGHBOUR COUNT:\n")
print("     k    rank corr    graph pieces    verdict")
rc = {}; comps = {}
for k in (4, 8, 12, 20, 40):
    Wk = safe(lle_weights, SR, k)
    E = safe(lle_embed, Wk) if Wk is not None else None
    comps[k] = n_components(SR, k)
    if E is None:
        print(f"    {k:>3}        --              {comps[k]}         --"); continue
    rc[k] = max(rank_corr(E[:, 0], tr), rank_corr(E[:, 1], tr))
    if comps[k] > 1:
        verdict = "DISCONNECTED -- k too small"
    elif rc[k] < .3:
        verdict = "SHORT-CIRCUITED -- k too large"
    elif rc[k] > .95:
        verdict = "unrolled"
    else:
        verdict = "degrading"
    print(f"    {k:>3}      {rc[k]:.4f}           {comps[k]}         {verdict}")

Xcs = SR - SR.mean(0)
wp, Vp = np.linalg.eigh(np.cov(Xcs.T)); ip = np.argsort(wp)[::-1]
P = Xcs @ Vp[:, ip[:2]]
pca_rc = max(rank_corr(P[:, 0], tr), rank_corr(P[:, 1], tr))
print(f"\n    linear PCA for comparison: {pca_rc:.4f}")
check("LLE at k=8 all but recovers the roll (> 0.95)", rc.get(8, 0) > 0.95)
check("...which PCA comes nowhere near", rc.get(8, 0) > pca_rc + 0.5)
check("LLE at k=40 has short-circuited", 0 <= rc.get(40, 9) < 0.4)
check("...and is then WORSE than PCA", rc.get(40, 9) < pca_rc)
check("k=4 falls short WITH a disconnected graph",
      rc.get(4, 9) < 0.95 and comps.get(4, 1) > 1)
check("k=40 fails WITH a connected one -- a different fault",
      rc.get(40, 9) < 0.4 and comps.get(40, 0) == 1)
if 8 in rc and 40 in rc and 4 in rc:
    print(f"""
  SAME DATA, SAME CODE, ONE PARAMETER. k=8 scores {rc[8]:.4f}; k=40 scores
  {rc[40]:.4f}, which is worse than linear PCA's {pca_rc:.4f}.

  NOW READ THE MIDDLE COLUMN, because the two failures are NOT the same
  failure and the embedding alone cannot tell them apart -- k=4 scores
  {rc[4]:.4f} and k=40 scores {rc[40]:.4f}, both poor.

    k=4   the graph falls into {comps[4]} pieces. Nothing connects the two
          halves, so their relative placement is arbitrary. k is TOO SMALL.
    k=40  the graph is a single piece, and that is the problem: neighbour
          sets now reach ACROSS the gap between two turns of the roll.
          Those points are close in 3-D and far apart along the sheet, and
          once the weights call them neighbours LLE glues the turns
          together. k is TOO LARGE -- SHORT-CIRCUITING.

  Count the components. One number, and it tells you which way to move k.

  LLE does not degrade gracefully. It fails.""")

print("\n" + "="*68)
print(f"  {PASS} passed / {FAILED} failed")
print("="*68)
if FAILED and not SOLUTION:
    print("  Fill in the TODOs above, then run again.")
    print("  Stuck? `python3 lab.py --solution` runs the worked answers.")
elif not FAILED:
    print("""  All checks pass. The five things worth carrying out of this hour:
    1. A kernel computes a dot product in a space you never build.
    2. Kernel PCA is only as good as its gamma -- always report it.
    3. ICA cannot touch Gaussians, and the reason is rotational symmetry.
    4. CCA counts the factors two views share, scale-free.
    5. LLE's k can take it from 0.998 to 0.095 on identical data.""")
