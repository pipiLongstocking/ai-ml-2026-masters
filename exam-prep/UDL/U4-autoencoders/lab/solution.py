"""
UDL Unit 4 -- Autoencoders
==========================

You will build an autoencoder from nothing but numpy -- forward pass,
backward pass, training loop -- and then use it to settle three claims
the slides make but do not prove.

    python3 lab.py              # your version
    python3 lab.py --solution   # the worked answers

With nothing filled in you should see 0 passed and every check FAILing.
"""
import sys, numpy as np

SOLUTION = "--solution" in sys.argv
np.set_printoptions(precision=6, suppress=True)

# ===================================================================
#  PART 1 -- THE PIECES
# ===================================================================

def sigmoid(z):
    """1 / (1 + exp(-z)), elementwise."""
    if SOLUTION:
        return 1.0/(1.0+np.exp(-z))
    # TODO: one line.
    pass


def sigmoid_prime_from_output(a):
    """The sigmoid's derivative, given its OUTPUT a (not its input).

    If a = sigmoid(z), then d(sigmoid)/dz = a * (1 - a).
    Writing it in terms of the output is what makes backprop cheap.
    """
    if SOLUTION:
        return a*(1.0-a)
    # TODO: one line.
    pass


def linear_ae_forward(X, We, Wd):
    """A LINEAR autoencoder: no activation at all.

        H    = X @ We        (n, k)
        Xhat = H @ Wd        (n, d)

    Return (H, Xhat).
    """
    if SOLUTION:
        H = X @ We
        return H, H @ Wd
    # TODO: two matrix products.
    pass


def mse(X, Xhat):
    """Mean over samples of the SUM of squared errors per sample.

        (1/n) * sum_i ||x_i - xhat_i||^2
    """
    if SOLUTION:
        return ((X-Xhat)**2).sum()/len(X)
    # TODO: one line.
    pass


def linear_ae_grads(X, We, Wd):
    """Gradients of mse(X, X@We@Wd) with respect to We and Wd.

    With E = Xhat - X and H = X @ We:
        dL/dWd = H.T @ E * 2/n
        dL/dWe = X.T @ (E @ Wd.T) * 2/n
    Return (gWe, gWd).
    """
    if SOLUTION:
        n = len(X)
        H = X @ We
        E = H @ Wd - X
        return X.T @ (E @ Wd.T)*2/n, H.T @ E*2/n
    # TODO: compute H and E, then the two gradients above.
    pass


def train_linear_ae(X, k, lr=0.012, iters=40000, seed=4):
    """Full-batch gradient descent on a linear autoencoder.

    Initialise We (d,k) and Wd (k,d) from
        np.random.default_rng(seed).standard_normal(shape) * 0.3
    then loop: gradients, and  W -= lr * gradient.
    Return (We, Wd).
    """
    if SOLUTION:
        d = X.shape[1]
        rs = np.random.default_rng(seed)
        We = rs.standard_normal((d, k))*0.3
        Wd = rs.standard_normal((k, d))*0.3
        for _ in range(iters):
            gWe, gWd = linear_ae_grads(X, We, Wd)
            We -= lr*gWe
            Wd -= lr*gWd
        return We, Wd
    # TODO: initialise, then loop.
    pass


# ===================================================================
#  PART 2 -- PCA, FOR COMPARISON
# ===================================================================

def pca_basis(X, k):
    """Top-k principal components of centred X, as a (d, k) matrix.

    Covariance with np.cov(X.T), then np.linalg.eigh, then sort the
    eigenvalues DESCENDING and take the first k eigenvectors.
    Return (V_k, all_eigenvalues_sorted_descending).
    """
    if SOLUTION:
        C = np.cov(X.T)
        w, V = np.linalg.eigh(C)
        i = np.argsort(w)[::-1]
        return V[:, i[:k]], w[i]
    # TODO: covariance, eigh, sort, slice.
    pass


def principal_angles(A, B):
    """Principal angles IN DEGREES between the column spaces of A and B.

    Orthonormalise each with np.linalg.qr, take the singular values of
    Qa.T @ Qb, and convert arccos of those to degrees. Zero angles mean
    the two subspaces are the same subspace.
    """
    if SOLUTION:
        Qa, _ = np.linalg.qr(A)
        Qb, _ = np.linalg.qr(B)
        s = np.linalg.svd(Qa.T @ Qb, compute_uv=False)
        return np.degrees(np.arccos(np.clip(s, -1, 1)))
    # TODO: qr, svd, arccos, degrees.
    pass


# ===================================================================
#  PART 3 -- BACKPROP BY HAND
# ===================================================================

def tiny_ae_step(x, w, eta):
    """ONE gradient-descent step of the exam's autoencoder.

        h    = sigmoid(w1*x1 + w2*x2)
        xh1  = sigmoid(w3*h)
        xh2  = sigmoid(w4*h)
        E    = 0.5*[(xh1-x1)^2 + (xh2-x2)^2]        (targets ARE the inputs)

    w is a dict with keys 'w1','w2','w3','w4'. Return a dict with
        h, xh1, xh2, E, d1, d2, dh, gw1, gw2, gw3, gw4, and the four
        updated weights under 'n1','n2','n3','n4'.

    The deltas:
        d1 = (xh1 - x1) * xh1 * (1 - xh1)
        d2 = (xh2 - x2) * xh2 * (1 - xh2)
        dh = (d1*w3 + d2*w4) * h * (1 - h)
    The gradients:
        gw3 = d1*h    gw4 = d2*h    gw1 = dh*x1    gw2 = dh*x2
    """
    if SOLUTION:
        h = sigmoid(w['w1']*x[0] + w['w2']*x[1])
        xh1 = sigmoid(w['w3']*h)
        xh2 = sigmoid(w['w4']*h)
        E = 0.5*((xh1-x[0])**2 + (xh2-x[1])**2)
        d1 = (xh1-x[0])*xh1*(1-xh1)
        d2 = (xh2-x[1])*xh2*(1-xh2)
        dh = (d1*w['w3'] + d2*w['w4'])*h*(1-h)
        gw3, gw4 = d1*h, d2*h
        gw1, gw2 = dh*x[0], dh*x[1]
        return dict(h=h, xh1=xh1, xh2=xh2, E=E, d1=d1, d2=d2, dh=dh,
                    gw1=gw1, gw2=gw2, gw3=gw3, gw4=gw4,
                    n1=w['w1']-eta*gw1, n2=w['w2']-eta*gw2,
                    n3=w['w3']-eta*gw3, n4=w['w4']-eta*gw4)
    # TODO: forward, deltas, gradients, update.
    pass


# ===================================================================
#  PART 4 -- CONV ARITHMETIC
# ===================================================================

def conv_params(kh, kw, c_in, filters):
    """Trainable parameters in a Conv2D layer.

        (kh * kw * c_in) * filters + filters
    """
    if SOLUTION:
        return kh*kw*c_in*filters + filters
    # TODO: one line.
    pass


def encoder_shapes(h, w, c):
    """Walk the assignment's encoder and return a list of
    (layer_name, output_shape_tuple, parameters).

    Conv2D(32,(3,3),padding='same') -> MaxPool(2,2)
      -> Conv2D(64,(3,3),padding='same') -> MaxPool(2,2)
      -> Flatten -> Dense(30)

    'same' padding keeps h and w, and sets channels to the filter count.
    MaxPool((2,2)) halves h and w and has NO parameters.
    Flatten gives (h*w*c,) and no parameters.
    Dense(n) has (inputs * n + n) parameters.
    """
    if SOLUTION:
        out = [("input", (h, w, c), 0)]
        p = conv_params(3, 3, c, 32); c = 32
        out.append(("Conv2D(32,(3,3))", (h, w, c), p))
        h, w = h//2, w//2
        out.append(("MaxPool((2,2))", (h, w, c), 0))
        p = conv_params(3, 3, c, 64); c = 64
        out.append(("Conv2D(64,(3,3))", (h, w, c), p))
        h, w = h//2, w//2
        out.append(("MaxPool((2,2))", (h, w, c), 0))
        flat = h*w*c
        out.append(("Flatten", (flat,), 0))
        out.append(("Dense(30)", (30,), flat*30 + 30))
        return out
    # TODO: walk the six layers, tracking (h, w, c).
    pass


def receptive_field(k, layers):
    """Receptive field of `layers` stacked k-by-k convolutions, stride 1.

    Each layer adds (k - 1):   1 + layers*(k - 1)
    """
    if SOLUTION:
        return 1 + layers*(k-1)
    # TODO: one line.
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

# ---- 1. the AE / PCA question --------------------------------------
print("\n" + "="*70)
print("1. IS A LINEAR AUTOENCODER THE SAME THING AS PCA?")
print("="*70)
rng = np.random.default_rng(0)
n, d, k = 400, 5, 2
Z = rng.standard_normal((n, k))
A = rng.standard_normal((k, d))
X = Z @ A + 0.25*rng.standard_normal((n, d))
X = X - X.mean(0)

pb = safe(pca_basis, X, k)
if pb is not None:
    Vk, evals = pb
    pca_err = mse(X, X @ Vk @ Vk.T) if SOLUTION else safe(mse, X, X @ Vk @ Vk.T)
    print(f"  covariance eigenvalues: {evals}")
    print(f"  PCA reconstruction error at k={k}:  {pca_err if pca_err is None else f'{pca_err:.8f}'}")
    print(f"  sum of DISCARDED eigenvalues * (n-1)/n: {evals[k:].sum()*(n-1)/n:.8f}")
    check("PCA's error equals the discarded eigenvalue mass",
          close(pca_err, evals[k:].sum()*(n-1)/n, tol=1e-6))
else:
    pca_err = None
    check("PCA's error equals the discarded eigenvalue mass", False)

tr = safe(train_linear_ae, X, k)
if tr is not None and pb is not None:
    We, Wd = tr
    ae_err = safe(mse, X, X @ We @ Wd)
    print(f"  linear AE reconstruction error:     "
          f"{ae_err if ae_err is None else f'{ae_err:.8f}'}")
    if ae_err is not None and pca_err is not None:
        print(f"  difference:                         {abs(ae_err-pca_err):.3e}")
    check("the linear AE reaches PCA's optimum", close(ae_err, pca_err, tol=1e-5))

    Wn = We/np.linalg.norm(We, axis=0)
    c11 = abs(Wn[:, 0] @ Vk[:, 0]); c12 = abs(Wn[:, 0] @ Vk[:, 1])
    print(f"\n  BUT ARE THE WEIGHTS THE PRINCIPAL COMPONENTS?")
    print(f"    |cos(AE column 1, PC1)| = {c11:.6f}")
    print(f"    |cos(AE column 1, PC2)| = {c12:.6f}")
    print(f"    AE columns' mutual dot product = {Wn[:,0]@Wn[:,1]:+.6f}"
          f"   (PCA's would be 0)")
    check("the AE's first column is NOT PC1", c11 < 0.95)
    check("the AE's columns are not even orthogonal", abs(Wn[:,0]@Wn[:,1]) > 1e-3)

    ang = safe(principal_angles, We, Vk)
    print(f"\n  PRINCIPAL ANGLES between the two subspaces: {ang} degrees")
    check("the two SUBSPACES are identical", close(ang, [0, 0], tol=1e-3))
    if ang is not None:
        print(f"""
  THAT IS THE WHOLE ANSWER, AND IT IS A DISTINCTION THE SLIDES SKIP.

  Same subspace (angles {ang[0]:.1e} and {ang[1]:.1e} degrees).
  Same minimum error (differing by {abs(ae_err-pca_err):.1e}).
  DIFFERENT BASIS -- not orthogonal, not ordered, no eigenvalues.

  The reason is a symmetry the loss cannot see: for any invertible A,
      We @ Wd  =  (We @ A) @ (A^-1 @ Wd)
  gives an identical reconstruction. Nothing in training picks A. PCA
  breaks the tie by ALSO demanding orthogonality and ordered variance;
  the autoencoder was never asked for either.""")
else:
    for lbl in ("the linear AE reaches PCA's optimum",
                "the AE's first column is NOT PC1",
                "the AE's columns are not even orthogonal",
                "the two SUBSPACES are identical"):
        check(lbl, False)

# ---- 2. nonlinearity -----------------------------------------------
print("\n" + "="*70)
print("2. SO WHY NOT JUST USE PCA?")
print("="*70)
t = np.linspace(0, 1, 600)
Hx = np.stack([np.cos(2*np.pi*t), np.sin(2*np.pi*t), t], 1)
Hx = Hx - Hx.mean(0)
pb2 = safe(pca_basis, Hx, 1)
if pb2 is not None:
    V1, ev1 = pb2
    lin_err = safe(mse, Hx, Hx @ V1 @ V1.T)
    tot = np.trace(np.cov(Hx.T))*(len(Hx)-1)/len(Hx)
    print(f"  a HELIX: (cos 2pi t, sin 2pi t, t). Truly ONE-dimensional,")
    print(f"  because a single number t determines the point completely.")
    print(f"\n    total variance                      {tot:.6f}")
    print(f"    best LINEAR 1-D reconstruction err  {lin_err:.6f}")
    print(f"    fraction of variance UNEXPLAINED    {lin_err/tot:.4f}")
    check("linear 1-D leaves most of the helix unexplained", lin_err/tot > 0.4)
    print(f"""
  A LINEAR METHOD LEAVES {100*lin_err/tot:.0f}% OF THE VARIANCE ON THE TABLE, on data
  that one number describes exactly. No rotation of the axes can unbend
  a curve. A nonlinear encoder can map each point to its own t and the
  decoder can rebuild the point from t alone.

  THAT GAP IS THE ENTIRE REASON FOR NONLINEAR ACTIVATIONS. If you are
  going to use linear ones throughout, use PCA: exact, instant, ordered,
  and no training.""")
else:
    check("linear 1-D leaves most of the helix unexplained", False)

# ---- 3. the overcomplete trap ---------------------------------------
print("\n" + "="*70)
print("3. THE OVERCOMPLETE TRAP")
print("="*70)
rng2 = np.random.default_rng(5)
XN = rng2.standard_normal((300, 8))
XN = XN - XN.mean(0)
print("  300 points of PURE GAUSSIAN NOISE in 8 dimensions.")
print("  There is NOTHING here to learn. Watch anyway.\n")
print("    hidden units      reconstruction MSE")
errs = {}
for hid in (2, 4, 6, 8, 12, 16):
    tr2 = safe(train_linear_ae, XN, hid, 0.004, 20000, 2)
    if tr2 is None:
        print(f"    {hid:>8}              --"); continue
    We2, Wd2 = tr2
    e = safe(mse, XN, XN @ We2 @ Wd2)
    errs[hid] = e
    flag = "   <- PERFECT. And it learned nothing." if e is not None and e < 1e-8 else ""
    print(f"    {hid:>8}        {e:.8f}{flag}" if e is not None else f"    {hid:>8}   --")
check("a 2-unit bottleneck cannot reproduce noise", errs.get(2, 0) > 0.5)
check("an 8-unit code reproduces it exactly", 0 <= errs.get(8, 9) < 1e-8)
check("and so does a 16-unit one", 0 <= errs.get(16, 9) < 1e-8)
if 2 in errs and 8 in errs:
    print(f"""
  READ THE LAST THREE ROWS. The reconstruction is EXACT, on data that
  contains no structure whatsoever.

  A perfect reconstruction score is NOT evidence that an autoencoder has
  learned anything. Here it is evidence of the opposite: with dim(h) >=
  dim(x) the network routes each input straight through and back, which
  is the identity -- the one function you did not want.

  Whenever you see a very low reconstruction error, the question to ask
  is not "how good is this model" but "what stopped it copying?".""")

# ---- 4. denoising ---------------------------------------------------
print("\n" + "="*70)
print("4. CORRUPT THE INPUT, KEEP THE TARGET CLEAN")
print("="*70)
rng3 = np.random.default_rng(3)
nD, dD, kD = 800, 20, 3
B = rng3.standard_normal((kD, dD))
Xc = rng3.standard_normal((nD, kD)) @ B
Xc = (Xc - Xc.mean(0))/Xc.std(0)

def train_dae(noise, iters=9000, lr=0.02, hid=3, seed=1):
    """Provided: the same loop as train_linear_ae, but the INPUT is
    corrupted each step while the TARGET stays clean."""
    rs = np.random.default_rng(seed)
    We = rs.standard_normal((dD, hid))*0.2
    Wd = rs.standard_normal((hid, dD))*0.2
    for _ in range(iters):
        Xn = Xc + noise*rs.standard_normal(Xc.shape) if noise > 0 else Xc
        # your forward pass, on the CORRUPTED input
        H, Xhat = linear_ae_forward(Xn, We, Wd)
        E = Xhat - Xc                       # but the CLEAN target
        Wd -= lr*(H.T @ E*2/nD)
        We -= lr*(Xn.T @ (E @ Wd.T)*2/nD)
    return We, Wd

rs_t = np.random.default_rng(77)
Xtest = Xc + 0.6*rs_t.standard_normal(Xc.shape)
# per ELEMENT here, not per sample, so the figures match the companion's
pmse = lambda A, B: float(((A-B)**2).mean())
raw = pmse(Xc, Xtest)
res = {}
for noise, name in ((0.0, "plain AE (trained on clean)"),
                    (0.6, "denoising AE (trained at sigma=0.6)")):
    got = safe(train_dae, noise)
    if got is None:
        res[noise] = (None, None)
        print(f"  {name}\n      --"); continue
    We3, Wd3 = got
    on_clean = pmse(Xc, Xc @ We3 @ Wd3)
    on_noisy = pmse(Xc, Xtest @ We3 @ Wd3)
    res[noise] = (on_clean, on_noisy)
    print(f"  {name}")
    print(f"      error on CLEAN input      {on_clean:.6f}")
    print(f"      error on CORRUPTED input  {on_noisy:.6f}")
print(f"\n  for reference, doing nothing at all: {raw:.6f}")
print("  (mean squared error PER ELEMENT, so these match the companion)")
p_noisy = res.get(0.0, (None, None))[1]
d_noisy = res.get(0.6, (None, None))[1]
d_clean = res.get(0.6, (None, None))[0]
p_clean = res.get(0.0, (None, None))[0]
check("the denoising AE beats the plain one on noisy input",
      p_noisy is not None and d_noisy is not None and d_noisy < p_noisy)
check("...and both beat doing nothing", d_noisy is not None and d_noisy < raw)
check("but the denoising AE is WORSE on clean input",
      d_clean is not None and p_clean is not None and d_clean > p_clean)
if None not in (p_noisy, d_noisy, d_clean, p_clean):
    print(f"""
  THE DENOISING AE IS {100*(1-d_noisy/p_noisy):.0f}% BETTER ON NOISY INPUT.

  It cannot learn the identity, because the identity would copy the
  corruption straight into an output scored against the CLEAN target.
  The only low-loss strategy is to learn where the clean data lives and
  project corrupted points back onto it.

  AND NOW THE PRICE: on CLEAN input the plain AE scores {p_clean:.6f}
  and the denoising one {d_clean:.6f}. It is WORSE on the easy case.
  That is the regularization trade-off in miniature -- you give up a
  little where it is easy to buy a lot where it is hard. If your test
  data really is clean, you do not want this.""")

# ---- 5. backprop by hand --------------------------------------------
print("\n" + "="*70)
print("5. ONE STEP OF BACKPROP, THE WAY THE EXAM ASKS")
print("="*70)
x = np.array([1.0, 0.0])
w0 = dict(w1=-0.5, w2=0.5, w3=0.5, w4=-0.5)
st = safe(tiny_ae_step, x, w0, 0.25)
if st is not None:
    print(f"  x = (1, 0), eta = 0.25, all biases zero, sigmoid throughout")
    print(f"  w1=-0.5  w2=+0.5  w3=+0.5  w4=-0.5\n")
    print(f"    h    = sigmoid(-0.5)        = {st['h']:.6f}")
    print(f"    xh1  = sigmoid(w3*h)        = {st['xh1']:.6f}")
    print(f"    xh2  = sigmoid(w4*h)        = {st['xh2']:.6f}")
    print(f"    E    = 0.5[(xh1-1)^2+xh2^2] = {st['E']:.6f}\n")
    print(f"    delta1  = {st['d1']:+.6f}       delta2 = {st['d2']:+.6f}")
    print(f"    dE/dw3  = {st['gw3']:+.6f}       dE/dw4 = {st['gw4']:+.6f}")
    print(f"    delta_h = {st['dh']:+.6f}")
    print(f"    dE/dw1  = {st['gw1']:+.6f}       dE/dw2 = {st['gw2']:+.6f}\n")
    print(f"    w1 -> {st['n1']:+.6f}        w3 -> {st['n3']:+.6f}")
    print(f"    w2 -> {st['n2']:+.6f}        w4 -> {st['n4']:+.6f}")
    check("h = 0.377541", close(st['h'], 0.377541))
    check("xh1 = 0.547053", close(st['xh1'], 0.547053))
    check("E = 0.205161", close(st['E'], 0.205161))
    check("delta1 = -0.112234", close(st['d1'], -0.112234))
    check("dE/dw3 = -0.042373", close(st['gw3'], -0.042373))
    check("delta_h = -0.026375", close(st['dh'], -0.026375))
    check("w1 becomes -0.493406", close(st['n1'], -0.493406))
    check("w3 becomes +0.510593", close(st['n3'], 0.510593))
    check("dE/dw2 is EXACTLY zero", close(st['gw2'], 0.0, tol=1e-15))
    check("so w2 does not move at all", close(st['n2'], 0.5, tol=1e-15))
    st2 = safe(tiny_ae_step, x, dict(w1=st['n1'], w2=st['n2'],
                                     w3=st['n3'], w4=st['n4']), 0.25)
    if st2 is not None:
        print(f"\n    error before {st['E']:.6f}  ->  after {st2['E']:.6f}")
        check("the update decreased the error", st2['E'] < st['E'])
    else:
        check("the update decreased the error", False)
    print("""
  TWO TRAPS LIVE IN THIS QUESTION.

  FIRST: dE/dw2 is EXACTLY zero, because x2 = 0 and the gradient of a
  weight is delta times THE INPUT TO THAT WEIGHT. A weight fed by a zero
  receives no gradient and does not move, however wrong it is. If your
  answer has w2 changing, you have made an arithmetic slip.

  SECOND: the question hands you a momentum constant (0.75) and then
  asks for ORDINARY gradient descent. Momentum needs the previous
  UPDATE, dw(t-1), not the previous WEIGHTS -- so the constant is a
  distractor unless that update is given. Read which method is wanted.""")
else:
    for lbl in ("h = 0.377541", "xh1 = 0.547053", "E = 0.205161",
                "delta1 = -0.112234", "dE/dw3 = -0.042373",
                "delta_h = -0.026375", "w1 becomes -0.493406",
                "w3 becomes +0.510593", "dE/dw2 is EXACTLY zero",
                "so w2 does not move at all", "the update decreased the error"):
        check(lbl, False)

# ---- 6. the conv encoder --------------------------------------------
print("\n" + "="*70)
print("6. THE CONVOLUTIONAL ENCODER, LAYER BY LAYER")
print("="*70)
sh = safe(encoder_shapes, 28, 28, 1)
if sh is not None:
    print(f"  {'layer':<22}{'output':<22}{'params':>12}")
    total = 0
    for name, shape, p in sh:
        total += p
        print(f"  {name:<22}{str(shape):<22}{p:>12,}")
    print(f"  {'':<22}{'TOTAL':<22}{total:>12,}")
    # index, not name -- BOTH pooling layers are called MaxPool((2,2)),
    # so a dict keyed by name silently keeps only the second one.
    g = lambda i: sh[i] if i < len(sh) else (None, None, None)
    check("Conv2D(32) outputs 28x28x32", g(1)[1] == (28,28,32))
    check("the first pool gives 14x14x32", g(2)[1] == (14,14,32))
    check("Conv2D(64) outputs 14x14x64", g(3)[1] == (14,14,64))
    check("the second pool gives 7x7x64", g(4)[1] == (7,7,64))
    check("Flatten gives 3136", g(5)[1] == (3136,))
    check("the first conv layer has 320 parameters", g(1)[2] == 320)
    check("the second has 18,496", g(3)[2] == 18496)
    check("Dense(30) has 94,110", g(6)[2] == 94110)
    check("neither pool has any parameters", g(2)[2] == 0 and g(4)[2] == 0)
    check("the total is 112,926", total == 112926)
    dense = g(6)[2] or 0
    print(f"""
  COMPRESSION: 28*28*1 = 784 numbers in, 30 out -- a factor of {784/30:.2f}.
  That bottleneck is why the 30 units become a REPRESENTATION rather
  than a compressed copy: the network cannot store the image, so it has
  to encode what images of this kind have in common.

  AND NOTE WHERE THE PARAMETERS ARE: {100*dense/total:.0f}% of them sit in the single
  Dense layer. Convolutions are cheap in parameters and expensive in
  compute; dense layers are the other way round.""")

    print("\n  NOW REMOVE BOTH POOLING LAYERS:")
    flat_np = 28*28*64
    dense_np = flat_np*30 + 30
    print(f"      Flatten would give 28*28*64 = {flat_np:,}  (instead of 3136)")
    print(f"      Dense(30) would need {dense_np:,}  (instead of {dense:,})")
    print(f"      a factor of {dense_np/dense:.0f} -- exactly the 2x2 twice that pooling removed")
    check("removing both pools multiplies the dense layer by 16",
          abs(dense_np/dense - 16) < 0.01)

    print("\n  AND SWAP 3x3 FOR 7x7:")
    for kk in (3, 7):
        a = safe(conv_params, kk, kk, 1, 32)
        b = safe(conv_params, kk, kk, 32, 64)
        rf = safe(receptive_field, kk, 2)
        if None in (a, b, rf): continue
        print(f"      {kk}x{kk}:  layer1 {a:>7,}   layer2 {b:>9,}   "
              f"total {a+b:>9,}   receptive field {rf}x{rf}")
    a3 = safe(conv_params,3,3,1,32); b3 = safe(conv_params,3,3,32,64)
    a7 = safe(conv_params,7,7,1,32); b7 = safe(conv_params,7,7,32,64)
    if None not in (a3,b3,a7,b7):
        print(f"      ratio {(a7+b7)/(a3+b3):.3f}x   (49/9 = {49/9:.3f} on the weights alone;")
        print(f"      the small gap is the biases, which do not change)")
        check("7x7 costs about 5.4x the parameters",
              abs((a7+b7)/(a3+b3) - 5.42) < 0.05)
    check("two stacked 3x3 convs see 5x5", safe(receptive_field,3,2) == 5)
    check("two stacked 7x7 convs see 13x13", safe(receptive_field,7,2) == 13)
    print("""
  Two stacked 3x3 layers reach 5x5 with 2*9 = 18 weights per channel
  pair, where one 5x5 needs 25 -- AND they get a nonlinearity in
  between. That is why modern architectures stack small kernels instead
  of using large ones.""")
else:
    for lbl in ("Conv2D(32) outputs 28x28x32","the first pool gives 14x14x32",
                "Conv2D(64) outputs 14x14x64","Flatten gives 3136",
                "the first conv layer has 320 parameters","the second has 18,496",
                "Dense(30) has 94,110","pooling has no parameters at all",
                "the total is 112,926",
                "removing both pools multiplies the dense layer by 16",
                "7x7 costs about 5.4x the parameters",
                "two stacked 3x3 convs see 5x5","two stacked 7x7 convs see 13x13"):
        check(lbl, False)

print("\n" + "="*70)
print(f"  {PASS} passed / {FAILED} failed")
print("="*70)
if FAILED and not SOLUTION:
    print("  Fill in the TODOs above, then run again.")
    print("  Stuck? `python3 lab.py --solution` runs the worked answers.")
elif not FAILED:
    print("""  All checks pass. The five things worth carrying out of this hour:
    1. A linear AE finds PCA's SUBSPACE and error -- never its basis.
    2. Nonlinearity is the whole point: 49% of a helix is invisible to
       any linear method.
    3. An overcomplete AE reconstructs PURE NOISE perfectly. Low error
       proves nothing; ask what stopped it copying.
    4. Corrupting the input makes the identity actively WRONG -- 36%
       better on noisy data, at a small cost on clean.
    5. Conv arithmetic: (kh*kw*c_in)*filters + filters, 'same' keeps
       the size, pooling halves it and costs nothing.""")
