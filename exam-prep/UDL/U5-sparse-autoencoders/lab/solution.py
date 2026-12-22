"""
UDL Unit 5 -- Sparse Autoencoders and the KL Penalty
====================================================

You will implement the KL sparsity penalty from scratch, reproduce the
slides' hand-worked update to six decimal places, and then measure three
things the slides assert but do not demonstrate.

    python3 lab.py              # your version
    python3 lab.py --solution   # the worked answers

With nothing filled in you should see 0 passed and every check FAILing.
"""
import sys, numpy as np

SOLUTION = "--solution" in sys.argv
np.set_printoptions(precision=6, suppress=True)

RHO = 0.2            # target sparsity, used throughout


# ===================================================================
#  PART 1 -- THE PENALTY
# ===================================================================

def sigmoid(z):
    """1 / (1 + exp(-z)), elementwise."""
    if SOLUTION:
        return 1.0/(1.0+np.exp(-z))
    # TODO: one line.
    pass


def average_activation(H):
    """rho_hat: the mean activation of each hidden unit over the BATCH.

    H has shape (m samples, k units). Return shape (k,) -- one number
    per UNIT, averaged across SAMPLES. Getting this axis wrong is the
    single most common mistake in this topic.
    """
    if SOLUTION:
        return H.mean(axis=0)
    # TODO: one line. Mind the axis.
    pass


def kl_penalty(rho, rho_hat):
    """KL(rho || rho_hat) for Bernoulli distributions, elementwise.

        rho*ln(rho/rho_hat) + (1-rho)*ln((1-rho)/(1-rho_hat))

    Zero when rho_hat == rho; grows without bound at either end.
    """
    if SOLUTION:
        r = np.clip(rho_hat, 1e-12, 1-1e-12)
        return rho*np.log(rho/r) + (1-rho)*np.log((1-rho)/(1-r))
    # TODO: one expression. Clip rho_hat away from 0 and 1 first.
    pass


def kl_grad(rho, rho_hat):
    """d/d(rho_hat) of KL(rho || rho_hat).

        -rho/rho_hat + (1-rho)/(1-rho_hat)

    NEGATIVE when the unit is too quiet (pushes activation UP),
    POSITIVE when it is too loud (pushes it DOWN).
    """
    if SOLUTION:
        r = np.clip(rho_hat, 1e-12, 1-1e-12)
        return -rho/r + (1-rho)/(1-r)
    # TODO: one expression.
    pass


# ===================================================================
#  PART 2 -- THE SLIDES' UPDATE
# ===================================================================

def sparsity_deltas(H, rho, beta):
    """The per-sample hidden deltas from the sparsity term alone.

        delta_i = (beta/m) * dKL/d(rho_hat) * h_i * (1 - h_i)

    H has shape (m, k). Return the same shape. Note that dKL/d(rho_hat)
    is per UNIT (a batch statistic), so it broadcasts across rows.
    """
    if SOLUTION:
        m = H.shape[0]
        return (beta/m) * kl_grad(rho, average_activation(H)) * H * (1-H)
    # TODO: average_activation, then kl_grad, then the sigmoid derivative.
    pass


def encoder_grad(X, deltas):
    """dJ/dW for the encoder: the batch sum of x_ij * delta_i.

    X is (m, d), deltas is (m, k). Return (d, k).
    Remember: a weight's gradient is its delta times THE INPUT TO THAT
    WEIGHT, so a sample with x_j = 0 contributes nothing to w_j.
    """
    if SOLUTION:
        return X.T @ deltas
    # TODO: one matrix product.
    pass


def sparsity_step(X, W, rho, beta, eta):
    """One gradient-descent step on the sparsity term only.

    X is (m, d), W is (d, k). Return a dict with
        h, rho_hat, kl, dkl, deltas, grad, W_new
    """
    if SOLUTION:
        H = sigmoid(X @ W)
        rh = average_activation(H)
        d = sparsity_deltas(H, rho, beta)
        g = encoder_grad(X, d)
        return dict(h=H, rho_hat=rh, kl=kl_penalty(rho, rh),
                    dkl=kl_grad(rho, rh), deltas=d, grad=g, W_new=W - eta*g)
    # TODO: forward, average, deltas, gradient, update.
    pass


# ===================================================================
#  PART 3 -- A REAL SPARSE AUTOENCODER
# ===================================================================

def train_sparse_ae(X, k, beta, rho=RHO, penalty="kl",
                    iters=7000, lr=0.08, seed=1):
    """A one-hidden-layer autoencoder with a sparsity penalty.

    Sigmoid code, linear output. Full-batch gradient descent on
        ||X - Xhat||^2  +  beta * sum_j penalty(rho, rho_hat_j)

    The reconstruction half is written for you. You supply the
    sparsity contribution to dH, which is where the whole topic lives:

        "kl":  beta * kl_grad(rho, rho_hat) / n      (broadcast over rows)
        "l1":  beta * sign(H) / n

    Return (We, be, Wd, bd).
    """
    n, d = X.shape
    rs = np.random.default_rng(seed)
    We = rs.standard_normal((d, k))*0.15; be = np.zeros(k)
    Wd = rs.standard_normal((k, d))*0.15; bd = np.zeros(d)
    for _ in range(iters):
        H = sigmoid(X @ We + be)
        R = H @ Wd + bd
        E = R - X
        gWd = H.T @ E * 2/n
        gbd = E.sum(0) * 2/n
        dH = (E @ Wd.T) * 2/n                      # reconstruction part
        if beta > 0:
            if SOLUTION:
                if penalty == "kl":
                    dH = dH + beta*kl_grad(rho, average_activation(H))/n
                else:
                    dH = dH + beta*np.sign(H)/n
            else:
                # TODO: add the sparsity contribution to dH, per `penalty`.
                pass
        dZ = dH * H * (1-H)
        We -= lr*(X.T @ dZ); be -= lr*dZ.sum(0)
        Wd -= lr*gWd;        bd -= lr*gbd
    return We, be, Wd, bd


def top_k(H, kk):
    """Zero everything except the kk largest activations IN EACH ROW.

    Return (H_sparse, mask). Use np.argsort(-H, axis=1)[:, :kk] and
    np.put_along_axis to build the mask.
    """
    if SOLUTION:
        if kk >= H.shape[1]:
            return H, np.ones_like(H)
        idx = np.argsort(-H, axis=1)[:, :kk]
        M = np.zeros_like(H)
        np.put_along_axis(M, idx, 1.0, axis=1)
        return H*M, M
    # TODO: build the mask, then apply it.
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

# ---- 1. the slides, to six decimal places --------------------------
print("\n" + "="*70)
print("1. THE SLIDES' WORKED UPDATE, REPRODUCED")
print("="*70)
X = np.array([[1.,0.],[0.,1.],[1.,1.]])
W = np.array([[0.2],[-0.1]])
st = safe(sparsity_step, X, W, RHO, 0.5, 0.1)
if st is not None:
    h = st['h'].ravel(); rh = float(np.ravel(st['rho_hat'])[0])
    print(f"  X = [[1,0],[0,1],[1,1]]   W = (0.2, -0.1)")
    print(f"  rho = 0.2   beta = 0.5   eta = 0.1   m = 3\n")
    print(f"    sample    z        h")
    for i,(z,hv) in enumerate(zip((X@W).ravel(), h)):
        print(f"      {i+1}     {z:+.4f}   {hv:.6f}")
    print(f"\n    rho_hat                {rh:.6f}      slides 0.516611")
    print(f"    KL(0.2 || rho_hat)     {float(np.ravel(st['kl'])[0]):.6f}      slides 0.213238")
    print(f"    dKL/d(rho_hat)         {float(np.ravel(st['dkl'])[0]):.6f}      slides 1.267845")
    mult = (0.5/3)*float(np.ravel(st['dkl'])[0])
    print(f"    multiplier (beta/m)*   {mult:.6f}      slides 0.211307")
    print(f"\n    sample    h(1-h)     delta")
    for i,(hv,dv) in enumerate(zip(h, st['deltas'].ravel())):
        print(f"      {i+1}     {hv*(1-hv):.6f}   {dv:.6f}")
    g = st['grad'].ravel()
    print(f"\n    dJ/dw1 = delta1 + delta3 = {g[0]:.6f}   slides 0.104997")
    print(f"    dJ/dw2 = delta2 + delta3 = {g[1]:.6f}   slides 0.105390")
    wn = st['W_new'].ravel()
    print(f"\n    w1: 0.2  -> {wn[0]:.6f}                 slides 0.189500")
    print(f"    w2: -0.1 -> {wn[1]:.6f}                slides -0.110539")
    st2 = safe(sparsity_step, X, st['W_new'], RHO, 0.5, 0.1)
    if st2 is not None:
        rh2 = float(np.ravel(st2['rho_hat'])[0])
        print(f"\n    rho_hat after the step   {rh2:.6f}      slides 0.513119")
        print(f"    it moved by              {rh-rh2:.6f}      slides 0.003492")
    check("h matches the slides", close(h, [0.549834,0.475021,0.524979]))
    check("rho_hat = 0.516611", close(rh, 0.516611))
    check("KL = 0.213238", close(np.ravel(st['kl'])[0], 0.213238))
    check("dKL/drho_hat = 1.267845", close(np.ravel(st['dkl'])[0], 1.267845))
    check("deltas = (0.052302, 0.052695, 0.052695)",
          close(st['deltas'].ravel(), [0.052302,0.052695,0.052695]))
    check("gradient = (0.104997, 0.105390)", close(g, [0.104997,0.105390]))
    check("w1 -> 0.189500", close(wn[0], 0.189500))
    check("w2 -> -0.110539", close(wn[1], -0.110539))
    check("rho_hat fell to 0.513119",
          st2 is not None and close(np.ravel(st2['rho_hat'])[0], 0.513119))
    hv = h
    check("samples 2 and 3 get the SAME delta",
          close(st['deltas'].ravel()[1], st['deltas'].ravel()[2], tol=1e-12))
    print(f"""
  WHY DO SAMPLES 2 AND 3 SHARE A DELTA?

  Their activations are {hv[1]:.6f} and {hv[2]:.6f}, which sum to
  {hv[1]+hv[2]:.6f} -- exactly 1. They are mirror images about 0.5,
  because z = -0.1 and z = +0.1. And h(1-h) is symmetric about 0.5,
  so both give {hv[1]*(1-hv[1]):.6f}. Everything else in delta_i is a
  batch-level constant.""")
else:
    for lbl in ("h matches the slides","rho_hat = 0.516611","KL = 0.213238",
                "dKL/drho_hat = 1.267845",
                "deltas = (0.052302, 0.052695, 0.052695)",
                "gradient = (0.104997, 0.105390)","w1 -> 0.189500",
                "w2 -> -0.110539","rho_hat fell to 0.513119",
                "samples 2 and 3 get the SAME delta"):
        check(lbl, False)

# ---- 2. how long to converge ---------------------------------------
print("\n" + "="*70)
print("2. ONE STEP MOVED IT A LITTLE. HOW MANY WOULD IT TAKE?")
print("="*70)
W2 = np.array([[0.2],[-0.1]])
marks = {1:None, 10:None, 100:None, 1000:None, 10000:None}
ok = True
for t in range(1, 10001):
    s = safe(sparsity_step, X, W2, RHO, 0.5, 0.1)
    if s is None: ok = False; break
    if t in marks: marks[t] = (float(np.ravel(s['rho_hat'])[0]), W2.ravel().copy())
    W2 = s['W_new']
if ok:
    print("     step      rho_hat        W")
    for t in sorted(marks):
        r, w = marks[t]
        print(f"   {t:>7}     {r:.6f}     ({w[0]:+.6f}, {w[1]:+.6f})")
    fin = float(np.ravel(safe(sparsity_step, X, W2, RHO, 0.5, 0.1)['rho_hat'])[0])
    print(f"\n   final rho_hat {fin:.6f}   target {RHO}")
    check("it converges to the target", close(fin, RHO, tol=1e-4))
    check("roughly a thousand steps gets there",
          marks[1000] is not None and abs(marks[1000][0]-RHO) < 0.005)
    check("ten steps does NOT", abs(marks[10][0]-RHO) > 0.2)
    print("""
  THE FIRST STEP MOVED rho_hat BY 0.0035 AND THAT IS FINE.

  The gradient is small by construction: beta/m divides it by 6, the
  sigmoid derivative h(1-h) <= 0.25 divides it again, and eta = 0.1
  once more. The sparsity term is meant to be a gentle, persistent
  pressure -- in a real network it is ONE contribution added to a much
  larger reconstruction gradient, not a shove.""")
else:
    for lbl in ("it converges to the target","roughly a thousand steps gets there",
                "ten steps does NOT"):
        check(lbl, False)

# ---- 3. KL against a squared penalty --------------------------------
print("\n" + "="*70)
print("3. WHY KL AND NOT (rho_hat - rho)^2 ?")
print("="*70)
grid = np.array([0.01,0.05,0.2,0.5,0.9,0.99,0.999])
kl = safe(kl_penalty, RHO, grid); dk = safe(kl_grad, RHO, grid)
if kl is not None and dk is not None:
    print("    rho_hat        KL      dKL/drho_hat    d(squared)/drho_hat")
    for r,k_,d_ in zip(grid, kl, dk):
        print(f"     {r:6.3f}  {k_:9.6f}   {d_:+12.2f}   {2*(r-RHO):+15.2f}")
    check("KL is zero exactly at rho_hat = rho",
          close(safe(kl_penalty,RHO,np.array([RHO])), [0.0], tol=1e-12))
    check("KL's gradient is negative when too quiet", dk[0] < -1)
    check("KL's gradient is positive when too loud", dk[-1] > 1)
    check("KL's gradient is unbounded; the squared one is not",
          abs(dk[-1]) > 100*abs(2*(grid[-1]-RHO)))
    print(f"""
  AT rho_hat = 0.999 -- a unit that is on essentially always, and so
  carrying no information at all -- the KL gradient is {dk[-1]:.1f}
  while the squared penalty's is {2*(grid[-1]-RHO):.2f}.

  The squared penalty's gradient is bounded by 2(1-rho) = 1.6 no matter
  how badly the constraint is violated. KL is UNBOUNDED at both ends:
  saturated units get an enormous corrective push, units near target
  are barely disturbed.

  There is a second reason, about shape rather than scale. A sigmoid
  activation is a probability-like quantity in (0,1), and KL is the
  natural divergence between two Bernoulli distributions. A squared
  difference ignores the geometry of that interval entirely.""")
else:
    for lbl in ("KL is zero exactly at rho_hat = rho",
                "KL's gradient is negative when too quiet",
                "KL's gradient is positive when too loud",
                "KL's gradient is unbounded; the squared one is not"):
        check(lbl, False)

# ---- 4. KL against L1 ------------------------------------------------
print("\n" + "="*70)
print("4. KL AGAINST L1: THE DEAD-UNIT PROBLEM")
print("="*70)
rng = np.random.default_rng(0)
B = rng.standard_normal((4,16)); Z = np.abs(rng.standard_normal((600,4)))
Xs = Z @ B; Xs = (Xs - Xs.mean(0))/Xs.std(0)
print("  600 points built from 4 non-negative parts, 16 dims,")
print("  code width 24 (OVERCOMPLETE).\n")
print("    penalty        recon      mean act   active/sample   dead")
res = {}
for pen in ("kl","l1"):
    for b in (0.5, 3.0):
        got = safe(train_sparse_ae, Xs, 24, b, RHO, pen)
        if got is None:
            print(f"    {pen.upper():<6} b={b:<4}  --"); res[(pen,b)] = None; continue
        We,be,Wd,bd = got
        H = sigmoid(Xs @ We + be); R = H @ Wd + bd
        err = ((Xs-R)**2).mean(); act = H.mean(0)
        dead = int((act < 0.02).sum()); per = (H > 0.5).sum(1).mean()
        res[(pen,b)] = (err, act.mean(), per, dead)
        print(f"    {pen.upper():<4} b={b:<4}  {err:9.6f}   {act.mean():8.4f}   "
              f"{per:10.2f}   {dead:4d}")
base = safe(train_sparse_ae, Xs, 24, 0.0)
if base is not None:
    We,be,Wd,bd = base
    H = sigmoid(Xs @ We + be)
    print(f"    {'none':<4} b=0.0   {((Xs-(H@Wd+bd))**2).mean():9.6f}   "
          f"{H.mean(0).mean():8.4f}   {(H>0.5).sum(1).mean():10.2f}   "
          f"{int((H.mean(0)<0.02).sum()):4d}")
kl3 = res.get(("kl",3.0)); l13 = res.get(("l1",3.0))
check("KL lands on the target activation",
      kl3 is not None and abs(kl3[1]-RHO) < 0.01)
check("L1 sails well past it", l13 is not None and l13[1] < 0.1)
check("KL leaves NO dead units", kl3 is not None and kl3[3] == 0)
check("L1 kills most of the layer", l13 is not None and l13[3] > 10)
check("and L1's reconstruction suffers for it",
      kl3 is not None and l13 is not None and l13[0] > 50*kl3[0])
if kl3 and l13:
    print(f"""
  AT THE SAME beta = 3, KL SITS AT {kl3[1]:.4f} AND L1 AT {l13[1]:.4f}.

  And look at the last column: L1 left {l13[3]} of 24 units DEAD -- mean
  activation under 0.02, contributing nothing, and never recovering,
  because a unit at zero has no gradient left. KL left {kl3[3]}.

  The reason is the -rho/rho_hat term, which DIVERGES as rho_hat -> 0.
  KL punishes a unit for being too QUIET as hard as for being too loud,
  so nothing can slide to zero and stay there. L1 has no such floor:
  it just pushes down, forever.""")

# ---- 5. what KL does NOT do -------------------------------------------
print("\n" + "="*70)
print("5. DOES A SPARSITY PENALTY STOP AN OVERCOMPLETE AE COPYING?")
print("="*70)
rng2 = np.random.default_rng(5)
XN = rng2.standard_normal((300,8)); XN = (XN - XN.mean(0))/XN.std(0)
print("  300 points of PURE 8-D NOISE. Code width 16 (overcomplete).")
print("  There is nothing here to learn -- exactly the Unit 4 trap.\n")
print("    beta     recon       mean act   mean per-unit SD")
sds = {}
for b in (0.0, 0.5, 2.0, 8.0):
    got = safe(train_sparse_ae, XN, 16, b)
    if got is None: print(f"    {b:5.1f}    --"); continue
    We,be,Wd,bd = got
    H = sigmoid(XN @ We + be)
    err = ((XN-(H@Wd+bd))**2).mean()
    sds[b] = (err, H.mean(0).mean(), H.std(0).mean(), H)
    print(f"    {b:5.1f}  {err:10.6f}   {H.mean(0).mean():8.4f}   {H.std(0).mean():14.4f}")
if 0.0 in sds and 2.0 in sds:
    a0, a2 = sds[0.0], sds[2.0]
    check("the penalty DOES bring mean activation to the target",
          abs(a2[1]-RHO) < 0.01)
    check("but per-unit VARIATION is unchanged", abs(a2[2]-a0[2]) < 0.02)
    check("and pure noise is STILL reconstructed", a2[0] < 0.01)
    # freeze the code at its mean and see what survives
    We,be,Wd,bd = safe(train_sparse_ae, XN, 16, 2.0)
    H = sigmoid(XN @ We + be)
    frozen = ((XN - (np.tile(H.mean(0),(300,1)) @ Wd + bd))**2).mean()
    print(f"\n    with the real code        {a2[0]:.6f}")
    print(f"    with every unit FROZEN    {frozen:.6f}   (= the total variance)")
    check("freezing the code destroys the reconstruction", frozen > 0.9)
    print(f"""
  READ THAT CAREFULLY, BECAUSE IT IS NOT WHAT THE SLIDES IMPLY.

  Mean activation fell from {a0[1]:.4f} to {a2[1]:.4f} -- the penalty did
  exactly what it promised. But the per-unit standard deviation stayed
  at about {a2[2]:.2f} THROUGHOUT, and pure noise is still reconstructed
  essentially perfectly.

  A sigmoid unit sitting at 0.2 and swinging between 0.1 and 0.3
  carries as much information as one sitting at 0.5 and swinging
  between 0.4 and 0.6. THE KL PENALTY CONSTRAINS WHERE EACH SIGMOID
  SITS. IT DOES NOT CLOSE ANY CHANNEL. Freezing the units proves it:
  the error jumps to the total variance, so they were all in use.

  So what IS it for? A code where few units are STRONGLY on per input
  (section 4 showed 12 -> 1.2 of 24 on structured data), a targeted
  activation level, and no dead units. Those are real and useful.
  Preventing the identity is not among them.""")

# ---- 6. a constraint that does bite ----------------------------------
print("\n" + "="*70)
print("6. TOP-k: A CONSTRAINT THAT ACTUALLY RESTRICTS CAPACITY")
print("="*70)
def train_ksparse(X, k, kk, iters=7000, lr=0.08, seed=1):
    n,d = X.shape
    rs = np.random.default_rng(seed)
    We = rs.standard_normal((d,k))*0.15; be = np.zeros(k)
    Wd = rs.standard_normal((k,d))*0.15; bd = np.zeros(d)
    for _ in range(iters):
        H = sigmoid(X @ We + be)
        Hs, M = top_k(H, kk)
        E = (Hs @ Wd + bd) - X
        dZ = ((E @ Wd.T) * 2/n * M) * H * (1-H)
        We -= lr*(X.T @ dZ); be -= lr*dZ.sum(0)
        Wd -= lr*(Hs.T @ E * 2/n); bd -= lr*(E.sum(0) * 2/n)
    H = sigmoid(X @ We + be); Hs,_ = top_k(H, kk)
    return ((X - (Hs @ Wd + bd))**2).mean()

tk = safe(top_k, np.array([[0.1,0.9,0.5,0.3]]), 2)
if tk is not None:
    print(f"  sanity: top_k([[0.1,0.9,0.5,0.3]], 2) kept {tk[0]}")
    check("top_k keeps exactly the 2 largest", close(tk[0], [[0,0.9,0.5,0]]))
    print("\n    units allowed to fire     reconstruction error")
    errs = {}
    for kk in (1,2,4,6,8,12,16):
        e = safe(train_ksparse, XN, 16, kk)
        if e is None: continue
        errs[kk] = e
        print(f"      {kk:>5}                   {e:18.6f}"
              + ("   <-- k = input dim" if kk==8 else ""))
    check("k=2 genuinely cannot reconstruct 8 dimensions",
          errs.get(2,0) > 0.1)
    check("and that is far worse than ANY beta managed",
          2.0 in sds and errs.get(2,0) > 50*sds[2.0][0])
    if 2 in errs and 2.0 in sds:
        print(f"""
  AT k=2 THE ERROR IS {errs[2]:.6f}. The network simply cannot route
  eight independent numbers through two open channels.

  The KL penalty on the same data never got above {max(v[0] for v in sds.values()):.6f},
  however hard it was applied.

  THAT IS THE DIFFERENCE BETWEEN DISCOURAGING ACTIVATION AND FORBIDDING
  IT. The KL penalty is a soft preference expressed in the loss; top-k
  is a hard constraint expressed in the architecture. Only the second
  one changes what the network CAN represent.""")
else:
    for lbl in ("top_k keeps exactly the 2 largest",
                "k=2 genuinely cannot reconstruct 8 dimensions",
                "and that is far worse than ANY beta managed"):
        check(lbl, False)

print("\n" + "="*70)
print(f"  {PASS} passed / {FAILED} failed")
print("="*70)
if FAILED and not SOLUTION:
    print("  Fill in the TODOs above, then run again.")
    print("  Stuck? `python3 lab.py --solution` runs the worked answers.")
elif not FAILED:
    print("""  Five things worth carrying out of this hour:
    1. rho_hat is a BATCH statistic -- per unit, across samples.
    2. The slides' update reproduces exactly: 0.516611 -> 0.513119,
       W -> (0.189500, -0.110539).
    3. KL beats a squared penalty because its gradient is UNBOUNDED.
    4. KL beats L1 because it targets a level and leaves no dead units.
    5. KL sparsity moves where each sigmoid SITS. Only a bottleneck,
       corruption, or top-k restricts what the network can represent.""")
