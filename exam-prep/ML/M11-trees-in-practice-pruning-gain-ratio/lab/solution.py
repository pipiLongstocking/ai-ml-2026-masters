"""
SOLUTION -- ML M11 -- Trees in Practice: Continuous Splits, Pruning, Gini, Gain Ratio
=========================================================================

M10's ID3 cannot be used on real data. Today you fix all three reasons,
and then watch pruning cut a tree in half for free.

Run it:      python3 lab.py
Stuck?       solution.py sits next to this file.

Three TODOs. Do them in order.
"""

from math import log2

# ------------------------------------------------------------- the datasets

# The deck's Temperature column (slide 7), already sorted.
TEMP = [(40, "No"), (48, "No"), (60, "Yes"), (72, "Yes"), (80, "Yes"), (90, "No")]

# The deck's overfitting example (slide 12).
# Columns: Shape, Colour, Size, Action
COLS = ["Shape", "Colour", "Size"]
TRAIN = [
    ("Round",  "Green", "Small", "Reject"),
    ("Square", "Black", "Big",   "Allow"),
    ("Square", "Brown", "Big",   "Allow"),
    ("Round",  "Brown", "Small", "Reject"),
    ("Square", "Green", "Big",   "Allow"),
    ("Square", "Brown", "Small", "Reject"),
    ("Oval",   "Green", "Big",   "Reject"),
    ("Oval",   "Brown", "Small", "Allow"),
    ("Oval",   "Green", "Small", "Reject"),
]
VALID = [
    ("Oval",   "Black", "Small", "Reject"),
    ("Round",  "Brown", "Big",   "Allow"),
    ("Square", "Brown", "Big",   "Allow"),
    ("Oval",   "Green", "Small", "Allow"),
]

# The deck's 20-customer table (slide 30), as (class0, class1) per branch.
CUSTOMERS = {
    "Gender":      [(6, 4), (4, 6)],
    "Car Type":    [(1, 3), (8, 0), (1, 7)],
    "Customer ID": [(1, 0)] * 10 + [(0, 1)] * 10,
}


def H(*counts):
    """Entropy of a list of class counts, in bits. Given to you."""
    n = sum(counts)
    if n == 0:
        return 0.0
    return -sum((c / n) * log2(c / n) for c in counts if c > 0) + 0.0


def counts(rows):
    a = sum(1 for r in rows if r[-1] == "Allow")
    return a, len(rows) - a


def entropy(rows):
    return H(*counts(rows)) if rows else 0.0


def split_on(rows, i):
    out = {}
    for r in rows:
        out.setdefault(r[i], []).append(r)
    return dict(sorted(out.items()))


def info_gain(rows, i):
    return entropy(rows) - sum(
        len(s) / len(rows) * entropy(s) for s in split_on(rows, i).values())


# =========================================================== TODO 1 of 3
def candidate_thresholds(pairs):
    """
    `pairs` is a list of (value, label), ALREADY SORTED by value.

    Return the list of candidate thresholds: the MIDPOINT between two
    neighbouring values whose LABELS DIFFER.

    For the deck's Temperature column the answer is [54.0, 85.0]:
        40/No  48/No  |  60/Yes  72/Yes  80/Yes  |  90/No
                   (48+60)/2 = 54        (80+90)/2 = 85

    Only where the label CHANGES. Two neighbours that agree are not a
    candidate -- putting a fence between two rows of the same class is
    work for no reward, and Fayyad & Irani proved in 1992 that the
    optimal threshold is always at such a change, so you lose nothing
    by skipping the rest.
    """
    out = []
    for i in range(len(pairs) - 1):
        if pairs[i][1] != pairs[i + 1][1]:          # the label CHANGES
            out.append((pairs[i][0] + pairs[i + 1][0]) / 2)
    return out


# =========================================================== TODO 2 of 3
def gini(*counts_):
    """
    Gini(S) = 1 - sum_c p(c)^2

    The probability that two items drawn at random have DIFFERENT
    classes -- another perfectly reasonable reading of "how mixed".

    Note the range differs from entropy: Gini tops out at 0.5 for two
    classes, where entropy tops out at 1.0. Never compare the two.

    Sanity: gini(4, 0) -> 0.0   gini(1, 1) -> 0.5   gini(3, 7) -> 0.42
    """
    n = sum(counts_)
    if n == 0:
        return 0.0
    return 1 - sum((c / n) ** 2 for c in counts_)


# =========================================================== TODO 3 of 3
def split_info(branch_sizes):
    """
    SplitInformation(S, A) = - sum_i (|S_i|/|S|) log2 (|S_i|/|S|)

    `branch_sizes` is a list of how many rows landed in each branch,
    e.g. [4, 8, 8] for the deck's Car Type.

    LOOK AT THAT FORMULA. It is the entropy formula -- applied to the
    SIZES OF THE BRANCHES instead of to the class labels. It never
    looks at the classes at all. It asks only: how evenly does this
    split scatter the rows?

    You can write this in one line using the H() helper above.

    Sanity: split_info([10, 10])  -> 1.0000   (an even two-way split)
            split_info([1] * 20)  -> 4.3219   (= log2(20))
    """
    # entropy, applied to the branch SIZES instead of the class labels
    return H(*branch_sizes)


# ---------------------------------------------- a tree, given to you
def majority(rows):
    a, r = counts(rows)
    return "Allow" if a > r else "Reject"


def build(rows, avail, parent_major):
    if not rows:
        return {"leaf": parent_major, "n": 0}
    a, r = counts(rows)
    if r == 0:
        return {"leaf": "Allow", "n": len(rows), "pure": True}
    if a == 0:
        return {"leaf": "Reject", "n": len(rows), "pure": True}
    if not avail:
        return {"leaf": majority(rows), "n": len(rows)}
    best = max(avail, key=lambda i: info_gain(rows, i))
    node = {"attr": best, "n": len(rows), "maj": majority(rows), "kids": {}}
    for v, s in split_on(rows, best).items():
        node["kids"][v] = build(s, [i for i in avail if i != best],
                                majority(rows))
    return node


def predict(node, row):
    while "attr" in node:
        v = row[node["attr"]]
        if v not in node["kids"]:
            return node["maj"]
        node = node["kids"][v]
    return node["leaf"]


def accuracy(node, data):
    return sum(predict(node, r) == r[-1] for r in data) / len(data)


def size(node):
    return 1 if "leaf" in node else 1 + sum(size(k) for k in node["kids"].values())


def show(node, depth=0, label=""):
    pad = "        " + "    " * depth
    if "leaf" in node:
        print(f"{pad}{label}-> {node['leaf']}  ({node['n']} rows"
              f"{', pure' if node.get('pure') else ''})")
    else:
        print(f"{pad}{label}[{COLS[node['attr']]}?]")
        for v, k in node["kids"].items():
            show(k, depth + 1, f"{v}: ")


def collapse(node, path):
    """Return a copy of `node` with the subtree at `path` turned into a leaf."""
    import copy
    out = copy.deepcopy(node)
    tgt = out
    for v in path:
        tgt = tgt["kids"][v]
    if "attr" in tgt:
        lab, n = tgt["maj"], tgt["n"]
        tgt.clear()
        tgt.update({"leaf": lab, "n": n, "pruned": True})
    return out


# ============================================================ the walkthrough
def main():
    print("=" * 70)
    print("STEP 1  --  splitting a CONTINUOUS attribute")
    print("=" * 70)
    print("    the deck's six days, sorted by temperature:")
    print("        " + "  ".join(f"{v}/{l[0]}" for v, l in TEMP))
    cands = candidate_thresholds(TEMP)
    print(f"\n    class changes give candidates: {cands}")
    print("    the deck says 54 and 85.\n")

    base = H(3, 3)
    print(f"    entropy of all six days = {base:.4f}  (3 Yes, 3 No)")
    print("\n    score EVERY midpoint, not just the candidates:\n")
    all_mid = [(TEMP[i][0] + TEMP[i + 1][0]) / 2 for i in range(len(TEMP) - 1)]
    scored = []
    for c in all_mid:
        lo = [p for p in TEMP if p[0] < c]
        hi = [p for p in TEMP if p[0] >= c]
        def h(g):
            return H(*[sum(1 for p in g if p[1] == k) for k in ("Yes", "No")])
        g = base - len(lo) / 6 * h(lo) - len(hi) / 6 * h(hi)
        scored.append((c, g))
        mark = "   <- a class change" if c in cands else ""
        print(f"        c = {c:5.1f}   gain {g:.4f}{mark}")
    best = max(scored, key=lambda t: t[1])
    print(f"\n    best: c = {best[0]:.0f} with gain {best[1]:.4f}")
    assert best[0] in cands, "the best threshold should be at a class change"
    print("\n    The best threshold IS at a class change -- that is Fayyad &")
    print("    Irani's 1992 result, not luck. So you can skip the rest and")
    print("    still be certain you found the optimum.")
    print("\n    But note c = 44.0 scores 0.1909, the SAME as c = 85. The")
    print("    rule is not 'boundaries good, others bad' -- it is 'the")
    print("    MAXIMUM is always at a boundary'. A guarantee, not a hunch.")

    print()
    print("=" * 70)
    print("STEP 2  --  GINI, and whether it would change your mind")
    print("=" * 70)
    print(f"    gini(4, 0) = {gini(4, 0):.4f}   (pure)")
    print(f"    gini(1, 1) = {gini(1, 1):.4f}   (max for two classes)")
    print(f"    H   (1, 1) = {H(1, 1):.4f}   (entropy's max is twice as big)")
    print()
    print("    the deck's HomeOwner split (slide 27): 10 rows, 3 Allow / 7 Reject")
    P, N1, N2 = gini(3, 7), gini(0, 3), gini(3, 4)
    W = 0.3 * N1 + 0.7 * N2
    print(f"        parent              {P:.4f}")
    print(f"        HomeOwner=Yes  0/3  {N1:.4f}")
    print(f"        HomeOwner=No   3/4  {N2:.4f}")
    print(f"        weighted children   {W:.4f}")
    print(f"        GAIN                {P - W:.4f}      deck says 0.077")
    print()
    print("    now the real question: does Gini ever disagree with entropy?")
    print("    score the Shape/Colour/Size attributes both ways:\n")
    for i in range(3):
        parts = split_on(TRAIN, i)
        gw = sum(len(s) / 9 * gini(*counts(s)) for s in parts.values())
        gg = gini(*counts(TRAIN)) - gw
        print(f"        {COLS[i]:7s}  entropy gain {info_gain(TRAIN, i):.4f}"
              f"    Gini gain {gg:.4f}")
    eb = max(range(3), key=lambda i: info_gain(TRAIN, i))
    gb = max(range(3), key=lambda i: gini(*counts(TRAIN))
             - sum(len(s) / 9 * gini(*counts(s))
                   for s in split_on(TRAIN, i).values()))
    print(f"\n    entropy picks {COLS[eb]}.  Gini picks {COLS[gb]}.")
    print("    " + ("Same answer -- which is the usual outcome."
                    if eb == gb else "They disagree here!"))

    print()
    print("=" * 70)
    print("STEP 3  --  GAIN RATIO, and the Customer ID problem")
    print("=" * 70)
    print(f"    split_info([10, 10]) = {split_info([10, 10]):.4f}   (even split: no penalty)")
    print(f"    split_info([1]*20)   = {split_info([1] * 20):.4f}   (= log2(20) = {log2(20):.4f})")
    print()
    print(f"    {'attribute':14s}{'branches':>9s}{'gain':>9s}{'splitinfo':>11s}{'RATIO':>9s}")
    rows = []
    for name, branches in CUSTOMERS.items():
        g = H(10, 10) - sum((a + b) / 20 * H(a, b) for a, b in branches)
        si = split_info([a + b for a, b in branches])
        rows.append((name, len(branches), g, si, g / si))
        print(f"    {name:14s}{len(branches):9d}{g:9.4f}{si:11.4f}{g / si:9.4f}")
    print()
    by_gain = max(rows, key=lambda r: r[2])[0]
    by_ratio = max(rows, key=lambda r: r[4])[0]
    print(f"    information gain picks:  {by_gain}")
    print(f"    gain ratio picks:        {by_ratio}")
    assert by_gain == "Customer ID" and by_ratio == "Car Type"
    print()
    print("    Customer ID gets the MAXIMUM possible gain (1.0000) because")
    print("    all 20 of its branches hold one row and are trivially pure.")
    print("    It is also worthless: a new customer has a new ID and falls")
    print("    down no branch at all.")
    print()
    print(f"    Dividing by its split information ({log2(20):.4f}) drops it to")
    print(f"    {1.0 / log2(20):.4f}, behind Car Type's {rows[1][4]:.4f}. That is the fix,")
    print("    and that is the deck's stated inference.")

    print()
    print("=" * 70)
    print("STEP 4  --  grow a tree, then watch pruning cut it in half")
    print("=" * 70)
    T = build(TRAIN, [0, 1, 2], majority(TRAIN))
    print("    the full tree ID3 grows:\n")
    show(T)
    print(f"\n    {size(T)} nodes   training {accuracy(T, TRAIN):.4f}"
          f"   validation {accuracy(T, VALID):.4f}")
    print()
    print("    PERFECT on training. Half right on validation. That gap is")
    print("    the whole problem -- and training accuracy is the number")
    print("    the algorithm was optimising, so it tells you nothing.")
    print()
    print("    now every pruning of this tree:\n")
    print(f"        {'tree':28s}{'nodes':>7s}{'train':>9s}{'valid':>9s}")
    variants = [([], "collapse the root"),
                (["Square"], "drop the Size test"),
                (["Oval"], "drop the Colour test")]
    print(f"        {'full tree':28s}{size(T):7d}"
          f"{accuracy(T, TRAIN):9.4f}{accuracy(T, VALID):9.4f}")
    both = collapse(collapse(T, ["Square"]), ["Oval"])
    for path, name in variants[1:]:
        c = collapse(T, path)
        print(f"        {name:28s}{size(c):7d}"
              f"{accuracy(c, TRAIN):9.4f}{accuracy(c, VALID):9.4f}")
    print(f"        {'drop both':28s}{size(both):7d}"
          f"{accuracy(both, TRAIN):9.4f}{accuracy(both, VALID):9.4f}")
    root = collapse(T, [])
    print(f"        {'collapse the root too':28s}{size(root):7d}"
          f"{accuracy(root, TRAIN):9.4f}{accuracy(root, VALID):9.4f}")
    assert accuracy(both, VALID) == accuracy(T, VALID), \
        "pruning should not change validation accuracy here"
    print()
    print("    Read the validation column: FLAT from 8 nodes down to 4.")
    print("    Halving the tree costs nothing on held-out data.")
    print()
    print("    Read the training column over the same range: 1.0000 ->")
    print("    0.7778. Those four nodes bought 22 points of training")
    print("    accuracy and ZERO points of the accuracy that matters.")
    print()
    print("    the pruned tree:\n")
    show(both)

    print()
    print("=" * 70)
    print("STEP 5  --  why validation stops at 0.5000")
    print("=" * 70)
    print("    It would be easy to read step 4 as 'pruning did not help'.")
    print("    Look at the validation rows against the training set:\n")
    for v in VALID:
        same = [t for t in TRAIN if t[:3] == v[:3]]
        if same and same[0][-1] != v[-1]:
            tag = f"*** CONTRADICTS training ({same[0][-1]}) -- unlearnable"
        elif same:
            tag = "agrees with training"
        else:
            tag = "unseen combination"
        print(f"        {str(v[:3]):36s} {v[-1]:7s} {tag}")
    rounds = {t[-1] for t in TRAIN if t[0] == "Round"}
    print()
    print(f"    Every training row with Shape=Round is {rounds.pop()}, so no")
    print("    tree splitting on Shape can ever predict Allow for a Round")
    print("    object. That is validation row 2 lost as well.")
    print()
    print("    Two of four rows are unreachable. 0.5000 is the CEILING.")
    print("    Pruning did not fail -- it hit the ceiling with half the tree.")
    print()
    print("    And that is the argument for pruning. Two models, identical")
    print("    performance on held-out data, one of them half the size:")
    print("    take the smaller. Fewer places to be wrong on data neither")
    print("    of you has seen.")
    print()
    print("    (Four validation rows is far too few to conclude much. The")
    print("    accuracies come in steps of 0.25. M13 shows you what to do")
    print("    when data is this scarce: cross-validation.)")
    print()
    print("=" * 70)
    print("Done. ID3 is now usable: thresholds, pruning, gain ratio.")
    print("=" * 70)


if __name__ == "__main__":
    main()
