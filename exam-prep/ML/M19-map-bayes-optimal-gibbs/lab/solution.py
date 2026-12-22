"""
ML L19 lab (SOLUTION) -- MAP, the Bayes optimal classifier, and Gibbs.

All three TODOs filled in. Run the file, and read what it prints.
You will watch a prior move an estimate, watch the most probable
hypothesis disagree with the most probable classification, and
watch the Gibbs factor-of-two bound hold up under simulation.

    python3 lab.py
"""
import numpy as np

# the deck's example (CS11 slides 6-7)
#   prior      f(x) = 2x  on [0,1]
#   likelihood P(Y=y | X=x) = x (1-x)^(y-1)
OBSERVED_Y = 3

# the three-hypothesis voting example (CS11 slides 8, 11)
HPOST = {"h1": 0.4, "h2": 0.3, "h3": 0.3}
HVOTE = {"h1": {"+": 1.0, "-": 0.0},
         "h2": {"+": 0.0, "-": 1.0},
         "h3": {"+": 0.0, "-": 1.0}}


# =====================================================================
# TODO 1 -- the unnormalised posterior
#
#   posterior(x)  PROPORTIONAL TO  likelihood(x) * prior(x)
#                 = x(1-x)^(y-1)  *  2x
#
# Return 0.0 outside [0,1], where the prior is zero.
# x arrives as a numpy array, so use numpy operations (np.where),
# not a Python `if`.
# =====================================================================
def posterior_un(x, y=OBSERVED_Y):
    inside = (x >= 0.0) & (x <= 1.0)
    val = x * (1.0 - x) ** (y - 1) * (2.0 * x)
    return np.where(inside, val, 0.0)


# =====================================================================
# TODO 2 -- the most probable CLASSIFICATION
#
# For each label v, add up the posterior mass of every hypothesis that
# votes for it:
#
#   P(v | D) = sum over h of  P(v | h) * P(h | D)
#
# Return a dict {label: score}. Use HPOST and HVOTE.
# =====================================================================
def class_scores(post=HPOST, vote=HVOTE):
    return {v: sum(vote[h][v] * post[h] for h in post) for v in ("+", "-")}


# =====================================================================
# TODO 3 -- one step of the Gibbs algorithm
#
# Gibbs picks ONE hypothesis at random, drawn ACCORDING TO the posterior
# (not uniformly -- a hypothesis with twice the probability should be
# picked twice as often), then uses it to classify.
#
# Return the label that the drawn hypothesis votes for.
# rng.choice takes a `p=` argument for exactly this.
# =====================================================================
def gibbs_once(rng, post=HPOST, vote=HVOTE):
    names = list(post)
    h = names[int(rng.choice(len(names), p=[post[n] for n in names]))]
    return "+" if vote[h]["+"] == 1 else "-"


# =====================================================================
#                      nothing below here needs editing
# =====================================================================
def main():
    print("=" * 68)
    print("STEP 1  --  is the prior even legal?")
    print("=" * 68)
    g = np.linspace(0, 1, 2000001)
    area = float(np.trapezoid(2 * g, g))
    print("  integral of f(x) = 2x over [0,1]  =  %.10f" % area)
    print("  A density must integrate to 1. It does. Thirty seconds, and")
    print("  it rules out a transcription error before it costs you the")
    print("  whole question.")

    print()
    print("=" * 68)
    print("STEP 2  --  MAP on the deck's example, three ways")
    print("=" * 68)
    p = posterior_un(g)
    best = float(g[int(np.argmax(p))])
    print("  unnormalised posterior = 2x^2(1-x)^2")
    print()
    print("  (a) brute force over 2,000,001 values of x :  %.6f" % best)
    print("  (b) the deck's algebra, 4x(1-x)(1-2x) = 0  :  roots",
          [0.0, 0.5, 1.0])
    print("  (c) evaluated at each root:")
    for r in (0.0, 0.5, 1.0):
        v = float(posterior_un(np.array([r]))[0])
        tag = "  <-- the maximum" if abs(r - 0.5) < 1e-9 else "      (a minimum)"
        print("        x = %.1f   posterior = %.6f%s" % (r, v, tag))
    print()
    print("  A derivative of zero marks a FLAT SPOT, not necessarily a peak.")
    print("  Two of these three roots are minima where the posterior is 0.")

    print()
    print("=" * 68)
    print("STEP 3  --  what did the prior actually do?")
    print("=" * 68)
    gg = np.linspace(1e-12, 1 - 1e-12, 2000001)
    lik = gg * (1 - gg) ** (OBSERVED_Y - 1)
    mle = float(gg[int(np.argmax(lik))])
    print("  MLE  (likelihood alone)        x = %.6f   (exactly 1/3 = %.6f)"
          % (mle, 1 / 3))
    print("  MAP  (likelihood x prior 2x)   x = %.6f" % best)
    print()
    print("  The prior 2x RISES with x: it says larger x was more plausible")
    print("  before any data arrived. So it pulls the estimate up, from")
    print("  0.333 to 0.500. The data pulled one way, the prior pulled the")
    print("  other, and MAP landed between them.")
    print()
    print("  Now make the prior flat and watch MAP collapse onto MLE:")
    print("       prior         MAP estimate")
    for a, name in [(0.0, "uniform (a=0)"), (0.5, "2x^0.5  "),
                    (1.0, "2x      "), (3.0, "4x^3    "), (8.0, "9x^8    ")]:
        pr = (a + 1.0) * gg ** a
        est = float(gg[int(np.argmax(lik * pr))])
        note = "   == MLE" if abs(est - mle) < 1e-4 else ""
        print("    %-16s %.6f%s" % (name, est, note))
    print()
    print("  A uniform prior multiplies every candidate by the same constant,")
    print("  which cannot change which candidate is largest. That is the whole")
    print("  proof that MLE is MAP with a flat prior.")

    print()
    print("=" * 68)
    print("STEP 4  --  h_MAP is NOT the most probable classification")
    print("=" * 68)
    print("  posteriors:", {k: v for k, v in HPOST.items()},
          " (sum %.2f)" % sum(HPOST.values()))
    print("  votes:      h1 -> +,  h2 -> -,  h3 -> -")
    print()
    hmap = max(HPOST, key=HPOST.get)
    hmap_vote = [v for v in "+-" if HVOTE[hmap][v] == 1][0]
    sc = class_scores()
    print("  h_MAP is %s, the single most probable hypothesis, and it votes '%s'"
          % (hmap, hmap_vote))
    print()
    print("  but summing the posterior mass behind each LABEL:")
    for v in "+-":
        terms = " + ".join("%.1f*%.1f" % (HVOTE[h][v], HPOST[h]) for h in HPOST)
        print("    P(%s | D) = %s = %.2f" % (v, terms, sc[v]))
    print("    (check: they sum to %.2f)" % sum(sc.values()))
    print()
    bo = max(sc, key=sc.get)
    print("  Bayes optimal classification: '%s'   with probability %.2f"
          % (bo, sc[bo]))
    print("  h_MAP's vote:                 '%s'" % hmap_vote)
    print("  THEY DISAGREE." if bo != hmap_vote else "  They agree.")
    print("""
      h2 and h3 each lose to h1 individually, but together they carry
      0.3 + 0.3 = 0.6 of the posterior against h1's 0.4. Asking "what
      does the most probable hypothesis think?" is a DIFFERENT QUESTION
      from "what is the most probable label?" -- and only the second one
      is the classification you were asked for.""")

    print()
    print("=" * 68)
    print("STEP 5  --  Gibbs: one random hypothesis, twice the error")
    print("=" * 68)
    rng = np.random.default_rng(3)
    N = 200000
    draws = [gibbs_once(rng) for _ in range(N)]
    frac = {v: draws.count(v) / N for v in "+-"}
    print("  %d Gibbs draws on the example above:" % N)
    for v in "+-":
        print("    picked '%s'  %6.2f%%   (posterior says %.2f)"
              % (v, 100 * frac[v], sc[v]))
    print()
    print("  Gibbs reproduces the posterior over labels -- it does not")
    print("  compute it. It just samples from it, one draw at a time.")
    print()
    print("  Score them against a truth drawn from that same posterior:")
    acc_bo = sc[bo]
    acc_g = sum(sc[v] ** 2 for v in "+-")
    print("    Bayes optimal always says '%s', which is correct      %.0f%%"
          % (bo, 100 * acc_bo))
    print("    Gibbs samples, and agrees with the truth  %.1f%%" % (100 * acc_g))
    print("      (= %.1f^2 + %.1f^2, the chance both draws land together)"
          % (sc["+"], sc["-"]))
    print("    so  err_Bayes = %.2f,  err_Gibbs = %.2f,  ratio %.2f  <= 2"
          % (1 - acc_bo, 1 - acc_g, (1 - acc_g) / (1 - acc_bo)))
    print()
    print("  Note what Bayes optimal does NOT do: it is not right every")
    print("  time. It is right %.0f%% of the time here, which is simply the"
          % (100 * acc_bo))
    print("  best any method can manage against this posterior.")
    print()
    print("  And the bound, simulated in the theorem's own setting:")
    print("  40 hypotheses, correct uniform prior, noise-free data.")
    print("    %-9s %-13s %-13s %s" % ("n_train", "E[err Gibbs]", "E[err Bayes]", "ratio"))
    ok = True
    for n, eg, eb, r in _gibbs_sweep():
        flag = "<= 2  OK" if r <= 2.02 else "VIOLATES BOUND"
        if r > 2.02:
            ok = False
        print("    %-9d %-13.5f %-13.5f %.3f  %s" % (n, eg, eb, r, flag))
    print()
    print("  bound held in every row: %s" % ok)
    print("""
      Read two things off that table. Gibbs is ALWAYS worse -- the ratio
      never drops below 1, and it should not, because throwing away all
      but one hypothesis cannot help. And it is never close to twice as
      bad: the worst row here is about 1.22. The factor of 2 is a
      worst-case guarantee, and it holds only under the theorem's own
      conditions -- a correct prior over a hypothesis space the truth
      actually lives in.""")


def _gibbs_sweep(nh=40, nx=12, trials=12000, seed=11):
    rng = np.random.default_rng(seed)
    out = []
    for ntr in (1, 2, 3, 4, 6, 8):
        eg = eb = 0.0
        for _ in range(trials):
            H = rng.integers(0, 2, (nh, nx))
            t = rng.integers(0, nh)
            idx = rng.permutation(nx)
            tr, te = idx[:ntr], idx[ntr:]
            VS = np.where(np.all(H[:, tr] == H[t, tr], axis=1))[0]
            x = te[rng.integers(len(te))]
            truth = H[t, x]
            eg += float(np.mean(H[VS, x] != truth))
            p1 = float(np.mean(H[VS, x] == 1))
            bo = 1 if p1 > 0.5 else (0 if p1 < 0.5 else int(rng.integers(0, 2)))
            eb += float(bo != truth)
        eg /= trials
        eb /= trials
        out.append((ntr, eg, eb, eg / eb if eb > 0 else float("inf")))
    return out


if __name__ == "__main__":
    main()
