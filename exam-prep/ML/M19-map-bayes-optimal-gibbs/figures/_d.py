# Shared data for M19. Every number the companion, the figures and the lab
# quote comes from here, so they cannot drift apart.
import numpy as np

# ---- the deck's MAP example (CS11 slides 6-7) -------------------------
# prior  f(x) = 2x on [0,1];  likelihood  P(Y=y | X=x) = x (1-x)^(y-1)
def prior(x):      return 2.0 * x
def lik(x, y=3):   return x * (1.0 - x) ** (y - 1)
def post_un(x, y=3):                       # UNNORMALISED posterior
    return lik(x, y) * prior(x)
def evidence(y=3, n=2000001):              # P(Y=y), by fine quadrature
    g = np.linspace(0.0, 1.0, n)
    return float(np.trapezoid(post_un(g, y), g))
def post_norm(x, y=3):
    return post_un(x, y) / evidence(y)
def map_estimate(y=3, n=2000001):
    g = np.linspace(0.0, 1.0, n)
    return float(g[int(np.argmax(post_un(g, y)))])
def mle_estimate(y=3, n=2000001):
    g = np.linspace(1e-12, 1 - 1e-12, n)
    return float(g[int(np.argmax(lik(g, y)))])

# a prior f(x) = (a+1) x^a, so a=0 is uniform and larger a pushes x up
def prior_a(x, a):  return (a + 1.0) * x ** a
def map_with_a(a, y=3, n=200001):
    g = np.linspace(1e-12, 1 - 1e-12, n)
    return float(g[int(np.argmax(lik(g, y) * prior_a(g, a)))])

# ---- the Bayes-optimal example (CS11 slides 8, 11) --------------------
HPOST = {"h1": 0.4, "h2": 0.3, "h3": 0.3}
HVOTE = {"h1": {"+": 1.0, "-": 0.0},
         "h2": {"+": 0.0, "-": 1.0},
         "h3": {"+": 0.0, "-": 1.0}}
def class_scores(post=None, vote=None):
    post = HPOST if post is None else post
    vote = HVOTE if vote is None else vote
    return {v: sum(vote[h][v] * post[h] for h in post) for v in ("+", "-")}
def h_map(post=None):
    post = HPOST if post is None else post
    return max(post, key=post.get)
def bayes_optimal(post=None, vote=None):
    s = class_scores(post, vote)
    return max(s, key=s.get)

# ---- Gibbs vs Bayes optimal, in the theorem's own setting -------------
def gibbs_sweep(ntrains=(1, 2, 3, 4, 6, 8), nh=40, nx=12, trials=40000, seed=11):
    """Finite H, correct uniform prior, noise-free data, Gibbs drawn
    uniformly from the version space. Returns [(n, errG, errB, ratio)]."""
    rng = np.random.default_rng(seed)
    out = []
    for ntr in ntrains:
        eg = eb = 0.0
        for _ in range(trials):
            H = rng.integers(0, 2, (nh, nx))
            t = rng.integers(0, nh)
            idx = rng.permutation(nx)
            tr, te = idx[:ntr], idx[ntr:]
            if len(te) == 0:
                continue
            VS = np.where(np.all(H[:, tr] == H[t, tr], axis=1))[0]
            x = te[rng.integers(len(te))]
            truth = H[t, x]
            eg += float(np.mean(H[VS, x] != truth))
            p1 = float(np.mean(H[VS, x] == 1))
            bo = 1 if p1 > 0.5 else (0 if p1 < 0.5 else int(rng.integers(0, 2)))
            eb += float(bo != truth)
        eg /= trials; eb /= trials
        out.append((ntr, eg, eb, eg / eb if eb > 0 else float("inf")))
    return out

def _selfcheck():
    print("evidence P(Y=3)   = %.10f  (1/15 = %.10f)" % (evidence(), 1 / 15))
    print("MAP estimate      = %.6f   unnormalised posterior %.6f"
          % (map_estimate(), post_un(map_estimate())))
    print("normalised density at the MAP = %.6f" % post_norm(0.5))
    print("MLE estimate      = %.6f   (analytic 1/3 = %.6f)"
          % (mle_estimate(), 1 / 3))
    print("MAP with a uniform prior (a=0) = %.6f" % map_with_a(0.0))
    print("class scores      =", class_scores(), " hMAP =", h_map(),
          " Bayes optimal =", bayes_optimal())
    for r in gibbs_sweep(ntrains=(1, 4, 8), trials=4000):
        print("  n=%d  Gibbs %.5f  Bayes %.5f  ratio %.4f" % r)

if "PALETTE" not in dir():
    _selfcheck()
