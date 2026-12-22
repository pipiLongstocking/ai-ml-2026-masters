"""
UDL Unit 6 -- Likelihood-Based Models and Autoregressive Factorisation
=====================================================================

You will build the simplest possible generative model, watch it fail in
a way that is worth seeing, fix it two different ways, and then measure
exactly what the autoregressive factorisation does and does not buy.

    python3 lab.py              # your version
    python3 lab.py --solution   # the worked answers

With nothing filled in you should see 0 passed and every check FAILing.
"""
import sys, math, numpy as np

SOLUTION = "--solution" in sys.argv
np.set_printoptions(precision=6, suppress=True)


# ===================================================================
#  PART 1 -- A HISTOGRAM IS A GENERATIVE MODEL
# ===================================================================

def fit_histogram(x, edges):
    """Fit a histogram DENSITY on the given bin edges.

    Count how many points fall in each bin (np.histogram), turn the
    counts into probabilities, then divide by the BIN WIDTH to get a
    density -- otherwise it will not integrate to 1.
    Return an array of length len(edges)-1.
    """
    if SOLUTION:
        cnt, _ = np.histogram(x, bins=edges)
        width = edges[1] - edges[0]
        return cnt / cnt.sum() / width
    # TODO: counts -> probabilities -> density.
    pass


def histogram_nll(x, edges, dens):
    """Mean negative log-likelihood of x under the histogram density.

    Find each point's bin with np.digitize(x, edges) - 1, clipped to
    [0, B-1]. Return float('inf') if ANY point lands in a zero-density
    bin -- that is the model calling real data impossible, and it is
    the whole point of this section.
    """
    if SOLUTION:
        B = len(edges) - 1
        idx = np.clip(np.digitize(x, edges) - 1, 0, B - 1)
        d = dens[idx]
        if (d <= 0).any():
            return float('inf')
        return float(-np.log(d).mean())
    # TODO: look up each point's density, check for zeros, then -mean(log).
    pass


def inverse_cdf_sample(p, u):
    """Sample from a discrete distribution p by the inverse-CDF method.

    1. F = cumulative sum of p
    2. return the SMALLEST i with u <= F[i]
    u is an array of uniforms; return an array of indices.
    (np.searchsorted does step 2 for you.)

    One detail that bites: F[-1] can come out a hair below 1.0 in
    floating point, so a u very close to 1 would index past the end.
    Clip the result to [0, len(p)-1].
    """
    if SOLUTION:
        F = np.cumsum(p)
        return np.clip(np.searchsorted(F, u, side='left'), 0, len(p)-1)
    # TODO: cumsum, then searchsorted, then clip.
    pass


# ===================================================================
#  PART 2 -- PARAMETERIZED DISTRIBUTIONS
# ===================================================================

def gaussian_nll(x, mu, sigma):
    """Mean NLL of x under a single Gaussian.

        0.5*log(2*pi*sigma^2) + 0.5*((x-mu)/sigma)^2,  averaged
    """
    if SOLUTION:
        return float((0.5*np.log(2*np.pi*sigma**2)
                      + 0.5*((x-mu)/sigma)**2).mean())
    # TODO: one expression.
    pass


def fit_mixture_em(x, K=2, iters=300, seed=1):
    """Fit a K-component 1-D Gaussian mixture by EM (maximum likelihood).

    Initialise mu by choosing K points at random, sigma = x.std(),
    weights = 1/K. Then repeat:
        E:  P[i,k] = w[k] * N(x_i; mu_k, s_k);  R = P / P.sum(1, keepdims)
        M:  Nk = R.sum(0);  w = Nk/n
            mu = (R*x[:,None]).sum(0)/Nk
            s  = sqrt((R*(x[:,None]-mu)**2).sum(0)/Nk)
    Return (w, mu, s).
    """
    if SOLUTION:
        rs = np.random.default_rng(seed)
        mu = rs.choice(x, K); s = np.full(K, x.std()); w = np.ones(K)/K
        for _ in range(iters):
            P = w*np.exp(-0.5*((x[:,None]-mu)/s)**2)/(s*np.sqrt(2*np.pi))
            R = P/P.sum(1, keepdims=True)
            Nk = R.sum(0); w = Nk/len(x)
            mu = (R*x[:,None]).sum(0)/Nk
            s = np.sqrt((R*(x[:,None]-mu)**2).sum(0)/Nk) + 1e-9
        return w, mu, s
    # TODO: initialise, then alternate E and M.
    pass


def mixture_nll(x, w, mu, s):
    """Mean NLL of x under the mixture."""
    if SOLUTION:
        P = w*np.exp(-0.5*((x[:,None]-mu)/s)**2)/(s*np.sqrt(2*np.pi))
        return float(-np.log(P.sum(1)).mean())
    # TODO: sum the components, then -mean(log).
    pass


# ===================================================================
#  PART 3 -- THE CHAIN RULE
# ===================================================================

def factorise_and_rebuild(P):
    """Factorise a joint over 3 binary variables and multiply it back.

    P has shape (2,2,2). Compute
        p1    = p(x1)            by summing out x2 and x3
        p2g1  = p(x2|x1)         sum out x3, divide by p1
        p3g12 = p(x3|x1,x2)      divide P by its sum over x3
    then return the rebuilt array p1*p2g1*p3g12, shape (2,2,2).
    """
    if SOLUTION:
        p1 = P.sum((1,2))
        p2g1 = P.sum(2)/p1[:,None]
        p3g12 = P/P.sum(2)[:,:,None]
        return p1[:,None,None]*p2g1[:,:,None]*p3g12
    # TODO: three marginals/conditionals, then the product.
    pass


def ar_params_binary(D):
    """Parameters needed for an AR model over D binary variables when the
    conditionals are UNRESTRICTED.

        p(x1) needs 1, p(x2|x1) needs 2, p(x3|x<3) needs 4, ...
    Return the total.
    """
    if SOLUTION:
        return sum(2**j for j in range(D))
    # TODO: one line. (It has a closed form -- which is the point.)
    pass


# ===================================================================
#  PART 4 -- AUTOREGRESSIVE MODELS ON BINARY SEQUENCES
# ===================================================================

def nll_independent(tr, te):
    """Per-sequence NLL of an independent-Bernoulli-per-position model.

    Fit p_j = tr[:,j].mean() for each position, then score te.
    Clip probabilities away from 0 and 1 first.
    """
    if SOLUTION:
        p = np.clip(tr.mean(0), 1e-9, 1-1e-9)
        return float(-(te*np.log(p) + (1-te)*np.log(1-p)).sum(1).mean())
    # TODO: fit per-position means, then the Bernoulli log-likelihood.
    pass


def nll_markov(tr, te):
    """Per-sequence NLL of a FIRST-ORDER autoregressive model.

    p(x_0) from tr[:,0].mean(); then for each j >= 1 estimate
    p(x_j = 1 | x_{j-1} = v) for v in {0,1} from the training counts,
    and score the test set. Sum the per-position NLLs.
    """
    if SOLUTION:
        D = tr.shape[1]
        p0 = np.clip(tr[:,0].mean(), 1e-9, 1-1e-9)
        out = -(te[:,0]*np.log(p0) + (1-te[:,0])*np.log(1-p0)).mean()
        for j in range(1, D):
            cond = np.array([tr[tr[:,j-1]==v, j].mean() for v in (0,1)])
            cond = np.clip(cond, 1e-9, 1-1e-9)
            p = cond[te[:,j-1]]
            out += -(te[:,j]*np.log(p) + (1-te[:,j])*np.log(1-p)).mean()
        return float(out)
    # TODO: position 0, then a 2-entry conditional table per position.
    pass


def nll_full_history(tr, te):
    """Per-sequence NLL of an AR model conditioning on the WHOLE prefix.

    For position j, the prefix tr[:, :j] has 2^j possible values; index
    it as an integer key with (bits * 2**arange(j)).sum(1). Estimate
    p(x_j=1 | prefix) by Laplace-smoothed counts (+1 / +2) so unseen
    prefixes give 0.5 rather than a crash.
    """
    if SOLUTION:
        D = tr.shape[1]
        p0 = np.clip(tr[:,0].mean(), 1e-9, 1-1e-9)
        out = -(te[:,0]*np.log(p0) + (1-te[:,0])*np.log(1-p0)).mean()
        for j in range(1, D):
            w = 2**np.arange(j)
            ktr = (tr[:,:j]*w).sum(1); kte = (te[:,:j]*w).sum(1)
            tab = np.full(2**j, 0.5)
            for k in np.unique(ktr):
                m = ktr == k
                tab[k] = (tr[m,j].sum()+1)/(m.sum()+2)
            p = np.clip(tab[kte], 1e-9, 1-1e-9)
            out += -(te[:,j]*np.log(p) + (1-te[:,j])*np.log(1-p)).mean()
        return float(out)
    # TODO: as nll_markov, but key on the whole prefix with smoothing.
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

# the shared dataset: a smooth two-bump density on [0,1]
def truepdf(x):
    return (0.6*np.exp(-0.5*((x-0.3)/0.08)**2)/(0.08*np.sqrt(2*np.pi)) +
            0.4*np.exp(-0.5*((x-0.7)/0.12)**2)/(0.12*np.sqrt(2*np.pi)))
def draw(n, rs):
    out=[]
    while len(out) < n:
        x = rs.random(n*3); u = rs.random(n*3)*3.6
        out += list(x[u < truepdf(x)])
    return np.array(out[:n])
TR = draw(200, np.random.default_rng(0))
TE = draw(5000, np.random.default_rng(99))

# ---- 1. counting, and where it breaks -------------------------------
print("\n" + "="*70)
print("1. THE SIMPLEST GENERATIVE MODEL: COUNT")
print("="*70)
print("  200 training points from a smooth density on [0,1];")
print("  5000 held-out points to score on.\n")
print("    bins    training NLL    held-out NLL")
rows = {}
for B in (4, 8, 16, 32, 64, 128, 400):
    e = np.linspace(0, 1, B+1)
    d = safe(fit_histogram, TR, e)
    if d is None:
        print(f"    {B:>4}        --              --"); continue
    a = safe(histogram_nll, TR, e, d); b = safe(histogram_nll, TE, e, d)
    rows[B] = (a, b)
    fmt = lambda v: ("   +inf" if (v is not None and not np.isfinite(v))
                     else (f"{v:.4f}" if v is not None else "--"))
    print(f"    {B:>4}      {fmt(a):>10}      {fmt(b):>10}")
check("a 4-bin histogram generalises (finite held-out NLL)",
      4 in rows and rows[4][1] is not None and np.isfinite(rows[4][1]))
check("a 16-bin histogram does NOT",
      16 in rows and rows[16][1] is not None and not np.isfinite(rows[16][1]))
check("training NLL keeps improving as bins grow",
      400 in rows and 8 in rows and rows[400][0] < rows[8][0])
if 16 in rows and 400 in rows:
    print(f"""
  READ THE TWO COLUMNS AGAINST EACH OTHER.

  Training NLL falls all the way to {rows[400][0]:.4f} at 400 bins -- by its
  own training score, the finest histogram is the best model here.

  Held-out NLL is +INFINITY from 16 bins onward. One test point
  landed in a bin the training set never filled, the model gave
  it probability ZERO, and -log(0) is infinite.

  A MODEL THAT CALLS REAL DATA IMPOSSIBLE IS NOT SLIGHTLY WORSE.
  It is broken. And its training score cannot tell you so.""")

# ---- 2. sampling from it --------------------------------------------
print("\n" + "="*70)
print("2. SAMPLING: THE INVERSE-CDF TRICK")
print("="*70)
p = np.array([0.1, 0.4, 0.3, 0.2])
u = np.array([0.05, 0.3, 0.6, 0.95])
got = safe(inverse_cdf_sample, p, u)
if got is not None:
    print(f"  p = {p}")
    print(f"  F = {np.cumsum(p)}\n")
    for ui, gi in zip(u, got):
        print(f"    u = {ui:.2f}  ->  smallest i with u <= F[i]  ->  i = {gi}")
    check("inverse-CDF picks the right bins", close(got, [0,1,2,3]))
    rs = np.random.default_rng(5)
    big = safe(inverse_cdf_sample, p, rs.random(200000))
    if big is not None:
        emp = np.bincount(big, minlength=4)/len(big)
        print(f"\n  200,000 draws give empirical frequencies")
        print(f"    {np.round(emp,4)}")
        print(f"    against the model's {p}")
        check("and reproduces the distribution", close(emp, p, tol=0.005))
    print("""
  That is the whole sampling algorithm for a histogram. Lay the
  probabilities end to end on a line of length 1, throw a dart,
  see whose segment it lands in.""")
else:
    check("inverse-CDF picks the right bins", False)
    check("and reproduces the distribution", False)

# ---- 3. parameterized distributions ----------------------------------
print("\n" + "="*70)
print("3. FIT A FAMILY INSTEAD OF COUNTING")
print("="*70)
mu, sd = TR.mean(), TR.std()
g = safe(gaussian_nll, TE, mu, sd)
fit = safe(fit_mixture_em, TR, 2)
m = None
if fit is not None:
    w, mm, ss = fit
    m = safe(mixture_nll, TE, w, mm, ss)
floor = float(-np.log(truepdf(TE)).mean())
best_h = min([v[1] for v in rows.values()
              if v[1] is not None and np.isfinite(v[1])], default=None)
print("    model                          params    held-out NLL")
print(f"    best histogram                     7    "
      f"{best_h:.4f}" if best_h is not None else "    best histogram  --")
print(f"    one Gaussian                       2    "
      f"{g:.4f}" if g is not None else "    one Gaussian  --")
print(f"    2-component mixture                5    "
      f"{m:.4f}" if m is not None else "    2-component mixture  --")
print(f"    the TRUE density itself           --    {floor:.4f}")
if fit is not None:
    print(f"\n    fitted weights {np.round(w,4)}")
    print(f"    fitted means   {np.round(mm,4)}")
    print(f"    fitted sigmas  {np.round(ss,4)}")
check("the mixture beats the best histogram",
      m is not None and best_h is not None and m < best_h)
check("the mixture nearly matches the true density",
      m is not None and abs(m - floor) < 0.02)
check("one Gaussian is too simple to do either",
      g is not None and m is not None and g > m)
if m is not None:
    print(f"""
  FIVE PARAMETERS GET WITHIN {abs(m-floor):.4f} NATS OF THE TRUE DENSITY --
  a density the model was never shown and which is not even in
  its family.

  And notice the single Gaussian at {g:.4f}. A family that is too
  SIMPLE fails too. The win comes from a family that is expressive
  enough and no more -- which is the real lesson of this section,
  and the reason the rest of the unit is about choosing families.""")

# ---- 4. the chain rule ------------------------------------------------
print("\n" + "="*70)
print("4. THE CHAIN RULE IS AN IDENTITY")
print("="*70)
rng = np.random.default_rng(0)
P = rng.random((2,2,2)); P /= P.sum()
reb = safe(factorise_and_rebuild, P)
if reb is not None:
    err = float(np.abs(reb - P).max())
    print("  an ARBITRARY joint over three binary variables, no structure:")
    for a in range(2):
        for b in range(2):
            for c in range(2):
                print(f"    p({a},{b},{c}) = {P[a,b,c]:.6f}")
    print(f"\n  factorise as p(x1)p(x2|x1)p(x3|x1,x2), multiply back:")
    print(f"    largest discrepancy  {err:.3e}")
    check("the factorisation is exact", err < 1e-12)
    Pr = np.transpose(P, (2,0,1))
    reb2 = safe(factorise_and_rebuild, Pr)
    err2 = float(np.abs(reb2 - Pr).max()) if reb2 is not None else None
    print(f"  now reorder the variables to (x3, x1, x2) and repeat:")
    print(f"    largest discrepancy  {err2:.3e}" if err2 is not None else "    --")
    check("and exact under a DIFFERENT ordering", err2 is not None and err2 < 1e-12)
    print("""
  NO INDEPENDENCE WAS ASSUMED AND NO STRUCTURE IMPOSED. The chain
  rule holds for every joint distribution, in every ordering.
  That is what makes an autoregressive model fully expressive.""")
else:
    check("the factorisation is exact", False)
    check("and exact under a DIFFERENT ordering", False)

# ---- 5. what the chain rule does NOT buy ------------------------------
print("\n" + "="*70)
print("5. SO WHAT DOES THE FACTORISATION SAVE?")
print("="*70)
print("    D     full joint table    AR, unrestricted conditionals")
ok = True
for D in (2, 4, 8, 16):
    a = safe(ar_params_binary, D)
    if a is None: ok = False; print(f"    {D:>2}    {2**D-1:>14,}    --"); continue
    print(f"    {D:>2}    {2**D-1:>14,}    {a:>28,}")
check("they are the SAME count at D=8",
      safe(ar_params_binary, 8) == 2**8 - 1)
check("and at D=16", safe(ar_params_binary, 16) == 2**16 - 1)
if ok:
    print("""
  THE SAME NUMBER, EVERY TIME: 2^D - 1.

  The chain rule is a REPARAMETERISATION, not a compression.
  Writing p(x) as a product of conditionals saves nothing at all
  by itself. If an exam answer says otherwise, it is wrong.

  The saving comes from WHAT YOU PUT IN THE CONDITIONALS:
    restrict the dependence  -- first-order Markov needs 2D-1
    share one neural network -- a count independent of D entirely

  What the factorisation really buys is a CHANGE OF PROBLEM: one
  impossible density-estimation task becomes D ordinary supervised
  prediction tasks, which neural networks are good at.""")

# ---- 6. measured on correlated bits -----------------------------------
print("\n" + "="*70)
print("6. DOES IT HELP? MEASURE IT")
print("="*70)
rs = np.random.default_rng(3)
n, D = 4000, 8
X = np.zeros((n, D), int)
X[:,0] = rs.random(n) < 0.5
for j in range(1, D):
    X[:,j] = np.where(rs.random(n) < 0.15, 1-X[:,j-1], X[:,j-1])
tr, te = X[:3000], X[3000:]
H = -(0.85*math.log(0.85) + 0.15*math.log(0.15))
floor2 = math.log(2) + 7*H
a = safe(nll_independent, tr, te)
b = safe(nll_markov, tr, te)
c = safe(nll_full_history, tr, te)
print("  8 correlated bits: each equals the previous one with p = 0.85.")
print("  3000 train / 1000 held out.\n")
print("    model                        params    held-out NLL (nats)")
f = lambda v: f"{v:.6f}" if v is not None else "--"
print(f"    independent                       8    {f(a)}")
print(f"    first-order Markov               15    {f(b)}")
print(f"    full-history AR                 255    {f(c)}")
print(f"    the TRUE entropy                 --    {floor2:.6f}")
check("the Markov model beats the independent one",
      a is not None and b is not None and b < a)
check("it comes close to the true entropy",
      b is not None and abs(b - floor2) < 0.1)
check("the 255-parameter model is WORSE than the 15-parameter one",
      b is not None and c is not None and c > b)
if None not in (a, b, c):
    print(f"""
  IN BITS PER SEQUENCE: {a/math.log(2):.4f} independent, {b/math.log(2):.4f} autoregressive.

  The independent model needs EIGHT bits to store eight bits -- it
  has learned nothing about the structure and compresses not at
  all. Modelling the dependence is worth {(a-b)/math.log(2):.2f} bits per sequence.

  NOW THE THIRD ROW, WHICH IS THE INTERESTING ONE. Conditioning on
  the WHOLE prefix, with 255 free parameters, scores {c:.6f} --
  WORSE than the 15-parameter model, on 3000 samples.

  That is section 1's lesson one level up. Most of those 255
  prefixes were seen a handful of times, so their estimates are
  noise. More capacity, less generalisation. Expressiveness has
  to be paid for in data.""")

# ---- 7. the cost of sampling -------------------------------------------
print("\n" + "="*70)
print("7. THE PRICE EVERY AUTOREGRESSIVE MODEL PAYS")
print("="*70)
print("    data                      D        sequential passes to sample one")
for name, DD in (("the toy model", 2), ("binary MNIST", 28*28),
                 ("32x32 colour", 32*32*3), ("128x128 colour", 128*128*3)):
    print(f"    {name:<22}{DD:>7}        {DD:>10,}")
DD = 32*32*3
print(f"""
  THE SLIDES' FIGURE, CHECKED: 11 minutes for 16 images of 32x32
  on a Tesla K40.

    16 images x {DD} dims = {16*DD:,} sequential forward passes
    660 s / {16*DD:,} = {660/(16*DD)*1000:.1f} ms per pass

  entirely plausible for a convnet on that hardware. The slides'
  number is consistent with its own explanation.

  AND THE PASSES CANNOT BE OVERLAPPED, because x_j is an INPUT to
  the computation of p(x_{{j+1}} | x_<=j).

  TRAINING, by contrast, is fully parallel: the true x is known,
  so every conditional is evaluated on its true prefix at once.
  That asymmetry -- parallel to train, sequential to sample -- is
  the defining practical fact about this whole family of models.""")
# the sampler from part 2 is what ancestral sampling calls D times
_p1 = np.array([0.2275, 0.2812, 0.2662, 0.2252])
_T  = np.array([[0.6498,0.2315,0.0886,0.0300],[0.2075,0.5442,0.1867,0.0616],
                [0.0751,0.1835,0.5398,0.2016],[0.0259,0.0748,0.2487,0.6506]])
_rs = np.random.default_rng(11)
_s1 = safe(inverse_cdf_sample, _p1, _rs.random(40000))
_s2 = None
if _s1 is not None:
    _s2 = np.array([safe(inverse_cdf_sample, _T[a], np.array([u]))[0]
                    for a, u in zip(_s1, _rs.random(40000))])
    _joint = np.zeros((4,4))
    for a, b in zip(_s1, _s2):
        _joint[a, b] += 1
    _joint /= _joint.sum()
    _true = _p1[:,None] * _T
    print("  ANCESTRAL SAMPLING, run for real: draw x1, then x2 given x1.")
    print("  40,000 samples from the toy model of section 6 of the notes.\n")
    print("    empirical joint            model's joint")
    for a in range(4):
        print("    " + " ".join(f"{v:.4f}" for v in _joint[a]) +
              "      " + " ".join(f"{v:.4f}" for v in _true[a]))
    print(f"\n    largest discrepancy  {np.abs(_joint-_true).max():.4f}")
check("ancestral sampling reproduces the joint (TWO sequential passes)",
      _s2 is not None and np.abs(_joint - _true).max() < 0.01)

print("\n" + "="*70)
print(f"  {PASS} passed / {FAILED} failed")
print("="*70)
if FAILED and not SOLUTION:
    print("  Fill in the TODOs above, then run again.")
    print("  Stuck? `python3 lab.py --solution` runs the worked answers.")
elif not FAILED:
    print("""  Five things worth carrying out of this hour:
    1. A histogram scores +infinity on held-out data while its
       training score keeps improving. Training loss cannot tell
       you the model is broken.
    2. Five well-chosen parameters beat any histogram here, and a
       family that is too simple fails as surely as one too rich.
    3. Maximum likelihood IS KL minimisation -- the dropped term
       has no theta in it.
    4. The chain rule is exact, ordering-free, and saves NOTHING.
       The saving is in restricting or sharing the conditionals.
    5. Training is parallel; sampling is D sequential passes. That
       asymmetry defines the whole family.""")
