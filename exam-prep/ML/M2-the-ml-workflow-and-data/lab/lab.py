"""
ML M2 --- lab: read a table before you model it.

The bank table from Case Study 1. Before any model exists, you have to know
what each column IS --- because the scale of a column decides which arithmetic
on it is honest. This lab makes you decide, then shows you what it costs when
nobody does.

Fill in each TODO, then run:    python3 lab.py
"""

# ------------------------------------------------------------------ the data
COLUMNS = ["name", "gender", "service_rating", "is_priority", "card_type",
           "credit_score", "is_multi_account", "income_level", "region"]

ROWS = [
    ["Jack", "Male",   5, "Yes", "Platinum", 7.5, "Yes", "Upper",  "BGLR"],
    ["Jill", "Female", 2, "Yes", "Gold",     8.2, "No",  "Middle", "DELHI"],
    ["John", "Male",   9, "No",  "Gold",     7.0, "Yes", "Lower",  "BGLR"],
    ["Mary", "Male",   6, "No",  "Gold",     6.0, "No",  "Lower",  "BGLR"],
]

# What the bank MEANS by each column. You are told the business reading --
# the scale is a statement about meaning, not about the characters stored.
HINTS = {
    "name":             "a label, unique per customer",
    "gender":           "a label, two values",
    "service_rating":   "1 to 10; higher is better; the gaps are not defined",
    "is_priority":      "a label, yes or no",
    "card_type":        "Gold < Platinum < Titanium in the bank's own hierarchy",
    "credit_score":     "0 means no creditworthiness at all; 8.2 is twice 4.1",
    "is_multi_account": "a label, yes or no",
    "income_level":     "Lower < Middle < Upper; the gaps are not defined",
    "region":           "a branch city; no order",
}


# ------------------------------------------------------------------ step 1
def classify_column(name):
    """Return one of: 'nominal', 'ordinal', 'interval', 'ratio'.

    The ladder, from M2:
      nominal   names only                     = and != only
      ordinal   names WITH AN ORDER            + < and >
      interval  meaningful GAPS, no true zero  + - (but not /)
      ratio     a TRUE ZERO                    + * and /
    """
    # TODO 1: return the right scale for each column name.
    #   Three of these nine are ordinal. One is ratio. The rest are nominal.
    #   None of them is interval -- read HINTS and convince yourself why.
    return None


# ------------------------------------------------------------------ step 2
def summarise():
    """Print a mean for every column where a mean is MEANINGFUL, and refuse
    otherwise with the reason."""
    out = []
    for j, col in enumerate(COLUMNS):
        scale = classify_column(col)
        vals = [r[j] for r in ROWS]
        # TODO 2: a mean needs addition and division, so it is honest only on
        #   a 'ratio' column (and on 'interval' if you only ever subtract).
        #   Append (col, scale, mean-or-None).
        mean = None
        out.append((col, scale, mean))
    return out


# --------------------------------------------------------------- the checks
def main():
    if classify_column("region") is None:
        print("TODO 1 not done yet --- classify_column still returns None.")
        return

    print("step 1  every column, classified\n")
    EXPECT = {"name": "nominal", "gender": "nominal", "service_rating": "ordinal",
              "is_priority": "nominal", "card_type": "ordinal",
              "credit_score": "ratio", "is_multi_account": "nominal",
              "income_level": "ordinal", "region": "nominal"}
    wrong = []
    for col in COLUMNS:
        got = classify_column(col)
        ok = "ok " if got == EXPECT[col] else "NO "
        if got != EXPECT[col]:
            wrong.append((col, got, EXPECT[col]))
        print(f"   {ok} {col:<18} {str(got):<9} {HINTS[col]}")
    if wrong:
        print("\n   not right yet:")
        for col, got, want in wrong:
            print(f"     {col}: you said {got}, expected {want}")
        return

    rows = summarise()
    if all(m is None for _, _, m in rows):
        print("\nTODO 2 not done yet --- summarise() computed nothing.")
        return

    print("\nstep 2  means, where a mean means anything\n")
    for col, scale, mean in rows:
        if mean is None:
            print(f"   {col:<18} ({scale}) --- refused, no meaningful mean")
        else:
            print(f"   {col:<18} ({scale}) --- mean {mean:.3f}")

    # ------------------------------------------------------------- step 3
    print("\nstep 3  what a careless script does instead\n")
    ratings = [r[2] for r in ROWS]
    print(f"   'average service rating' = {sum(ratings)/len(ratings):.2f}")
    print("   The arithmetic ran. Nothing objected. But ask what it means:")
    print("   halfway between a 5 and a 2 is not a defined service experience,")
    print("   because the scale never promised equal gaps.\n")

    print("   Worse: the SAME ordinal column, encoded two defensible ways.\n")
    income_a = {"Lower": 1, "Middle": 2, "Upper": 3}          # equal steps
    income_b = {"Lower": 1, "Middle": 2, "Upper": 5}          # upper is far above
    for label, enc in (("equal steps   1,2,3", income_a),
                       ("upper is far  1,2,5", income_b)):
        vals = [enc[r[7]] for r in ROWS]
        print(f"   {label}  ->  mean income level {sum(vals)/len(vals):.2f}")
    print("\n   Two different answers from the same data, and no way to call")
    print("   either encoding wrong. THAT is what 'the gaps are not defined'")
    print("   actually costs you. If a later model divides by this column, or")
    print("   measures distance with it, the choice you made here silently")
    print("   becomes part of the result.\n")

    # ------------------------------------------------------------- step 4
    print("step 4  one duplicated row\n")
    scores = [r[5] for r in ROWS]
    dup = scores + [scores[1]]            # Jill recorded twice
    print(f"   credit score, 4 customers  mean {sum(scores)/len(scores):.3f}")
    print(f"   with Jill counted twice    mean {sum(dup)/len(dup):.3f}")
    shift = abs(sum(dup)/len(dup) - sum(scores)/len(scores))
    spread = max(scores) - min(scores)
    print(f"   the duplicate moved the mean by {shift:.3f}, which is "
          f"{100*shift/spread:.0f}% of the")
    print(f"   whole spread of the column ({spread:.1f}) --- from ONE repeated row")
    print("   in four. Duplicate data does not announce itself; it just gives")
    print("   one object two votes.\n")

    print("   The bank wants to SEGMENT customers -- no labels, so this is")
    print("   unsupervised clustering (M22). Clustering needs distances. Look")
    print("   back at step 1: exactly ONE column of nine can be subtracted as")
    print("   it stands. Every other column has to be encoded before any")
    print("   distance exists at all -- and step 3 just showed you that the")
    print("   encoding changes the answer. That is why M3 exists.")


if __name__ == "__main__":
    main()
