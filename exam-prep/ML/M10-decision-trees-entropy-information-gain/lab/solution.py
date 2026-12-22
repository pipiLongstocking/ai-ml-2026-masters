"""
SOLUTION -- ML M10 -- Decision Trees: Entropy, Information Gain and ID3
===========================================================

Today you build ID3 from nothing. Three small functions, and by the end
you will have grown the PlayTennis tree yourself and caught both of the
lecture deck's arithmetic errors with your own code.

Run it:      python3 lab.py
Stuck?       solution.py sits next to this file.

Three TODOs. Do them in order -- each one is used by the next.
"""

from math import log2

# ---------------------------------------------------------------- the data
# The classic 14-day PlayTennis table. Columns:
#   Outlook, Temperature, Humidity, Wind, PlayTennis
COLS = ["Outlook", "Temperature", "Humidity", "Wind"]
DATA = [
    ("Sunny",    "Hot",  "High",   "Weak",   "No"),
    ("Sunny",    "Hot",  "High",   "Strong", "No"),
    ("Overcast", "Hot",  "High",   "Weak",   "Yes"),
    ("Rain",     "Mild", "High",   "Weak",   "Yes"),
    ("Rain",     "Cool", "Normal", "Weak",   "Yes"),
    ("Rain",     "Cool", "Normal", "Strong", "No"),
    ("Overcast", "Cool", "Normal", "Strong", "Yes"),
    ("Sunny",    "Mild", "High",   "Weak",   "No"),
    ("Sunny",    "Cool", "Normal", "Weak",   "Yes"),
    ("Rain",     "Mild", "Normal", "Weak",   "Yes"),
    ("Sunny",    "Mild", "Normal", "Strong", "Yes"),
    ("Overcast", "Mild", "High",   "Strong", "Yes"),
    ("Overcast", "Hot",  "Normal", "Weak",   "Yes"),
    ("Rain",     "Mild", "High",   "Strong", "No"),
]


def counts(rows):
    """How many Yes and how many No. Given to you."""
    y = sum(1 for r in rows if r[-1] == "Yes")
    return y, len(rows) - y


def split_on(rows, i):
    """Group rows by their value of attribute i. Given to you."""
    out = {}
    for r in rows:
        out.setdefault(r[i], []).append(r)
    return dict(sorted(out.items()))


# =========================================================== TODO 1 of 3
def entropy(rows):
    """
    H(S) = - sum_c p(c) * log2 p(c),  in bits.

    `rows` is a list of data rows; the class label is the LAST element of
    each row (r[-1]), either "Yes" or "No".

    Two things to get right:

      * A class with ZERO members contributes ZERO, not an error.
        log2(0) is undefined, so you must skip those terms. This is the
        "0 * log2(0) = 0" convention from the lecture, and it is the
        single most common place this function blows up.

      * An empty `rows` should return 0.0, not crash.

    Sanity checks you can do in your head once it works:
        entropy of 4 Yes / 0 No  ->  0.0      (pure)

    (If a pure set prints as -0.0000, that is IEEE negative zero, not a
    bug -- you negated an exact 0.0. Adding 0.0 at the end tidies it.)
        entropy of 1 Yes / 1 No  ->  1.0      (a coin flip)
        entropy of 9 Yes / 5 No  ->  0.9403   (the whole table)
    """
    total = len(rows)
    if total == 0:
        return 0.0
    y, n = counts(rows)
    # the c > 0 guard IS the "0 * log2(0) = 0" convention
    # the "+ 0.0" turns IEEE -0.0 back into a plain 0.0 for a pure set
    return -sum((c / total) * log2(c / total) for c in (y, n) if c > 0) + 0.0


# =========================================================== TODO 2 of 3
def info_gain(rows, i):
    """
    Gain(S, A) = H(S) - sum_v (|S_v| / |S|) * H(S_v)

    Split `rows` on attribute `i` (use split_on), then subtract the
    WEIGHTED average of the children's entropies from the parent's.

    The weight for each branch is that branch's SHARE of the rows:
    len(branch) / len(rows). Forgetting this weight -- taking a plain
    average of the child entropies instead -- is the classic error on
    this material, and it will give you answers that look plausible and
    are wrong.

    Sanity check: info_gain(DATA, 0) should be about 0.2467 (Outlook).
    """
    total = len(rows)
    after = 0.0
    for branch in split_on(rows, i).values():
        after += (len(branch) / total) * entropy(branch)   # <- the weight
    return entropy(rows) - after


# =========================================================== TODO 3 of 3
def id3(rows, available, depth=0):
    """
    Grow the tree, printing it as you go. Hunt's algorithm, exactly as
    the lecture states it:

      1. If every row has the same class, print a leaf with that class
         and RETURN.
      2. If `available` is empty, print a leaf with the MAJORITY class
         and RETURN.
      3. Otherwise pick the attribute in `available` with the highest
         info_gain, print it as the test, then for each branch recurse
         with that attribute REMOVED from `available`.

    `available` is a list of column indices still in play, e.g. [0,1,2,3].

    For the printing, use this shape so the output is readable -- the
    indent is what makes a tree look like a tree:

        pad = "    " * depth
        print(f"{pad}[{COLS[best]}?]")              # an internal node
        print(f"{pad}    {value} -> ...")           # before recursing
        print(f"{pad}LEAF: {label}")                # a leaf

    Do not worry about matching the solution's output character for
    character. What matters is that the STRUCTURE is right: Outlook at
    the root, Overcast a pure leaf, Humidity under Sunny, Wind under
    Rain, and Temperature nowhere at all.
    """
    pad = "    " * depth
    y, n = counts(rows)

    # 1. pure?
    if n == 0:
        print(f"{pad}LEAF: Yes   ({y} rows, pure)")
        return
    if y == 0:
        print(f"{pad}LEAF: No    ({n} rows, pure)")
        return

    # 2. out of attributes?
    if not available:
        label = "Yes" if y >= n else "No"
        print(f"{pad}LEAF: {label}   (majority of {y}Y/{n}N -- no attributes left)")
        return

    # 3. split on the best remaining attribute
    best = max(available, key=lambda i: info_gain(rows, i))
    g = info_gain(rows, best)
    print(f"{pad}[{COLS[best]}?]   {y}Y/{n}N  H={entropy(rows):.4f}  gain={g:.4f}")
    rest = [i for i in available if i != best]
    for value, branch in split_on(rows, best).items():
        print(f"{pad}    {value}:")
        id3(branch, rest, depth + 2)


# ============================================================ the walkthrough
def main():
    print("=" * 68)
    print("STEP 1  --  entropy, and a number the lecture slides get wrong")
    print("=" * 68)
    for y, n in [(4, 0), (1, 1), (9, 5), (3, 1)]:
        fake = [("x",) * 4 + ("Yes",)] * y + [("x",) * 4 + ("No",)] * n
        print(f"    E({y},{n}) = {entropy(fake):.4f}")
    print()
    print("    The deck prints E(3,1) = 0.94. You just computed 0.8113.")
    print("    0.94 is E(9,5) -- the entropy of the whole 14-row table,")
    print("    pasted in from a different example. Your code is right.")

    print()
    print("=" * 68)
    print("STEP 2  --  which attribute goes at the root?")
    print("=" * 68)
    print(f"    Entropy of the whole set: {entropy(DATA):.4f}")
    print()
    gains = sorted(((info_gain(DATA, i), i) for i in range(4)), reverse=True)
    for g, i in gains:
        print(f"    Gain(S, {COLS[i]:12s}) = {g:.4f}")
    print()
    print(f"    Winner: {COLS[gains[0][1]]}")
    print()
    print("    The deck lists Gain(S, Wind) as 0.084. You got 0.0481.")
    print("    The digits are transposed. Notice it does not change the")
    print("    answer -- Wind is third either way -- which is exactly why")
    print("    nobody caught it.")

    print()
    print("=" * 68)
    print("STEP 3  --  why does Outlook win? Look at the branches")
    print("=" * 68)
    for i in range(4):
        print(f"    {COLS[i]}:")
        for v, sub in split_on(DATA, i).items():
            y, n = counts(sub)
            e = entropy(sub)
            tag = "   <-- PURE" if e < 1e-9 else ""
            print(f"        {v:9s} {len(sub):2d} rows  {y}Y/{n}N  H={e:.4f}{tag}")
    print()
    print("    Outlook's branches are not individually tidier than")
    print("    Humidity's. It wins on Overcast alone: 4 days, all Yes,")
    print("    entropy 0. Those 4 days are settled forever in one move.")

    print()
    print("=" * 68)
    print("STEP 4  --  grow the whole tree")
    print("=" * 68)
    id3(DATA, [0, 1, 2, 3])
    print()
    print("    Temperature never appears. It did not lose because it is")
    print("    useless -- it lost a race. By the time ID3 had split on")
    print("    Outlook, then Humidity and Wind, every node was pure.")

    print()
    print("=" * 68)
    print("STEP 5  --  the row-ID trap")
    print("=" * 68)
    print("    Add a column that is just the row number, and score it.")
    tagged = [r[:4] + (f"day{k}",) + (r[4],) for k, r in enumerate(DATA)]
    # the ID column is index 4; the label is now index 5
    def ent5(rows):
        y = sum(1 for r in rows if r[-1] == "Yes")
        n = len(rows) - y
        tot = y + n
        if tot == 0:
            return 0.0
        return -sum((c / tot) * log2(c / tot) for c in (y, n) if c > 0)
    base = ent5(tagged)
    parts = {}
    for r in tagged:
        parts.setdefault(r[4], []).append(r)
    g = base - sum(len(s) / len(tagged) * ent5(s) for s in parts.values())
    print(f"        Gain(S, RowID) = {g:.4f}")
    print(f"        Gain(S, Outlook) = {info_gain(DATA, 0):.4f}")
    print()
    print("    The row ID has the HIGHEST gain of any attribute -- it")
    print("    equals the entire entropy of the set, because every one of")
    print("    its 14 branches holds exactly one row and is therefore")
    print("    perfectly pure.")
    print()
    print("    It is also completely worthless. It cannot classify a day")
    print("    it has never seen, because every new day gets a new ID.")
    print()
    print("    This is why information gain alone is not enough, and why")
    print("    the next unit introduces GAIN RATIO to correct for it.")
    print()
    print("=" * 68)
    print("Done. You built ID3, and you found two errors in the slides.")
    print("=" * 68)


if __name__ == "__main__":
    main()
