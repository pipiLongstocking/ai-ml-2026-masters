"""
ML M3 --- lab: a preprocessing pipeline you can see through.

Four things, all on the deck's own numbers:
  1  the IQR outlier rule
  2  the three-sigma rule, and why it breaks where IQR does not
  3  min-max and z-score as FITTED objects
  4  what fitting a scaler before the split actually costs you

Fill in each TODO, then run:    python3 lab.py
"""

import math
import random

# the deck's exercise (its sorted list)
DECK = [10, 11, 11, 11, 12, 12, 13, 14, 14, 15, 17, 22]


# ------------------------------------------------------------------ helpers
def quantile(sorted_vals, q):
    """The median-of-halves quantile the deck uses: split the sorted list in
    two, take the median of the half you want. Given here so you can
    concentrate on the rule, not on the dozen competing quantile conventions."""
    n = len(sorted_vals)
    def med(a):
        m = len(a)
        return a[m // 2] if m % 2 else (a[m // 2 - 1] + a[m // 2]) / 2
    if q == 0.5:
        return med(sorted_vals)
    half = n // 2
    return med(sorted_vals[:half]) if q == 0.25 else med(sorted_vals[half + n % 2:])


def mean(v):
    return sum(v) / len(v)


def stdev(v):
    m = mean(v)
    return math.sqrt(sum((x - m) ** 2 for x in v) / len(v))


# ------------------------------------------------------------------ step 1
def iqr_bounds(values):
    """Return (q1, q3, iqr, lower, upper) using the 1.5 x IQR rule.

        IQR   = Q3 - Q1
        lower = Q1 - 1.5 * IQR
        upper = Q3 + 1.5 * IQR
    """
    s = sorted(values)
    # TODO 1: compute q1 and q3 with quantile(s, 0.25) and quantile(s, 0.75),
    #   then the IQR and the two fences. Return all five.
    return None


# ------------------------------------------------------------------ step 2
def sigma_bounds(values):
    """Return (mu, sigma, lower, upper) using the 3-sigma rule:
        lower = mu - 3 * sigma
        upper = mu + 3 * sigma
    """
    # TODO 2: use mean() and stdev() above.
    return None


# ------------------------------------------------------------------ step 3
class MinMax:
    """v' = (v - min) / (max - min), mapped to [0, 1]."""
    def fit(self, values):
        # TODO 3a: remember self.lo and self.hi from THESE values only.
        return self

    def transform(self, values):
        # TODO 3b: apply the stored lo/hi. Do NOT look at `values` to get them.
        return [None for v in values]


class ZScore:
    """v' = (v - mu) / sigma."""
    def fit(self, values):
        # TODO 4a: remember self.mu and self.sd from THESE values only.
        return self

    def transform(self, values):
        # TODO 4b: apply the stored mu/sd.
        return [None for v in values]


# --------------------------------------------------------------- the checks
def close(a, b, tol=1e-6):
    return a is not None and abs(a - b) < tol


def main():
    # ---------------------------------------------------------- step 1
    got = iqr_bounds(DECK)
    if got is None:
        print("TODO 1 not done yet --- iqr_bounds returns None.")
        return
    q1, q3, iqr, lo, hi = got
    print("step 1  the IQR rule on the deck's exercise\n")
    print(f"   data   {DECK}")
    for name, g, want in (("Q1", q1, 11.0), ("Q3", q3, 14.5), ("IQR", iqr, 3.5),
                          ("lower", lo, 5.75), ("upper", hi, 19.75)):
        print(f"   {'ok ' if close(g, want) else 'NO '} {name:<6} {g:>8}   (deck: {want})")
    outliers = [v for v in DECK if v < lo or v > hi]
    print(f"   {'ok ' if outliers == [22] else 'NO '} outliers {outliers}   (deck: [22])\n")
    if not all(close(g, w) for g, w in ((q1, 11.0), (q3, 14.5), (iqr, 3.5),
                                        (lo, 5.75), (hi, 19.75))):
        print("   fix step 1 before going on.")
        return

    # ---------------------------------------------------------- step 2
    got = sigma_bounds(DECK)
    if got is None:
        print("TODO 2 not done yet --- sigma_bounds returns None.")
        return
    mu, sd, slo, shi = got
    print("step 2  the same column, the other rule\n")
    print(f"   mu = {mu:.3f}   sigma = {sd:.3f}   fences {slo:.2f} to {shi:.2f}")
    print(f"   outliers by 3-sigma: {[v for v in DECK if v < slo or v > shi]}")
    print("   Note it finds NOTHING. With only 12 points one value sits inside")
    print("   3 standard deviations almost by construction -- 3-sigma is a blunt")
    print("   instrument on small samples.\n")

    print("   now inject ONE corrupt reading of 500 and look again:\n")
    bad = DECK + [500]
    _, _, _, blo, bhi = iqr_bounds(bad)
    bmu, bsd, bslo, bshi = sigma_bounds(bad)
    print(f"   IQR fences    {lo:.2f} to {hi:.2f}   ->   {blo:.2f} to {bhi:.2f}")
    print(f"   3-sigma fences {slo:.2f} to {shi:.2f}   ->   {bslo:.2f} to {bshi:.2f}")
    print(f"   the IQR upper fence moved by {abs(bhi-hi):.2f}")
    print(f"   the sigma upper fence moved by {abs(bshi-shi):.2f}")
    print("   Quartiles are ORDER statistics: moving one extreme value does not")
    print("   move them. The mean and standard deviation are not, so the rule")
    print("   that is hunting outliers is itself damaged by them.\n")

    # ---------------------------------------------------------- step 3
    income = [12000, 73600, 98000]
    mm = MinMax().fit([12000, 98000])
    # two points symmetric about 54000 give exactly mu = 54000, sigma = 16000
    zs = ZScore().fit([54000 - 16000, 54000 + 16000])
    a = mm.transform([73600])[0]
    b = zs.transform([73600])[0]
    if a is None or b is None:
        print("TODO 3 / 4 not done yet --- the scalers return None.")
        return
    print("step 3  the deck's worked scaling example\n")
    print(f"   {'ok ' if close(a, 0.716279, 1e-4) else 'NO '} min-max  $73,600 -> {a:.4f}   (deck: 0.716)")
    print(f"   {'ok ' if close(b, 1.225, 1e-4) else 'NO '} z-score  $73,600 -> {b:.4f}   (deck: 1.225)")
    j = 1
    while max(abs(v) / 10 ** j for v in income) >= 1:
        j += 1
    print(f"   -- decimal scaling: smallest j with max|v'| < 1 is j = {j},")
    print(f"      so 73600 / 10^{j} = {73600 / 10 ** j:.3f}")
    print("   Three different statements about the same income. Only the")
    print("   z-score is unaffected by who the richest person happens to be.\n")

    # ---------------------------------------------------------- step 4
    print("step 4  what fitting before the split costs\n")
    rng = random.Random(5)
    data = [rng.gauss(40, 8) for _ in range(400)]
    data.append(220.0)                     # one extreme value, and it lands in TEST
    train, test = data[:320], data[320:]

    honest = MinMax().fit(train).transform(test)
    leaked = MinMax().fit(data).transform(test)
    drift = max(abs(h - l) for h, l in zip(honest, leaked))
    over = [v for v in honest if v > 1.0]

    print(f"   fitted on TRAIN only   test values run {min(honest):.3f} to {max(honest):.3f}")
    print(f"   fitted on EVERYTHING   test values run {min(leaked):.3f} to {max(leaked):.3f}")
    print(f"   largest disagreement on a single test point: {drift:.3f}")
    print(f"   test points that landed ABOVE 1.0 in the honest version: {len(over)}")
    print()
    print("   Read those two ranges against each other.")
    print()
    print("   The honest scaler let test values escape [0, 1] -- one of them")
    print("   reached 4.5. That is CORRECT, not a bug. The test set is allowed")
    print("   to hold a value larger than anything in training; the real world")
    print("   will too. A scaler that silently prevents it is a scaler that has")
    print("   already seen the test set.")
    print()
    print("   The leaked scaler produced a tidy [0.037, 1.000] -- and that")
    print("   tidiness is the tell. It knew the maximum because the maximum was")
    print("   in the test set. ONE leaked number moved a single test feature by")
    print(f"   {drift:.2f}, and shifted every other test feature as well.")
    print()
    print("   Nothing you print will ever flag this. There is no error, no")
    print("   warning, no suspicious value -- only a score that is quietly too")
    print("   good. Split first. Fit on train. Always.")


if __name__ == "__main__":
    main()
