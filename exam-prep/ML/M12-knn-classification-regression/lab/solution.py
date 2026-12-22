"""
ML M12 -- Instance-Based Learning: k-Nearest Neighbours
=======================================================

You will build kNN from nothing: the distance, the neighbour search, the vote.
Then you will reproduce both of the lecture's worked examples and watch each
of them change its mind.

Run it with:        python3 solution.py
There are THREE TODOs.  Fill them in, top to bottom.  Everything below each
TODO already works, so the script will tell you exactly what is still missing.
"""
# SOLUTION -- generated from lab.py with the three TODOs filled in.

import math
from collections import Counter

# ---------------------------------------------------------------------------
# The data.  Both of these are straight out of the lecture.
# ---------------------------------------------------------------------------

# Problem Type 1 (slide 28): eight labelled points, query at (1, 1).
POINTS = [("X1", (-1, 1), "Neg"), ("X2", (0, 1), "Pos"),
          ("X3", (0, 2), "Neg"),  ("X4", (1, -1), "Neg"),
          ("X5", (1, 0), "Pos"),  ("X6", (1, 2), "Pos"),
          ("X7", (2, 2), "Neg"),  ("X8", (2, 3), "Pos")]
QUERY = (1.0, 1.0)

# Problem Type 2 (slides 29-32): five customers, mixed attribute types.
#   income, profession, region, locality rank (0=Village .. 3=Metropolitan)
CUSTOMERS = {"C0": (60000, "Doctor",    "Hindi",    0, "L1"),
             "C1": (70000, "Doctor",    "Bengali",  0, "L2"),
             "C2": (60000, "Carpenter", "Hindi",    2, "L2"),
             "C3": (80000, "Doctor",    "Bhojpuri", 3, "L2"),
             "C5": (80000, "DataScientist", "Hindi", 1, "L1")}
QUERY_CUSTOMER = (50000, "DataScientist", "Hindi", 1)


# ---------------------------------------------------------------------------
# TODO 1 -- Euclidean distance
# ---------------------------------------------------------------------------
def euclidean(a, b):
    """Straight-line distance between two points of the same length.

        euclidean((0, 1), (1, 1))  ->  1.0
        euclidean((0, 2), (1, 1))  ->  1.4142135...

    The formula is the one from the lecture:

        d(a, b) = sqrt( sum over each dimension i of (a[i] - b[i])^2 )

    Write it with a loop or a comprehension -- do NOT use math.dist, because
    the point of this line is to see the formula.
    """
    return math.sqrt(sum((p - q) ** 2 for p, q in zip(a, b)))


# ---------------------------------------------------------------------------
# TODO 2 -- find the k nearest neighbours
# ---------------------------------------------------------------------------
def k_nearest(query, labelled, k, distance=euclidean):
    """Return the k closest entries to `query`, nearest first.

    `labelled` is a list of (name, point, label) triples.
    Return a list of (name, label, distance) triples, length k, sorted by
    distance ascending.

    Hint: build the full list of (name, label, distance) first, then sort it
    by the distance, then take the first k.  Sorting the WHOLE list and
    slicing is exactly what a real kNN does -- and it is why kNN is slow at
    query time: every prediction touches every training row.

    Tie-break by name as a second key, so the result is reproducible.  (Real
    implementations usually break ties by file order, which means their answer
    can depend on how the data was sorted -- see the lecture's watchout.)
    """
    scored = [(name, label, distance(query, point))
              for name, point, label in labelled]
    scored.sort(key=lambda row: (row[2], row[0]))
    return scored[:k]


# ---------------------------------------------------------------------------
# TODO 3 -- the two votes
# ---------------------------------------------------------------------------
def vote(neighbours, weighted=False):
    """Decide a class from a list of (name, label, distance) neighbours.

    If weighted is False: one row, one vote.  Return the label with the most
    votes.

    If weighted is True: each neighbour's vote counts 1 / distance^2 instead
    of 1.  Return the label with the largest total weight.

    Return the label only (a string).

    Careful: if some neighbour sits at distance exactly 0, 1/d^2 divides by
    zero.  Guard it -- if any distance is 0, return that neighbour's label
    directly.  This is the d0 problem from the lecture, and it is the kind of
    edge case an exam question likes to plant.
    """
    for name, label, d in neighbours:
        if d == 0:
            return label                      # the d0 problem: no division
    tally = {}
    for name, label, d in neighbours:
        tally[label] = tally.get(label, 0.0) + (1.0 / d ** 2 if weighted else 1.0)
    return max(tally, key=tally.get)


# ===========================================================================
# Everything below here is already written.  Fill the TODOs above and run it.
# ===========================================================================

def rule(ch="-"):
    print(ch * 70)


def step1():
    rule("="); print("STEP 1  --  distances from the query (1, 1)"); rule("=")
    nb = k_nearest(QUERY, POINTS, len(POINTS))
    print("  point   label   distance")
    for name, label, d in nb:
        print(f"   {name}      {label}     {d:.4f}")
    assert abs(nb[0][2] - 1.0) < 1e-9, "the nearest point should be at distance 1"
    assert abs(nb[3][2] - math.sqrt(2)) < 1e-9, "the 4th should be at sqrt(2)"
    print("\n  Three points tie at distance exactly 1.0, and two more tie at")
    print("  1.4142.  Ties are the normal case in small integer-valued data,")
    print("  not the exception.")


def step2():
    rule("="); print("STEP 2  --  the vote at k = 1, 3, 5, 7"); rule("=")
    print("   k    neighbours                          verdict")
    verdicts = {}
    for k in (1, 3, 5, 7):
        nb = k_nearest(QUERY, POINTS, k)
        v = vote(nb)
        verdicts[k] = v
        names = " ".join(n for n, _, _ in nb)
        print(f"   {k}    {names:34s}  {v}")
    assert verdicts[3] == "Pos" and verdicts[5] == "Pos" and verdicts[7] == "Neg"
    print("\n  *** THE VERDICT FLIPS BETWEEN k = 5 AND k = 7 ***")
    print()
    print("  The three nearest points are all Positive and they sit together")
    print("  at distance 1, so small k is unanimous.  Widening the ring to 2")
    print("  admits four Negatives, and 3 < 4.")
    print()
    print("  A query whose answer depends on k is a query sitting near a")
    print("  boundary.  That is not a reason to pick a k that gives the answer")
    print("  you wanted -- it is a reason to report the instability.")


def mixed_distance(name):
    """The deck's own scheme (slide 31): Euclidean over the two numeric
    attributes, averaged mismatches over the two categorical ones, added."""
    income, prof, region, locality, _ = CUSTOMERS[name]
    qi, qp, qr, ql = QUERY_CUSTOMER
    nz = lambda v: (v - 50000) / 30000.0
    numeric = euclidean((nz(income), locality / 3.0), (nz(qi), ql / 3.0))
    categorical = ((prof != qp) + (region != qr)) / 2.0
    return numeric + categorical


def gower_distance(name):
    """Proper Gower (slide 21): sum the per-attribute distances, divide by the
    number of attributes.  This is what 'equal weight to each attribute'
    actually means."""
    income, prof, region, locality, _ = CUSTOMERS[name]
    qi, qp, qr, ql = QUERY_CUSTOMER
    nz = lambda v: (v - 50000) / 30000.0
    return (abs(nz(income) - nz(qi)) + abs(locality / 3.0 - ql / 3.0)
            + (prof != qp) + (region != qr)) / 4.0


def step3():
    rule("="); print("STEP 3  --  mixed attribute types, and the weighted vote"); rule("=")
    rows = [(n, CUSTOMERS[n][4], mixed_distance(n)) for n in CUSTOMERS]
    rows.sort(key=lambda r: r[2])
    print("  customer   class   distance   weight 1/d^2")
    for n, c, d in rows:
        print(f"    {n}        {c}      {d:.4f}     {1/d**2:.4f}")

    plain = vote(rows, weighted=False)
    wtd = vote(rows, weighted=True)
    print(f"\n  unweighted (one row, one vote):  {plain}")
    print(f"  weighted   (1/d^2):              {wtd}")
    assert plain == "L2" and wtd == "L1", "the two votes should disagree"
    print("\n  *** THE TWO VOTES DISAGREE ***")

    tally = {}
    for n, c, d in rows:
        tally[c] = tally.get(c, 0.0) + 1 / d ** 2
    print(f"\n  weighted totals:  L1 = {tally['L1']:.4f}   L2 = {tally['L2']:.4f}")
    counts = Counter(c for _, c, _ in rows)
    print(f"  raw counts:       L1 = {counts['L1']}        L2 = {counts['L2']}")
    print()
    print("  L2 won the headcount with three members.  But only ONE of them")
    print("  (C2, at 0.9714) is genuinely close.  C1 sits at 1.7454 and C3 at")
    print(f"  2.2019 -- more than twice C0's distance -- and together they")
    print(f"  contribute only {1/rows[-1][2]**2 + 1/rows[-2][2]**2:.4f}.")
    print()
    print("  Headcount asks 'how many agree?'.  Weighting asks 'how similar")
    print("  are the ones that agree?'.  They are different questions.")


def step4():
    rule("="); print("STEP 4  --  the distance function is YOUR choice"); rule("=")
    print("  The deck uses two different mixed-type distances in two")
    print("  consecutive worked examples, without saying so.  Score the same")
    print("  five customers both ways:\n")
    print("  customer   deck's scheme   proper Gower   class")
    for n in sorted(CUSTOMERS, key=mixed_distance):
        print(f"    {n}          {mixed_distance(n):.4f}         "
              f"{gower_distance(n):.4f}        {CUSTOMERS[n][4]}")

    near_deck = min(CUSTOMERS, key=mixed_distance)
    near_gower = min(CUSTOMERS, key=gower_distance)
    print(f"\n  nearest neighbour under the deck's scheme:  {near_deck}")
    print(f"  nearest neighbour under proper Gower:       {near_gower}")
    assert near_deck != near_gower, "the two schemes should pick different neighbours"
    print("\n  THEY DISAGREE.  Same data, same query, same algorithm -- and a")
    print("  different nearest neighbour, because the distance changed.")

    g = [(n, CUSTOMERS[n][4], gower_distance(n)) for n in CUSTOMERS]
    print(f"\n  weighted verdict under Gower: {vote(g, weighted=True)}")
    print("  The headline answer survives here, but it survived by luck.")
    print()
    print("  Nothing in kNN chooses the distance for you.  It is the single")
    print("  biggest modelling decision you make, and M13 is about it.")


def step5():
    rule("="); print("STEP 5  --  what k actually controls"); rule("=")
    print("  kNN has no parameters to fit, so people call it 'assumption")
    print("  free'.  Watch k decide the answer anyway.\n")
    print("   k    Pos weight   Neg weight   unweighted   weighted")
    for k in range(1, 9):
        nb = k_nearest(QUERY, POINTS, k)
        wp = sum(1 / d ** 2 for _, c, d in nb if c == "Pos")
        wn = sum(1 / d ** 2 for _, c, d in nb if c == "Neg")
        print(f"   {k}    {wp:9.4f}    {wn:9.4f}      {vote(nb):5s}        "
              f"{vote(nb, weighted=True)}")
    print("\n  Read the last two columns against each other.  The unweighted")
    print("  verdict flips at k = 7.  The weighted one does not flip at all --")
    print("  once three Positives sit at distance 1, no number of distant")
    print("  Negatives can outweigh them.")
    print()
    print("  That is the real argument for distance weighting: it makes the")
    print("  choice of k far less critical.  Set k too large and the extra")
    print("  neighbours are admitted but nearly silent, instead of admitted")
    print("  and shouting.")
    print()
    print("  Which is the idea M14 takes to its conclusion -- let EVERY point")
    print("  in, and let the kernel alone decide how loudly each one speaks.")


if __name__ == "__main__":
    for fn in (step1, step2, step3, step4, step5):
        fn(); print()
    rule("=")
    print("Done.  All five steps ran and every assertion held.")
    rule("=")
