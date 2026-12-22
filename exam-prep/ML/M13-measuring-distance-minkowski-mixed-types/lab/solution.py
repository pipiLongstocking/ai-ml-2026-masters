"""
M13 lab -- Measuring Distance.  SOLUTION.

The three TODOs filled in.  Run it and read what it prints.
Everything else is written for you.

    python3 lab.py

The point of this lab is NOT to implement distance formulas -- those are three
lines each. It is to watch your choices change the answer.
"""
import math

# ---------------------------------------------------------------- TODO 1
def minkowski(a, b, h):
    """Minkowski distance of order h between two equal-length sequences.

        h = 1    -> Manhattan: the sum of the gaps
        h = 2    -> Euclidean: the straight-line distance
        h = inf  -> supremum:  the single largest gap

    Use  float("inf")  for the third case; Python's  math.inf  is the same
    value.  Check for it FIRST, because the general formula will overflow.

    General case:  ( sum of |a_f - b_f| ** h ) ** (1/h)
    """
    if h == float("inf"):
        return max(abs(x - y) for x, y in zip(a, b))
    return sum(abs(x - y) ** h for x, y in zip(a, b)) ** (1.0 / h)


# ---------------------------------------------------------------- TODO 2
def asym_binary(a, b):
    """Asymmetric binary distance between two sequences of 0/1 values.

    Build the four counts first:
        q -- positions where BOTH are 1
        r -- positions where a is 1 and b is 0
        s -- positions where a is 0 and b is 1
        t -- positions where BOTH are 0     <- counted, then thrown away

    Then return  (r + s) / (q + r + s).

    Note what is missing from that denominator.  t does not appear, which is
    the whole point: two patients who both tested negative for everything
    have not thereby shown they are similar.

    If q + r + s is 0 (the two objects are 1 nowhere at all), return 0.0 --
    there is no evidence either way, so call them identical.
    """
    q = sum(1 for x, y in zip(a, b) if x == 1 and y == 1)
    r = sum(1 for x, y in zip(a, b) if x == 1 and y == 0)
    s = sum(1 for x, y in zip(a, b) if x == 0 and y == 1)
    if q + r + s == 0:
        return 0.0
    return (r + s) / (q + r + s)


# ---------------------------------------------------------------- TODO 3
def zscore(column):
    """Return `column` rescaled to z-scores: (x - mean) / std.

    mean = sum / n
    std  = sqrt( sum of (x - mean)^2 / n )        <- population std, divide by n

    If std is 0 (every value identical), return a list of 0.0 the same
    length -- every value is exactly at the mean, so every z-score is zero.
    Dividing by zero here would give you nan and poison every distance
    downstream, which is a genuinely common bug.
    """
    n = len(column)
    mean = sum(column) / n
    var = sum((x - mean) ** 2 for x in column) / n
    std = math.sqrt(var)
    if std == 0:
        return [0.0] * n
    return [(x - mean) / std for x in column]


# ====================================================================
#  Everything below is written for you.
# ====================================================================

def banner(t):
    print("\n" + "=" * 68)
    print(t)
    print("=" * 68)


def step1():
    banner("STEP 1  --  the deck's four points, all three norms")
    P = {"x1": (1, 2), "x2": (3, 5), "x3": (2, 0), "x4": (4, 5)}
    pairs = [("x1", "x2"), ("x1", "x3"), ("x1", "x4"),
             ("x2", "x3"), ("x2", "x4"), ("x3", "x4")]
    print("  pair      L1       L2       Linf")
    for a, b in pairs:
        print("  %s-%s  %7.4f  %7.4f  %7.4f" % (
            a, b,
            minkowski(P[a], P[b], 1),
            minkowski(P[a], P[b], 2),
            minkowski(P[a], P[b], float("inf"))))

    print("\n  Rank the pairs under each norm:")
    for nm, h in (("L1", 1), ("L2", 2), ("Linf", float("inf"))):
        order = sorted(pairs, key=lambda k: minkowski(P[k[0]], P[k[1]], h))
        print("    %-5s %s" % (nm, "  ".join("%s-%s" % p for p in order)))
    print("\n  Identical orderings.  On this data the norm you pick makes no")
    print("  difference at all to which pair is closest.")


def step2():
    banner("STEP 2  --  but the norm CAN change the answer")
    q = (0, 0, 0, 0)
    A = (3, 3, 3, 3)
    B = (6, 1, 1, 1)
    print("  query  %s" % (q,))
    print("  A      %s   -- four medium gaps" % (A,))
    print("  B      %s   -- one large gap, three small\n" % (B,))
    for nm, h in (("L1  ", 1), ("L2  ", 2), ("Linf", float("inf"))):
        da, db = minkowski(q, A, h), minkowski(q, B, h)
        print("  %s   A = %6.4f   B = %6.4f   -> nearest is %s"
              % (nm, da, db, "A" if da < db else "B"))
    print("\n  L1 and Linf DISAGREE on the same two points.")
    print("  L1 adds the gaps up, so four medium errors beat one large one.")
    print("  Linf looks only at the worst gap, so the candidate that is")
    print("  never badly wrong wins instead.")


def step3():
    banner("STEP 3  --  the deck's three patients")
    # Gender is symmetric, so it is excluded.  The six asymmetric attributes
    # are Fever, Cough, Test-1..4, with Y and P as 1 and N as 0.
    REC = {"Jack": [1, 0, 1, 0, 0, 0],
           "Mary": [1, 0, 1, 0, 1, 0],
           "Jim":  [1, 1, 0, 0, 0, 0]}
    print("  columns: Fever Cough Test-1 Test-2 Test-3 Test-4")
    for k, v in REC.items():
        print("    %-5s %s" % (k, v))
    print("\n  asymmetric distances (shared negatives ignored):")
    for a, b, want in (("Jack", "Mary", 1/3), ("Jack", "Jim", 2/3),
                       ("Jim", "Mary", 3/4)):
        got = asym_binary(REC[a], REC[b])
        flag = "ok" if abs(got - want) < 1e-9 else "MISMATCH -- expected %.4f" % want
        print("    d(%-4s, %-4s) = %.4f   %s" % (a, b, got, flag))

    print("\n  Now the same three, treated as SYMMETRIC (t left in):")
    def sym(a, b):
        # the symmetric version keeps t, so the denominator is every column
        d = sum(1 for x, y in zip(a, b) if x != y)
        return d / len(a)
    for a, b in (("Jack", "Mary"), ("Jack", "Jim"), ("Jim", "Mary")):
        print("    d(%-4s, %-4s) = %.4f   (asymmetric said %.4f)"
              % (a, b, sym(REC[a], REC[b]), asym_binary(REC[a], REC[b])))
    print("\n  Every distance roughly halves.  The ordering happens to survive")
    print("  here, but every pair now looks far more alike than it is.")


def step4():
    banner("STEP 4  --  scaling changes who your nearest neighbour is")
    names = ["A", "B", "C"]
    salary = [52000.0, 54000.0, 71000.0]
    age = [26.0, 58.0, 27.0]
    qs, qa = 55000.0, 28.0

    print("  query: salary %.0f, age %.0f\n" % (qs, qa))
    print("  RAW:")
    raw = []
    for n, s, a in zip(names, salary, age):
        d = minkowski((s, a), (qs, qa), 2)
        raw.append((d, n))
        print("    %s  salary %6.0f  age %2.0f   d = %10.4f" % (n, s, a, d))
    raw.sort()
    print("    nearest = %s" % raw[0][1])

    # z-score the two columns TOGETHER with the query, so the query is
    # transformed by exactly the same numbers as the data.
    zs = zscore(salary + [qs])
    za = zscore(age + [qa])
    print("\n  Z-SCORED:")
    std = []
    for i, n in enumerate(names):
        d = minkowski((zs[i], za[i]), (zs[-1], za[-1]), 2)
        std.append((d, n))
        print("    %s  salary %6.3f  age %6.3f   d = %.4f" % (n, zs[i], za[i], d))
    std.sort()
    print("    nearest = %s" % std[0][1])

    if raw[0][1] != std[0][1]:
        print("\n  *** THE NEAREST NEIGHBOUR CHANGED: %s -> %s ***"
              % (raw[0][1], std[0][1]))
        print("  Raw, salary spans ~19000 and age spans 32, so the distance is")
        print("  essentially the salary gap and age contributes nothing.")
        print("  The raw answer was decided by a storage convention, not by you.")
    else:
        print("\n  The nearest neighbour did not change on this data.")


def step5():
    banner("STEP 5  --  the curse of dimensionality, measured")
    import random
    rng = random.Random(7)
    print("  1000 points scattered uniformly in a unit cube, query at the centre.\n")
    print("    dims   nearest   farthest   (far-near)/near")
    for p in (1, 2, 3, 5, 10, 20, 50, 100):
        pts = [[rng.random() for _ in range(p)] for _ in range(1000)]
        c = [0.5] * p
        ds = sorted(minkowski(x, c, 2) for x in pts)
        near, far = ds[0], ds[-1]
        print("    %4d  %8.4f  %9.4f   %12.4f"
              % (p, near, far, (far - near) / near))
    print("\n  Watch the last column fall.  In 3 dimensions the farthest point")
    print("  is about 9x further than the nearest.  By 100 dimensions it is")
    print("  under 0.4x further -- everything is at roughly the same distance,")
    print("  and 'nearest neighbour' has stopped picking out anybody.")

    print("\n  And how much of a cube is within 10% of a face?")
    for p in (1, 2, 3, 10, 20, 50):
        core = 0.8 ** p
        print("    %4d dims:  middle %8.6f    shell %8.6f" % (p, core, 1 - core))
    print("\n  At 20 dimensions 99% of the volume is in the shell.")
    print("  In high dimensions there is no 'middle' left to be in.")


if __name__ == "__main__":
    step1(); step2(); step3(); step4(); step5()
    print("\n" + "=" * 68)
    print("Done.  The through-line: every number above changed because of a")
    print("CHOICE -- which norm, whether to standardise, whether shared")
    print("negatives count.  None of them was decided by the data alone.")
    print("=" * 68)
