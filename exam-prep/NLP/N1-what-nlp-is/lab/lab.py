"""
NLP Unit N1 - Lab: a tiny NLP pipeline, scored.
================================================
Time: 30-45 minutes.  Pure Python standard library - nothing to install.

WHAT YOU ARE BUILDING
  The four-step pre-processing pipeline from Section 9 of the companion,
  a deliberately stupid spam classifier to have something to score, and
  the contingency-table metrics from Section 8.

HOW TO WORK
  Fill in each function marked TODO, in order.  Run this file at any time:

      python3 lab.py

  It self-checks and tells you which step is still failing.  Only look at
  solution.py once you have genuinely tried.
"""

# --------------------------------------------------------------------------
# NOTE: "not" is deliberately NOT a stop word here.  Lab step 2 asks you to
# add it and watch what happens.  That one-line experiment is the whole
# lesson of the "watch out" box in Section 9.
# --------------------------------------------------------------------------
STOPS = {
    "the", "a", "an", "is", "are", "was", "were", "be", "been", "being",
    "to", "of", "in", "on", "at", "for", "with", "and", "or", "but",
    "this", "that", "these", "those", "it", "its", "i", "you", "he", "she",
    "we", "they", "as", "by", "from", "has", "have", "had", "do", "does",
}

SPAM_WORDS = {
    "free", "win", "winner", "prize", "click", "urgent", "offer", "cash",
    "credit", "loan", "viagra", "casino", "congratulation", "claim", "cheap",
}


# ==========================================================================
# LAB STEP 1 - tokenize
# ==========================================================================
def tokenize(text):
    """Lowercase, strip non-letters/digits/apostrophes, split on whitespace.

    The apostrophe survives on purpose so that "don't" stays ONE token
    instead of becoming "don" and "t".

    >>> tokenize("Don't PANIC, Arthur!")
    ["don't", 'panic', 'arthur']
    """
    # TODO: lowercase the text.
    # TODO: build a new string, replacing every character that is not a
    #       letter, a digit or an apostrophe with a space.
    # TODO: split on whitespace and return the list (empty strings dropped
    #       automatically by str.split() with no argument).
    raise NotImplementedError("lab step 1: tokenize")


# ==========================================================================
# LAB STEP 2 - remove stop words
# ==========================================================================
def remove_stops(tokens, stops=STOPS):
    """Return only the tokens that are NOT in the stop set.

    >>> remove_stops(['the', 'cat', 'is', 'free'])
    ['cat', 'free']
    """
    # TODO: one list comprehension.
    raise NotImplementedError("lab step 2: remove_stops")


# ==========================================================================
# LAB STEP 3 - stem
# ==========================================================================
def stem(token):
    """Crude suffix stripper.

    Remove a trailing "ing", "ed", "ly" or "s" - but ONLY if what remains
    is at least 3 characters long.

    Why the length guard?  Without it "is" stems to "i" and "was" to "wa",
    merging unrelated words.  Real stemmers (Porter, Snowball) are mostly
    a long list of guards exactly like this one.

    Check the suffixes longest-first, or "running" loses only the "g".

    >>> stem('running'), stem('claimed'), stem('quickly'), stem('cats')
    ('runn', 'claim', 'quick', 'cat')
    >>> stem('is'), stem('was')
    ('is', 'was')
    """
    # TODO: for each suffix in ("ing", "ed", "ly", "s"), longest first:
    #       if token ends with it AND len(token) - len(suffix) >= 3,
    #       return the token without that suffix.
    # TODO: otherwise return the token unchanged.
    raise NotImplementedError("lab step 3: stem")


def preprocess(text):
    """The full pipeline.  Already written for you - uses your three functions."""
    return [stem(t) for t in remove_stops(tokenize(text))]


# ==========================================================================
# LAB STEP 4 - classify
# ==========================================================================
def classify(tokens, spam_words=SPAM_WORDS, threshold=2):
    """Return True when at least `threshold` tokens appear in spam_words.

    This classifier is deliberately stupid.  It exists so there is
    something to score, and so you can see what moving the threshold
    from 2 to 1 does to precision and recall.

    >>> classify(['free', 'prize', 'today'])
    True
    >>> classify(['free', 'lunch'])
    False
    """
    # TODO: count how many tokens are in spam_words; return count >= threshold.
    raise NotImplementedError("lab step 4: classify")


# ==========================================================================
# LAB STEP 5 - score
# ==========================================================================
def score(predictions, truths):
    """Build the contingency table and compute the four metrics.

    predictions, truths: equal-length lists of bool.

    Returns a dict with keys:
        tp, fp, fn, tn, precision, recall, f1, accuracy

    GUARD EVERY DIVISION.  A classifier that flags nothing has
    tp = fp = 0, so precision is 0/0.  That is not a bug in your code -
    it is a real and common situation, and your harness must survive it.
    Return 0.0 for any metric whose denominator is zero.

    Reminders from Section 8:
        precision = tp / (tp + fp)
        recall    = tp / (tp + fn)
        f1        = 2 * precision * recall / (precision + recall)
        accuracy  = (tp + tn) / total
    """
    # TODO: count tp, fp, fn, tn by zipping predictions and truths.
    # TODO: compute the four metrics, guarding each denominator.
    # TODO: return the dict.
    raise NotImplementedError("lab step 5: score")


# ==========================================================================
# The data.  13 messages, 5 of them really spam.
# ==========================================================================
MESSAGES = [
    # --- really spam (5) -------------------------------------------------
    ("WINNER! Claim your FREE prize now - click here!",        True),   # 5 hits
    ("Urgent: your loan offer expires today.",                 True),   # 3 hits
    ("Cheap credit available, apply today.",                   True),   # 2 hits
    ("You win a bonus - click the link.",                      True),   # 2 hits
    ("Claim your reward now.",                                 True),   # 1 hit
    # --- not spam (8) ----------------------------------------------------
    ("Hi Ravi, are we still on for lunch tomorrow?",           False),  # 0 hits
    ("The assignment deadline has moved to Friday.",           False),  # 0 hits
    ("Please review the attached draft and send comments.",    False),  # 0 hits
    ("Your package was delivered this morning.",               False),  # 0 hits
    ("Reminder: team standup at 9am.",                         False),  # 0 hits
    ("I am not free on Thursday, can we move the call?",       False),  # 1 hit
    ("The free trial of the library database ends Monday.",    False),  # 1 hit
    ("Mum called - she says click the free photo link.",       False),  # 2 hits
]


# ==========================================================================
# Self-check.  Do not edit below this line.
# ==========================================================================
def _check():
    steps = []

    def t(name, fn):
        try:
            fn()
            steps.append((name, True, ""))
        except NotImplementedError as e:
            steps.append((name, False, "not written yet"))
        except AssertionError as e:
            steps.append((name, False, str(e) or "wrong answer"))
        except Exception as e:
            steps.append((name, False, f"{type(e).__name__}: {e}"))

    def s1():
        assert tokenize("Don't PANIC, Arthur!") == ["don't", "panic", "arthur"], \
            f"got {tokenize(chr(34)+chr(34))!r} for the doctest input"
        assert tokenize("  A,B  C ") == ["a", "b", "c"]
        assert tokenize("") == []
    t("step 1  tokenize", s1)

    def s2():
        assert remove_stops(["the", "cat", "is", "free"]) == ["cat", "free"]
        assert remove_stops(["not", "free"]) == ["not", "free"], \
            "'not' must survive - it is not in STOPS"
    t("step 2  remove_stops", s2)

    def s3():
        assert stem("running") == "runn", f"stem('running') gave {stem('running')!r}"
        assert stem("claimed") == "claim"
        assert stem("quickly") == "quick"
        assert stem("cats") == "cat"
        assert stem("is") == "is", "the 3-char guard must protect 'is'"
        assert stem("was") == "was", "the 3-char guard must protect 'was'"
    t("step 3  stem", s3)

    def s4():
        assert classify(["free", "prize", "today"]) is True
        assert classify(["free", "lunch"]) is False
        assert classify(["free", "lunch"], threshold=1) is True
    t("step 4  classify", s4)

    def s5():
        r = score([True, True, False, False], [True, False, True, False])
        assert r["tp"] == 1 and r["fp"] == 1 and r["fn"] == 1 and r["tn"] == 1, \
            f"table wrong: {r}"
        assert abs(r["precision"] - 0.5) < 1e-9
        assert abs(r["recall"] - 0.5) < 1e-9
        assert abs(r["f1"] - 0.5) < 1e-9
        assert abs(r["accuracy"] - 0.5) < 1e-9
        z = score([False, False], [True, False])
        assert z["precision"] == 0.0 and z["f1"] == 0.0, \
            "divide-by-zero must give 0.0, not a crash"
    t("step 5  score", s5)

    print("\n" + "=" * 62)
    print("  NLP N1 LAB - self check")
    print("=" * 62)
    for name, ok, msg in steps:
        print(f"  [{'PASS' if ok else 'FAIL'}]  {name}" + (f"   <- {msg}" if msg else ""))
    done = all(ok for _, ok, _ in steps)
    print("=" * 62)
    if not done:
        nxt = next(n for n, ok, _ in steps if not ok)
        print(f"  Next up: {nxt}\n")
        return False
    print("  All steps pass. Running the experiments...\n")
    return True


def _experiments():
    truths = [t for _, t in MESSAGES]

    print("-" * 62)
    print("  EXPERIMENT 1 - moving the classifier threshold")
    print("-" * 62)
    print(f"  {'threshold':>10} {'precision':>10} {'recall':>8} {'F1':>8} {'accuracy':>9}")
    rows = []
    for th in (3, 2, 1):
        preds = [classify(preprocess(m), threshold=th) for m, _ in MESSAGES]
        r = score(preds, truths)
        rows.append((th, r))
        print(f"  {th:>10} {r['precision']:>10.3f} {r['recall']:>8.3f} "
              f"{r['f1']:>8.3f} {r['accuracy']:>9.3f}")
    print()
    print("  Read the columns, not the rows:")
    print(f"    precision falls  {rows[0][1]['precision']:.3f} -> {rows[2][1]['precision']:.3f}"
          "   (more flags, more false alarms)")
    print(f"    recall    rises  {rows[0][1]['recall']:.3f} -> {rows[2][1]['recall']:.3f}"
          "   (more flags, fewer misses)")
    print(f"    F1        peaks  in the MIDDLE at {max(r['f1'] for _, r in rows):.3f}")
    print()
    print("  That peak is the whole point of the harmonic mean.  Neither")
    print("  extreme wins: F1 rewards the threshold that balances the two.")
    print()

    print("-" * 62)
    print("  EXPERIMENT 2 - what a stop word list can destroy")
    print("-" * 62)
    a = "This is free and I want it"
    b = "This is not free and I do not want it"
    print(f"  message A : {a}")
    print(f"  message B : {b}")
    print("  (A accepts the offer.  B refuses it.  Opposite meanings.)")
    print()
    keep_a, keep_b = preprocess(a), preprocess(b)
    print(f"  'not' KEPT     A -> {keep_a}")
    print(f"                 B -> {keep_b}")
    print(f"                 same? {keep_a == keep_b}")
    print()
    big = STOPS | {"not"}
    drop_a = [stem(t) for t in remove_stops(tokenize(a), big)]
    drop_b = [stem(t) for t in remove_stops(tokenize(b), big)]
    print(f"  'not' DROPPED  A -> {drop_a}")
    print(f"                 B -> {drop_b}")
    print(f"                 same? {drop_a == drop_b}")
    print()
    if drop_a == drop_b:
        print("  Two messages with OPPOSITE meanings have collapsed to the")
        print("  identical token list.  No classifier downstream - however")
        print("  good - can ever tell them apart again.  The information")
        print("  was destroyed in pre-processing, not in the model.")
    print()
    print("  TODO: write one sentence here saying when you WOULD still")
    print("  want 'not' in your stop list, and when you would not.")
    print("  ...................................................")
    print()

if __name__ == "__main__":
    if _check():
        _experiments()
