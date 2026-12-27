"""
UDL Unit 8 -- Normalizing Flows: Change of Variables, NICE and RealNVP
======================================================================

You will build a RealNVP coupling flow from scratch in NumPy -- no deep
learning framework -- and, more importantly, you will PROVE it is a flow:
invert it to machine precision, and check your cheap analytic
log-determinant against a brute-force numerical Jacobian.

    python3 lab.py              # your version
    python3 lab.py --solution   # the worked answers
    python3 solution.py         # the same worked answers

With nothing filled in you should see 0 passed and every check FAILing.

Six parts:
  1. the forward affine coupling and its log-determinant
  2. its exact inverse
  3. composition of several layers, accumulating the log-determinant
  4. the log-likelihood under a standard Gaussian base
  5. a numerical Jacobian, to CHECK your analytic log-determinant
  6. training a small flow on two moons, and sampling from it
"""
import sys
import numpy as np

SOLUTION = "--solution" in sys.argv
np.set_printoptions(precision=6, suppress=True, linewidth=150)

_passed = 0
_failed = 0


def check(name, ok, detail=""):
    global _passed, _failed
    if ok:
        _passed += 1
        print(f"  [PASS] {name}" + (f"   {detail}" if detail else ""))
    else:
        _failed += 1
        print(f"  [FAIL] {name}" + (f"   {detail}" if detail else ""))


def close(a, b, tol=1e-9):
    if a is None or b is None:
        return False
    return np.allclose(np.asarray(a, float), np.asarray(b, float), atol=tol, rtol=0)


# ===================================================================
#  The conditioner from the companion's worked example.
#  It is deliberately fixed and simple so you can check it by hand:
#      alpha = (0.5*za[0], -za[1])        mu = (za[1], 2*za[0])
#  Remember the whole point: this function is only ever EVALUATED,
#  never inverted, so it may be anything at all.
# ===================================================================
def demo_conditioner(za):
    alpha = np.array([0.5 * za[0], -za[1]])
    mu = np.array([za[1], 2.0 * za[0]])
    return alpha, mu


# ===================================================================
#  PART 1 -- the forward affine coupling layer
# ===================================================================

def coupling_forward(z, conditioner, d):
    """One RealNVP affine coupling layer, running z -> x.

    The first d coordinates are COPIED.  The rest are scaled and shifted
    by parameters the conditioner reads off the copied half:

        x[:d] = z[:d]
        alpha, mu = conditioner(z[:d])
        x[d:] = z[d:] * exp(alpha) + mu

    Return (x, logdet) where logdet = log|det dx/dz| = sum(alpha).
    """
    if SOLUTION:
        z = np.asarray(z, float)
        za = z[:d]
        alpha, mu = conditioner(za)
        x = np.concatenate([za, z[d:] * np.exp(alpha) + mu])
        return x, float(np.sum(alpha))
    # TODO: build x and its log-determinant.
    return None, None


# ===================================================================
#  PART 2 -- the exact inverse
# ===================================================================

def coupling_inverse(x, conditioner, d):
    """Undo one coupling layer, running x -> z.

    The copied half arrives untouched, so you can re-run the conditioner
    FORWARDS on it and then undo the scale and shift:

        z[:d] = x[:d]
        alpha, mu = conditioner(x[:d])
        z[d:] = (x[d:] - mu) * exp(-alpha)

    Return (z, logdet) where logdet = log|det dz/dx| = -sum(alpha).
    """
    if SOLUTION:
        x = np.asarray(x, float)
        xa = x[:d]
        alpha, mu = conditioner(xa)
        z = np.concatenate([xa, (x[d:] - mu) * np.exp(-alpha)])
        return z, float(-np.sum(alpha))
    # TODO: invert the layer. The conditioner is NOT inverted.
    return None, None


# ===================================================================
#  PART 3 -- composing layers
# ===================================================================

def flow_forward(z, layers):
    """Run z through every layer in order, accumulating the log-determinant.

    layers is a list of (conditioner, d, flip) triples.  Because
    determinants multiply, the LOG-determinants simply add.

    When flip is True, REVERSE the coordinate order before the layer and
    reverse it back afterwards.  This is how RealNVP alternates its masks:
    without it the first d coordinates would be copied by every layer and
    the flow could never change them at all.  A permutation has
    |det| = 1, so it contributes nothing to the log-determinant.

    Return (x, total_logdet).
    """
    if SOLUTION:
        x = np.asarray(z, float)
        total = 0.0
        for conditioner, d, flip in layers:
            if flip:
                x = x[::-1]
            x, ld = coupling_forward(x, conditioner, d)
            if flip:
                x = x[::-1]
            total += ld
        return x, total
    # TODO: loop over the layers, flipping where asked, and add the log-dets.
    return None, None


def flow_inverse(x, layers):
    """Run x back to z through the layers in REVERSE order.

    Return (z, total_logdet) with total_logdet = log|det dz/dx|.
    """
    if SOLUTION:
        z = np.asarray(x, float)
        total = 0.0
        for conditioner, d, flip in reversed(layers):
            if flip:
                z = z[::-1]
            z, ld = coupling_inverse(z, conditioner, d)
            if flip:
                z = z[::-1]
            total += ld
        return z, total
    # TODO: reverse the list, invert each layer, add the log-determinants.
    return None, None


# ===================================================================
#  PART 4 -- the log-likelihood
# ===================================================================

def log_prob_base(z):
    """log N(z; 0, I) for a single point z.

        log p(z) = -0.5*||z||^2 - (n/2)*log(2*pi)
    """
    if SOLUTION:
        z = np.asarray(z, float)
        n = z.size
        return float(-0.5 * np.sum(z * z) - 0.5 * n * np.log(2 * np.pi))
    # TODO: the standard Gaussian log-density.
    return None


def log_prob_flow(x, layers):
    """Exact log p(x) under the flow -- no bound, no approximation.

        log p(x) = log p_Z(f(x)) + log|det df/dx|

    where f is the INVERSE flow, taking data to noise.
    """
    if SOLUTION:
        z, logdet = flow_inverse(x, layers)
        return float(log_prob_base(z) + logdet)
    # TODO: push x back to z, then add the base log-density and the log-det.
    return None


# ===================================================================
#  PART 5 -- the numerical Jacobian  (the check that matters)
# ===================================================================

def numerical_logdet(fn, z, eps=1e-6):
    """Brute-force log|det J| of fn at z, by central differences.

    Build the full n-by-n Jacobian one column at a time:

        J[:, j] = (fn(z + eps*e_j) - fn(z - eps*e_j)) / (2*eps)

    then return log|det J| using np.linalg.slogdet.

    This is the O(n^3) cost that flows are designed to avoid -- here we
    pay it ONCE, on a tiny problem, purely to verify the cheap formula.
    """
    if SOLUTION:
        z = np.asarray(z, float)
        n = z.size
        J = np.zeros((n, n))
        for j in range(n):
            e = np.zeros(n)
            e[j] = eps
            J[:, j] = (fn(z + e) - fn(z - e)) / (2 * eps)
        sign, logabsdet = np.linalg.slogdet(J)
        return float(logabsdet)
    # TODO: build the Jacobian column by column, then slogdet it.
    return None


# ===================================================================
#  PART 6 -- train a small flow on two moons
# ===================================================================

def two_moons(n, rng, noise=0.08):
    """The classic two-crescent dataset, written out by hand."""
    k = n // 2
    t = np.pi * rng.random(k)
    outer = np.stack([np.cos(t), np.sin(t)], 1)
    t = np.pi * rng.random(n - k)
    inner = np.stack([1 - np.cos(t), 0.5 - np.sin(t)], 1)
    X = np.concatenate([outer, inner], 0)
    X += noise * rng.standard_normal(X.shape)
    return (X - X.mean(0)) / X.std(0)


def make_mlp_conditioner(theta, h):
    """A 1 -> h -> 2 tanh MLP, packed from the flat vector theta.

    Returns a conditioner(za) -> (alpha, mu) for the n=2, d=1 case.
    alpha is squashed by tanh so the scale cannot explode early on.
    """
    i = 0
    W1 = theta[i:i + h].reshape(h, 1); i += h
    b1 = theta[i:i + h]; i += h
    W2 = theta[i:i + 2 * h].reshape(2, h); i += 2 * h
    b2 = theta[i:i + 2]; i += 2

    def conditioner(za):
        hid = np.tanh(W1 @ np.atleast_1d(za) + b1)
        out = W2 @ hid + b2
        return np.tanh(out[0:1]), out[1:2]

    return conditioner


N_PARAM_PER_LAYER = lambda h: h + h + 2 * h + 2


def build_layers(theta, n_layers, h):
    """Slice theta into n_layers conditioners, alternating which half is copied.

    Alternating matters: a coordinate that is only ever COPIED is never
    transformed, so the flow could not change it at all.
    """
    per = N_PARAM_PER_LAYER(h)
    layers = []
    for k in range(n_layers):
        cond = make_mlp_conditioner(theta[k * per:(k + 1) * per], h)
        layers.append((cond, 1, k % 2 == 1))   # alternate which half is copied
    return layers


def mean_nll(theta, X, n_layers, h):
    """Average negative log-likelihood of X under the flow given by theta.

    This is the training objective from the companion:
        -log p_Z(f(x)) - log|det df/dx|
    """
    if SOLUTION:
        layers = build_layers(theta, n_layers, h)
        total = 0.0
        for x in X:
            total += log_prob_flow(x, layers)
        return float(-total / len(X))
    # TODO: average -log p(x) over the dataset.
    return None


def train(X, n_layers=3, h=5, steps=120, lr=0.08, seed=0, verbose=True):
    """Finite-difference gradient descent -- no autograd anywhere.

    For each parameter we nudge it up and down and watch the loss. That is
    2*P forward passes per step, which is hopeless at scale and perfectly
    fine here, where P is about 60.
    """
    rng = np.random.default_rng(seed)
    P = N_PARAM_PER_LAYER(h) * n_layers
    theta = 0.1 * rng.standard_normal(P)
    eps = 1e-4
    history = []
    for s in range(steps):
        base = mean_nll(theta, X, n_layers, h)
        if base is None:
            return None, None, None
        g = np.zeros(P)
        for j in range(P):
            e = np.zeros(P); e[j] = eps
            g[j] = (mean_nll(theta + e, X, n_layers, h)
                    - mean_nll(theta - e, X, n_layers, h)) / (2 * eps)
        theta = theta - lr * g
        history.append(base)
        if verbose and (s % 20 == 0 or s == steps - 1):
            print(f"      step {s:4d}   mean NLL = {base:.4f}")
    return theta, history, build_layers(theta, n_layers, h)


def sample(layers, n, rng):
    """Draw from the flow: sample the base, then push it FORWARDS."""
    if SOLUTION:
        out = []
        for _ in range(n):
            z = rng.standard_normal(2)
            x, _ = flow_forward(z, layers)
            out.append(x)
        return np.array(out)
    # TODO: sample z ~ N(0, I) and run it through flow_forward.
    return None


# ===================================================================
#  the checks
# ===================================================================

def main():
    print(__doc__.split("Six parts:")[0].strip())
    print()

    # ---- PART 1 -------------------------------------------------
    print("PART 1 -- forward affine coupling")
    z = np.array([1.0, 2.0, 3.0, 4.0])
    x, ld = coupling_forward(z, demo_conditioner, 2)
    # alpha = (0.5, -2), mu = (2, 2); exp(0.5)=1.648721, exp(-2)=0.135335
    want_x = np.array([1.0, 2.0, 6.946164, 2.541341])
    check("copied half is untouched", close(x[:2] if x is not None else None, [1.0, 2.0], 1e-12))
    check("transformed half matches the companion", close(x, want_x, 1e-6),
          f"got {np.round(x, 6) if x is not None else None}")
    check("log|det| = sum(alpha) = -1.5", close(ld, -1.5, 1e-12), f"got {ld}")

    # ---- PART 2 -------------------------------------------------
    print("\nPART 2 -- the exact inverse")
    # Invert the EXACT x, not the 6-decimal printed version -- see below.
    zz, ld2 = coupling_inverse(x, demo_conditioner, 2) if x is not None else (None, None)
    check("inverse recovers z to machine precision", close(zz, z, 1e-12),
          f"got {np.round(zz, 12) if zz is not None else None}")
    check("inverse log|det| is the negative", close(ld2, 1.5, 1e-12), f"got {ld2}")
    # Inverting the ROUNDED values can only be as good as the rounding:
    # six printed decimals buy you about six decimals back, not sixteen.
    zr, _ = coupling_inverse(want_x, demo_conditioner, 2)
    check("inverting the 6-dp printed x recovers z to ~1e-6",
          close(zr, z, 1e-5) and not close(zr, z, 1e-12),
          f"got {np.round(zr, 8) if zr is not None else None}")

    # ---- PART 3 -------------------------------------------------
    print("\nPART 3 -- composing layers")
    rng = np.random.default_rng(7)
    def c1(za): return np.array([0.3 * za[0], 0.1]), np.array([za[1], -za[0]])
    def c2(za): return np.array([-0.2, 0.4 * za[1]]), np.array([0.5 * za[0], za[1]])
    layers = [(c1, 2, False), (c2, 2, True), (demo_conditioner, 2, False)]
    z0 = np.array([0.4, -1.1, 0.7, 0.2])
    xf, ldf = flow_forward(z0, layers)
    zb, ldb = flow_inverse(xf, layers) if xf is not None else (None, None)
    check("flow_forward returns a point and a log-det", xf is not None and ldf is not None)
    check("flow_inverse undoes the whole stack", close(zb, z0, 1e-10),
          f"got {np.round(zb, 10) if zb is not None else None}")
    check("forward and inverse log-dets cancel", close(ldf, -ldb, 1e-12) if ldf is not None and ldb is not None else False,
          f"{ldf} vs {ldb}")

    # ---- PART 4 -------------------------------------------------
    print("\nPART 4 -- the log-likelihood")
    lp = log_prob_base(np.array([0.0, 0.0]))
    check("log N(0;0,I) in 2-D = -log(2*pi)", close(lp, -np.log(2 * np.pi), 1e-12), f"got {lp}")
    lp2 = log_prob_base(np.array([1.0, -0.5, 2.0]))
    want = -0.5 * (1 + 0.25 + 4) - 1.5 * np.log(2 * np.pi)
    check("log N for a 3-D point", close(lp2, want, 1e-12), f"got {lp2}")
    lpx = log_prob_flow(xf, layers) if xf is not None else None
    check("log p(x) is finite and negative", lpx is not None and np.isfinite(lpx) and lpx < 0,
          f"got {lpx}")

    # ---- PART 5 -------------------------------------------------
    print("\nPART 5 -- numerical Jacobian vs the cheap formula")
    lin = lambda v: np.array([2 * v[0], 0.5 * v[1], 4 * v[2], 3 * v[3]])
    nld = numerical_logdet(lin, np.zeros(4))
    check("numerical log|det| of diag(2,0.5,4,3) = log 12",
          close(nld, np.log(12.0), 1e-6), f"got {nld}")
    if xf is not None:
        f_fwd = lambda v: flow_forward(v, layers)[0]
        nld2 = numerical_logdet(f_fwd, z0)
        check("ANALYTIC log-det matches the brute-force Jacobian",
              close(nld2, ldf, 1e-5), f"numeric {nld2} vs analytic {ldf}")
    else:
        check("ANALYTIC log-det matches the brute-force Jacobian", False)

    # ---- PART 6 -------------------------------------------------
    print("\nPART 6 -- train on two moons")
    rng = np.random.default_rng(1)
    X = two_moons(120, rng)
    probe = mean_nll(np.zeros(N_PARAM_PER_LAYER(5) * 3), X, 3, 5)
    check("mean_nll returns a finite number", probe is not None and np.isfinite(probe),
          f"got {probe}")
    if probe is not None:
        theta, hist, trained = train(X, steps=45, verbose=True)
        check("training reduced the mean NLL",
              hist is not None and hist[-1] < hist[0] - 0.02,
              f"{hist[0]:.4f} -> {hist[-1]:.4f}" if hist else "")
        S = sample(trained, 200, np.random.default_rng(3)) if trained else None
        check("sampling produces 200 two-dimensional points",
              S is not None and S.shape == (200, 2) and np.all(np.isfinite(S)))
        if S is not None:
            dm = np.abs(S.mean(0) - X.mean(0))
            check("samples land near the data, not at the origin",
                  bool(np.all(dm < 0.6)), f"mean gap {np.round(dm, 3)}")
            # Without alternating masks the first coordinate is copied by
            # every layer, so the flow would hand back the base Gaussian
            # unchanged in that direction. Check BOTH coordinates moved.
            zc = np.array([[0.3, -0.8], [1.2, 0.4], [-0.6, 1.5]])
            moved = np.array([np.abs(flow_forward(v, trained)[0] - v) for v in zc])
            check("the flow transforms BOTH coordinates, not just one",
                  bool(np.all(moved.max(0) > 1e-3)),
                  f"max move per coord {np.round(moved.max(0), 4)}")
    else:
        check("training reduced the mean NLL", False)
        check("sampling produces 200 two-dimensional points", False)
        check("samples land near the data, not at the origin", False)
        check("the flow transforms BOTH coordinates, not just one", False)

    print("\n" + "=" * 70)
    print(f"  {_passed} passed / {_failed} failed")
    print("=" * 70)
    if _failed:
        print("  Fill in the TODOs above, then run again.")
        print("  Stuck? `python3 lab.py --solution` runs the worked answers.")
    else:
        print("""
  What you just proved:

    1. A coupling layer splits the vector: half copied, half scaled and
       shifted by a network reading ONLY the copied half.
    2. That is why the inverse is exact and cheap -- the network is
       re-run forwards, never inverted.
    3. The Jacobian is triangular, so its log-determinant is just
       sum(alpha): O(n) instead of O(n^3).
    4. Part 5 is the proof. The brute-force Jacobian agrees with the
       cheap formula, so the shortcut is not a shortcut at all.
    5. Stacking layers adds log-determinants, and alternating which half
       is copied is what lets every coordinate move.
""")
    return 0 if _failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
