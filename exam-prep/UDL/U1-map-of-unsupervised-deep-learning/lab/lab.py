"""
UDL U1 LAB — Why counting works, and then stops working
=======================================================

Fifteen minutes. Fill in each TODO, run `python3 lab.py`, and read what
it prints. Check yourself with `python3 lab.py --solution`.

You will build the simplest density estimator there is — a histogram —
watch it converge perfectly, and then watch it fall off a cliff.
"""
import sys, math, random
from collections import Counter

USE_SOLUTION = "--solution" in sys.argv
if USE_SOLUTION:
    from solution import *

PASS = FAILED = 0

def check(label, got, want, tol=1e-9):
    global PASS, FAILED
    if got is None:
        print(f"  [    ] {label}: not implemented yet"); FAILED += 1; return
    ok = (abs(got - want) <= tol) if isinstance(want, (int, float)) and not isinstance(want, bool) \
         else (got == want)
    print(f"  [{'PASS' if ok else 'FAIL'}] {label}: got {got!r}, want {want!r}")
    PASS += ok; FAILED += not ok

def safe(fn, *a):
    """Call fn, returning None if the student's code is not filled in yet."""
    try:
        r = fn(*a)
        return None if r is None else r
    except Exception:
        return None

def head(t):
    print("\n" + "=" * 68); print("  " + t); print("=" * 68)


TRUE_P = [0.05, 0.08, 0.14, 0.22, 0.24, 0.15, 0.08, 0.04]
K = len(TRUE_P)


def draw(n, seed):
    r = random.Random(seed)
    return r.choices(range(K), weights=TRUE_P, k=n)


# ---------------------------------------------------------------- 1
if not USE_SOLUTION:
    def histogram_fit(samples, k):
        """Return the maximum-likelihood histogram: a list of k probabilities,
        each the fraction of samples equal to that value."""
        # TODO: count the samples and divide by len(samples)
        return None

    def total_variation(p, q):
        """Total-variation distance: half the sum of |p_i - q_i|."""
        # TODO
        return None


head("1. COUNTING IS THE MAXIMUM-LIKELIHOOD ANSWER")
print("""
  The true distribution over 8 values:
""")
print("    " + "  ".join(f"{v:.2f}" for v in TRUE_P))
print("""
  The histogram estimator is just: count, then divide. Nothing else.
  It is unbiased, and it is also the maximum-likelihood fit — no other
  distribution over these 8 values assigns the data higher probability.
""")

NS = (40, 400, 8000, 200000)
REPS = 40
fits, mean_tv = {}, {}
for n in NS:
    fits[n] = histogram_fit(draw(n, seed=11 + n), K)
    if fits[n]:
        tvs = [total_variation(histogram_fit(draw(n, seed=1000 * r + n), K), TRUE_P)
               for r in range(REPS)]
        mean_tv[n] = sum(tvs) / REPS
        print(f"  n = {n:>6}   mean TV over {REPS} draws = {mean_tv[n]:.5f}"
              f"   (one draw: {total_variation(fits[n], TRUE_P):.5f})")

check("histogram sums to 1", safe(lambda: sum(fits[400])), 1.0, tol=1e-9)
check("TV shrinks with n",
      safe(lambda: total_variation(fits[200000], TRUE_P)
                   < total_variation(fits[40], TRUE_P)), True)

if mean_tv:
    ratio = mean_tv[NS[0]] / mean_tv[NS[-1]]
    pred = math.sqrt(NS[-1] / NS[0])
    print(f"""
  THE ERROR FALLS LIKE 1/sqrt(n), the usual rate for an average.
  From n = {NS[0]} to n = {NS[-1]} is a factor of {NS[-1]//NS[0]} in data.
  The square-root law predicts the error falls by sqrt({NS[-1]//NS[0]}) = {pred:.1f}.
  It actually fell by {ratio:.1f}.

  WHY AVERAGE OVER {REPS} DRAWS? Because a SINGLE draw's TV distance is
  itself a random quantity — look at the two columns above, which differ
  by a visible amount at every n. The 1/sqrt(n) law describes the
  EXPECTED error, so you only see it cleanly once you average.
  That is worth remembering whenever a single run seems to contradict a rate.

  No modelling assumption was needed. On 8 values, counting is the answer.
""")


# ---------------------------------------------------------------- 2
if not USE_SOLUTION:
    def log_likelihood(model, samples):
        """Sum of log p(x) over samples. Return float('-inf') if the model
        gives probability 0 to any observed sample."""
        # TODO
        return None


head("2. THE ZERO-PROBABILITY PROBLEM")
print("""
  Here is the flaw that kills the histogram, visible already at k = 8.

  Fit on a TINY sample, then score a FRESH sample. If the training data
  happened to miss a value, the model says that value is impossible —
  and one impossible observation makes the whole log-likelihood -inf.
""")

scored = False
worst = None
for seed in range(300):
    tr = draw(12, seed=seed)
    if len(set(tr)) < K:
        worst = (seed, tr); break

if worst:
    seed, tr = worst
    missing = sorted(set(range(K)) - set(tr))
    m = histogram_fit(tr, K)
    if m:
        te = draw(500, seed=9999)
        ll = log_likelihood(m, te)
        print(f"  Trained on 12 samples (seed {seed}).")
        print(f"  Values never seen: {missing} — the model assigns them probability 0.")
        print(f"  Scored on 500 fresh samples: log-likelihood = {ll}")
        check("unseen value gives -inf", ll == float("-inf"), True)
        scored = True
        print(f"""
  AND THOSE VALUES ARE NOT RARE. Together they carry
  {sum(TRUE_P[i] for i in missing):.1%} of the real probability mass.
  The model did not merely underestimate them. It ruled them out.

  THIS IS THE WHOLE PROBLEM IN MINIATURE. A histogram can only assign
  probability to cells it has seen. In 8 dimensions you can patch it with
  smoothing. In 784 you cannot, because you will never see most cells.
""")
if not scored:
    check("unseen value gives -inf", None, True)


# ---------------------------------------------------------------- 3
if not USE_SOLUTION:
    def cells(d):
        """Number of distinct d-pixel binary images."""
        # TODO
        return None

    def samples_for_coverage(d, per_cell):
        """Samples needed so each cell is seen `per_cell` times on average."""
        # TODO
        return None


head("3. THE CLIFF")
IMAGENET = 1281167
print(f"""
  Now the same estimator on binary images. A d-pixel binary image has
  2^d possible values. To estimate each cell's probability you need to
  SEE each cell — call it 100 times each to get two digits of accuracy.

  Reference point: all of ImageNet is {IMAGENET:,} images.
""")

if cells(1):
    print(f"  {'d':>4} {'cells = 2^d':>22} {'samples for 100 each':>24}  verdict")
    print("  " + "-" * 70)
    for d in (8, 14, 21, 28, 100, 784):
        c, need = cells(d), samples_for_coverage(d, 100)
        if need < IMAGENET:
            v = "fine"
        elif c < IMAGENET:
            v = "need more data than ImageNet"
        else:
            v = "more CELLS than ImageNet has images"
        cs = f"{c:,}" if c < 10**15 else f"~10^{len(str(c))-1}"
        ns = f"{need:,}" if need < 10**15 else f"~10^{len(str(need))-1}"
        print(f"  {d:>4} {cs:>22} {ns:>24}  {v}")

    d_star = next(d for d in range(1, 60) if samples_for_coverage(d, 100) > IMAGENET)
    d_cells = next(d for d in range(1, 60) if cells(d) > IMAGENET)
    print(f"""
  READ THE TABLE AS A CLIFF, NOT A SLOPE.

  At d = {d_star} — {d_star} pixels, a postage stamp — you already need more
  images than ImageNet contains just to count properly.
  At d = {d_cells} there are more CELLS than ImageNet has images, so most cells
  must be empty no matter how you collect data.
  At d = 784 (a 28x28 MNIST digit) there are {len(str(cells(784)))} digits' worth of cells.

  The histogram does not get worse. It stops being an estimator.
""")

check("cells(10)", safe(cells, 10), 1024)
check("samples_for_coverage(10, 100)", safe(samples_for_coverage, 10, 100), 102400)
check("first d needing more than ImageNet",
      safe(lambda: next(d for d in range(1, 60)
                        if samples_for_coverage(d, 100) > IMAGENET)), 14)
check("first d with more cells than ImageNet",
      safe(lambda: next(d for d in range(1, 60) if cells(d) > IMAGENET)), 21)


# ---------------------------------------------------------------- 4
if not USE_SOLUTION:
    def can_score(family):
        """Return 'exact', 'approx' or 'no' — can this family evaluate p(x)?
        Families: autoregressive, flow, vae, diffusion, energy, gan."""
        # TODO
        return None

    def sample_cost(family, d):
        """Network evaluations to draw ONE sample of dimension d.
        Autoregressive models need one per dimension; the others need one."""
        # TODO
        return None


head("4. THE TAXONOMY IS ONE QUESTION")
print("""
  Every generative model family is an answer to: CAN YOU EVALUATE p(x),
  and if so, exactly? Fill in the table and the structure appears.
""")

FAMS = ["autoregressive", "flow", "vae", "diffusion", "energy", "gan"]
if can_score("gan"):
    print(f"  {'family':<16} {'score p(x)':<12} {'sample cost (d=784)':>20}")
    print("  " + "-" * 52)
    for f in FAMS:
        print(f"  {f:<16} {can_score(f):<12} {sample_cost(f, 784):>20,}")

    print("""
  NOTICE THE TRADE, WHICH IS NOT A COINCIDENCE.

  The one family with an EXACT likelihood and a flexible architecture —
  autoregressive — is also the SLOWEST to sample from, by a factor of 784.
  It must generate one dimension at a time because each conditional
  depends on the ones before it. That is the same property that makes
  the likelihood exact.

  The family that samples fastest — the GAN, one forward pass — cannot
  score at all. There is no p(x) in it to evaluate.

  SO "WHICH MODEL IS BEST?" HAS NO ANSWER. "Which can do the two things
  I need?" always does.
""")

check("gan cannot score", safe(can_score, "gan"), "no")
check("autoregressive scores exactly", safe(can_score, "autoregressive"), "exact")
check("vae only approximates", safe(can_score, "vae"), "approx")
check("autoregressive sampling costs d passes", safe(sample_cost, "autoregressive", 784), 784)
check("gan sampling costs 1 pass", safe(sample_cost, "gan", 784), 1)


# ---------------------------------------------------------------- 5
if not USE_SOLUTION:
    def bits_per_dim(log_lik, n, d):
        """Convert a total log-likelihood (natural log) over n samples of
        dimension d into average bits per dimension: -ll / (n * d * ln 2)."""
        # TODO
        return None


head("5. LIKELIHOOD IS A COMPRESSION RATE")
print("""
  One reason scoring matters: log-likelihood IS a code length. A model
  that assigns an image probability p can encode it in about log2(1/p)
  bits. Papers report "bits per dimension" for exactly this reason.
""")

if bits_per_dim(-1.0, 1, 1) is not None:
    n, d = 100, 784
    for name, ll in [("uniform over 2^784", -n * 784 * math.log(2)),
                     ("a weak model", -n * 784 * math.log(2) * 0.6),
                     ("a good model", -n * 784 * math.log(2) * 0.15)]:
        print(f"  {name:<22} {bits_per_dim(ll, n, d):.3f} bits/dim")

    print("""
  A UNIFORM MODEL COSTS EXACTLY 1 BIT PER PIXEL — it has learned nothing,
  so it cannot beat storing the raw bits. Every fraction below 1 is
  structure the model found and the raw encoding missed.

  THIS IS WHY A GAN CANNOT BE SCORED ON THIS AXIS AT ALL. No p(x), no
  code length, no bits per dimension — the number is simply undefined.
""")

check("uniform binary = 1 bit/dim",
      safe(bits_per_dim, -100 * 784 * math.log(2), 100, 784), 1.0)
check("half the log-lik halves the rate",
      safe(bits_per_dim, -50 * 784 * math.log(2), 100, 784), 0.5)


# ---------------------------------------------------------------- done
head(f"{PASS} passed, {FAILED} failed")
if FAILED and not USE_SOLUTION:
    print("""
  Fill in the TODOs above, then run again.
  Stuck? `python3 lab.py --solution` runs the reference answers.
""")
