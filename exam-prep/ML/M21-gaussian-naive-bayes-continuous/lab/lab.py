"""
ML L21 -- Gaussian naive Bayes: the guided lab.

You will fit Gaussians to each class, classify a day whose Humidity is a real
number, discover that the deck's printed sigma^2 is not a variance, and watch
a product of densities underflow to exactly zero.

Fill in the three TODOs, then run:      python3 lab.py
Stuck? solution.py has the answers. All three are one-liners.
"""
import math
from fractions import Fraction as F

# --------------------------------------------------------------------------
# Slide 39's table. NOTE row 4's Sky is Rainy here -- on the earlier slide the
# same row was Sunny. That one cell is why there is no zero to smooth away.
# --------------------------------------------------------------------------
CATS = ["AirTemp", "Sky", "Wind", "Forecast"]
ROWS = [("Warm", "Sunny", "Strong", "Same",   85, "Yes"),
        ("Warm", "Sunny", "Strong", "Same",   80, "No"),
        ("Cold", "Rainy", "Strong", "Change", 70, "No"),
        ("Warm", "Rainy", "Breeze", "Same",   83, "Yes"),
        ("Hot",  "Sunny", "Breeze", "Same",   90, "No"),
        ("Cold", "Rainy", "Strong", "Change", 50, "No"),
        ("Warm", "Sunny", "Strong", "Change", 85, "Yes")]
QCAT = ("Warm", "Rainy", "Breeze", "Same")
QHUM = 60.0

YES = [r for r in ROWS if r[5] == "Yes"]
NO  = [r for r in ROWS if r[5] == "No"]
HUM = {"Yes": [r[4] for r in YES], "No": [r[4] for r in NO]}


# ==========================================================================
# TODO 1 -- the Gaussian density.
#
#     p(x) = 1 / (sigma * sqrt(2*pi))  *  exp( -(x-mu)^2 / (2*sigma^2) )
#
# Careful where the square lands: the constant has sigma to the FIRST power.
# ==========================================================================
def gaussian(x, mu, sigma):
    # TODO: return the density. Use math.exp, math.sqrt, math.pi.
    raise NotImplementedError("TODO 1")


# ==========================================================================
# TODO 2 -- fit a Gaussian to a list of values.
#
# Return (mean, variance). Use the MAXIMUM LIKELIHOOD variance: divide the
# summed squared deviations by n, NOT by n-1. That is what the lecture's
# equation uses and what sklearn's GaussianNB uses.
# ==========================================================================
def fit(values):
    # TODO: compute mu, then the average squared deviation from mu.
    # Hint: mu = sum(values)/len(values)
    #       var = sum((v-mu)**2 for v in values)/len(values)
    raise NotImplementedError("TODO 2")


# ==========================================================================
# TODO 3 -- the LOG score for one class.
#
#     log P(y) + sum over the four categorical factors of log P(x_i | y)
#               + log of the Gaussian density at QHUM
#
# Work in logs throughout -- that is the whole point of this step.
# ==========================================================================
def log_score(cls, ddof=0):
    rows = YES if cls == "Yes" else NO
    mu, var = fit(HUM[cls])
    if ddof == 1:                      # the other convention, for step 4
        var = var * len(rows) / (len(rows) - 1)
    sigma = math.sqrt(var)
    # TODO: start from math.log(prior), add math.log of each categorical
    # factor, then add math.log(gaussian(QHUM, mu, sigma)).
    # Hint:
    #   t = math.log(len(rows) / len(ROWS))
    #   for i in range(len(CATS)):
    #       t += math.log(sum(1 for r in rows if r[i] == QCAT[i]) / len(rows))
    #   return t + math.log(gaussian(QHUM, mu, sigma))
    raise NotImplementedError("TODO 3")


# --------------------------------------------------------------------------
# Written for you.
# --------------------------------------------------------------------------
def cat_factor(cls, i):
    rows = YES if cls == "Yes" else NO
    return F(sum(1 for r in rows if r[i] == QCAT[i]), len(rows))


def raw_score(cls, ddof=0):
    """The same score WITHOUT logs -- the thing that underflows."""
    rows = YES if cls == "Yes" else NO
    p = len(rows) / len(ROWS)
    for i in range(len(CATS)):
        p *= float(cat_factor(cls, i))
    mu, var = fit(HUM[cls])
    if ddof == 1:
        var = var * len(rows) / (len(rows) - 1)
    return p * gaussian(QHUM, mu, math.sqrt(var))


def main():
    # ---- step 1: the toy table ------------------------------------------
    print("=" * 70)
    print("STEP 1  Slide 38's toy table: fit X1 within class Y = 1")
    print("=" * 70)
    toy_x1 = [2.0, -1.2, 2.2]        # the three rows with Y = 1
    mu, var = fit(toy_x1)
    print("  values in class Y=1 : %s" % toy_x1)
    print("  mu  = (2 + (-1.2) + 2.2) / 3 = %.4f        slide says 1" % mu)
    print("  deviations squared  : %s"
          % ["%.4f" % ((v - mu) ** 2) for v in toy_x1])
    print("  var = (1 + 4.84 + 1.44) / 3  = %.4f     slide says 2.43" % var)
    assert abs(mu - 1.0) < 1e-12 and abs(var - 2.4267) < 1e-3, \
        "check TODO 2 -- divide by n, not n-1"
    print("""
  The value -1.2 sits far below the mean of 1 and contributes 4.84 of the
  7.28 total. Squaring removes the sign, so a point below the mean counts
  exactly as much as one equally far above.""")

    # ---- step 2: fit the Humidity Gaussians ------------------------------
    print()
    print("=" * 70)
    print("STEP 2  Fit a Gaussian to Humidity, separately per class")
    print("=" * 70)
    for cls in ("Yes", "No"):
        mu, var = fit(HUM[cls])
        print("  %-3s readings %-20s mu = %7.4f  var = %8.4f  sd = %7.4f"
              % (cls, HUM[cls], mu, var, math.sqrt(var)))
    print("""
  The three Yes days are all within two points of each other, so their
  curve is tall and narrow. The four No days sprawl from 50 to 90, so
  theirs is low and wide. The model has learned something real.""")

    # ---- step 3: classify -------------------------------------------------
    print()
    print("=" * 70)
    print("STEP 3  Classify the new day (Warm, Rainy, Breeze, Same, 60)")
    print("=" * 70)
    print("  %-22s %-16s %s" % ("factor", "given Yes", "given No"))
    print("  " + "-" * 52)
    print("  %-22s %-16s %s" % ("prior", F(3, 7), F(4, 7)))
    for i, c in enumerate(CATS):
        print("  %-22s %-16s %s"
              % ("P(%s)" % QCAT[i], cat_factor("Yes", i), cat_factor("No", i)))
    for cls in ("Yes", "No"):
        mu, var = fit(HUM[cls])
        d = gaussian(QHUM, mu, math.sqrt(var))
        z = abs(QHUM - mu) / math.sqrt(var)
        print("  %-22s %-16s  (%.1f sigmas from the %s mean)"
              % ("p(60 | %s)" % cls, "%.4e" % d, z, cls))
    sy, sn = raw_score("Yes"), raw_score("No")
    print()
    print("  Yes score = %.4e" % sy)
    print("  No  score = %.4e" % sn)
    print("  --> predicts %s, by about %d orders of magnitude"
          % ("Yes" if sy > sn else "No",
             round(abs(math.log10(sn) - math.log10(sy)))))
    print("""
  The four counted factors differ between classes by a factor of about 6.
  The Humidity factor differs by 10^143. One continuous feature, far
  enough from a tight class, overwhelms everything else in the product.""")

    # ---- step 4: the deck's sigma^2 --------------------------------------
    print()
    print("=" * 70)
    print("STEP 4  What ARE the deck's 1.15 and 17.08?")
    print("=" * 70)
    print("  %-6s %-12s %-14s %-12s %s"
          % ("class", "var /n", "var /(n-1)", "sd /n", "sd /(n-1)"))
    print("  " + "-" * 60)
    for cls, printed in (("Yes", 1.15), ("No", 17.08)):
        v = HUM[cls]; n = len(v); mu = sum(v) / n
        ss = sum((t - mu) ** 2 for t in v)
        row = (ss / n, ss / (n - 1), math.sqrt(ss / n), math.sqrt(ss / (n - 1)))
        print("  %-6s %-12.4f %-14.4f %-12.4f %.4f   <- slide prints %.2f"
              % (cls, row[0], row[1], row[2], row[3], printed))
        assert abs(row[3] - printed) < 0.01, "expected sd with /(n-1) to match"
    print("""
  Two independent matches: the quantity slide 39 labels sigma^2 is the
  STANDARD DEVIATION, computed with the (n-1) denominator. And slide 38,
  one slide earlier, used the /n VARIANCE. Two conventions, one wrong
  label, on consecutive slides.

  Does it change the answer?""")
    for ddof, lab in ((0, "MLE variance /n"), (1, "sample variance /(n-1)")):
        print("    %-26s Yes %.4e   No %.4e   -> %s"
              % (lab, raw_score("Yes", ddof), raw_score("No", ddof),
                 "Yes" if raw_score("Yes", ddof) > raw_score("No", ddof) else "No"))
    print("    %-26s Yes %.4e   No %.4e   -> No"
          % ("deck's 1.15 / 17.08 as sd",
             (3/7)*(1/3)*1.0*(1/3)*(2/3)*gaussian(60, 84.3333, 1.15),
             (4/7)*(1/2)*(1/4)*(1/4)*(1/2)*gaussian(60, 72.5, 17.08)))
    print("""
  No under every reading. The slip changes the arithmetic by fifteen
  orders of magnitude without changing the conclusion -- which is exactly
  the kind of error that survives a sanity check and still costs marks.""")

    # ---- step 5: underflow ------------------------------------------------
    print()
    print("=" * 70)
    print("STEP 5  Why real implementations take logs")
    print("=" * 70)
    mu, var = fit(HUM["Yes"])
    d = gaussian(QHUM, mu, math.sqrt(var))
    print("  one Humidity density for class Yes: %.4e" % d)
    print("  float64 becomes exactly 0.0 below about 5e-324.\n")
    print("  %-10s %-24s %s" % ("factors", "product (float64)", "log10, done properly"))
    print("  " + "-" * 60)
    for k in range(1, 6):
        p = d ** k
        print("  %-10d %-24s %.2f"
              % (k, ("%.4e" % p) if p > 0 else "0.0   <-- UNDERFLOW",
                 k * math.log10(d)))
    print("""
  No exception. No warning. Just a plausible-looking 0.0, and a
  comparison of 0 > 0 that returns whichever class was checked first.
  It gets worse as you ADD features -- the very thing you do to improve
  a model.""")
    ly, ln = log_score("Yes", 0), log_score("No", 0)
    print("  log score Yes = %.4f" % ly)
    print("  log score No  = %.4f" % ln)
    print("  No wins by %.2f log units, about 10^%d to one"
          % (ln - ly, round((ln - ly) / math.log(10))))
    assert ln > ly, "No should win in log space too"
    print("""
  Same verdict, computed entirely in a range a float handles comfortably.
  log is strictly increasing, so taking logs cannot change which class
  wins -- it only changes whether you can still see the answer.""")

    # ---- step 6: against sklearn -----------------------------------------
    print()
    print("=" * 70)
    print("STEP 6  Cross-check the Gaussian part against scikit-learn")
    print("=" * 70)
    try:
        import numpy as np
        from sklearn.naive_bayes import GaussianNB
        X = np.array([[r[4]] for r in ROWS], dtype=float)
        y = np.array([1 if r[5] == "Yes" else 0 for r in ROWS])
        g = GaussianNB(var_smoothing=0.0).fit(X, y)
        print("  sklearn means    : No %.4f   Yes %.4f"
              % (g.theta_[0][0], g.theta_[1][0]))
        print("  sklearn variances: No %.4f  Yes %.4f"
              % (g.var_[0][0], g.var_[1][0]))
        for cls, k in (("No", 0), ("Yes", 1)):
            mu, var = fit(HUM[cls])
            ok = abs(g.theta_[k][0] - mu) < 1e-9 and abs(g.var_[k][0] - var) < 1e-9
            print("  yours %-3s        : mu %.4f  var %.4f   identical: %s"
                  % (cls, mu, var, ok))
            assert ok, "sklearn uses the /n variance -- so should you"
        print("""
  sklearn's GaussianNB uses the /n (maximum likelihood) variance, the
  same one you implemented. Note var_smoothing=0.0 above: by default
  sklearn ADDS a tiny constant to every variance so that a zero-variance
  feature cannot divide by zero. That is the Gaussian cousin of the
  Laplace smoothing from the previous unit.""")
    except ImportError:
        print("  (scikit-learn not installed -- skipping)")

    print("""
=======================================================================
What you built
=======================================================================
  * The Gaussian density, and the habit of checking where sigma's square
    lands in the constant.
  * Class-conditional fitting: one mean and one variance per feature per
    class, estimated from that class's rows alone.
  * A mixed classifier -- four counted factors and one Gaussian factor in
    the same product -- reproducing the deck's worked example.
  * Proof that the deck's "sigma^2 = 1.15" is a standard deviation with
    the (n-1) denominator, by matching BOTH classes.
  * The underflow that kills naive implementations, and the log-space
    scoring that every real one uses instead.
""")


if __name__ == "__main__":
    main()
