"""
NLP Unit N4 - Lab: build an n-gram language model, break it, repair it.

Pure Python, no libraries. About 50 lines of your own code.

HOW TO WORK THROUGH THIS
  1. Fill in each TODO, top to bottom.
  2. Run:  python3 lab.py
     The self-check names the first function that is still wrong. Several
     checks replay the SLIDES' OWN NUMBERS - the Sam/ham fractions, the
     Berkeley Restaurant probabilities, and the reconstituted counts - so
     when they pass you have reproduced the lecture exactly.
  3. When every check passes, four experiments run.

solution.py sits next to this file. Try first.
"""

import math
from collections import Counter, defaultdict

BOS, EOS = "<s>", "</s>"

# --------------------------------------------------------------------------
# Corpus 1 - the three-sentence corpus from Section 4.1 of the companion.
# --------------------------------------------------------------------------
SAM = [
    "I am Sam",
    "Sam I am",
    "I do not like green eggs and ham",
]

# --------------------------------------------------------------------------
# Corpus 2 - the REAL Berkeley Restaurant Project counts from the slides.
# 9222 sentences. We cannot ship the corpus, so we ship its counts.
# --------------------------------------------------------------------------
BERKELEY_UNI = {
    "i": 2533, "want": 927, "to": 2417, "eat": 746,
    "chinese": 158, "food": 1093, "lunch": 341, "spend": 278,
}
BERKELEY_BI = {
    ("i", "i"): 5,    ("i", "want"): 827,  ("i", "to"): 0,     ("i", "eat"): 9,
    ("want", "i"): 2, ("want", "to"): 608, ("want", "eat"): 1, ("want", "chinese"): 6,
    ("want", "food"): 6, ("want", "lunch"): 5, ("want", "spend"): 1,
    ("to", "i"): 2,   ("to", "to"): 4,     ("to", "eat"): 686, ("to", "chinese"): 2,
    ("to", "lunch"): 6, ("to", "spend"): 211,
    ("eat", "to"): 2, ("eat", "chinese"): 16, ("eat", "food"): 2, ("eat", "lunch"): 42,
    ("chinese", "i"): 1, ("chinese", "food"): 82, ("chinese", "lunch"): 1,
    ("food", "i"): 15, ("food", "to"): 15, ("food", "chinese"): 1, ("food", "food"): 4,
    ("lunch", "i"): 2, ("lunch", "food"): 1,
    ("spend", "i"): 1, ("spend", "to"): 1,
}
BERKELEY_V = 1446   # unique words in the corpus

# NOTE: the slides publish only the word-word part of the bigram table, so
# these counts contain NO <s>/</s> bigrams. Sentences scored against the
# Berkeley model therefore use padded=False - otherwise every sentence would
# fail at its boundaries for a reason that has nothing to do with the lesson.


def pad(sentence, padded=True):
    """Split a sentence, optionally wrapping it in boundary tokens."""
    toks = sentence.split()
    return ([BOS] + toks + [EOS]) if padded else toks


# ==========================================================================
# PART 1 - counting and the maximum likelihood estimate
# ==========================================================================

def ngram_counts(corpus):
    """Count unigrams and bigrams over a padded corpus.

    Returns (uni, bi), both Counters. uni counts every token INCLUDING <s>
    and </s>; bi counts every adjacent pair.

    >>> u, b = ngram_counts(["a b"])
    >>> u["<s>"], b[("<s>", "a")], b[("b", "</s>")]
    (1, 1, 1)
    """
    uni, bi = Counter(), Counter()
    for sentence in corpus:
        toks = pad(sentence)
        # TODO: update uni with every token, and bi with every adjacent pair.
        raise NotImplementedError("ngram_counts")
    return uni, bi


def mle(uni, bi, prev, word):
    """Maximum likelihood estimate P(word | prev) - companion equation (5).

    P(word | prev) = C(prev, word) / C(prev)

    THE TRAP: the denominator is the count of the CONTEXT word, not the
    corpus size and not the number of sentences. Return 0.0 if C(prev) is 0.
    """
    # TODO
    raise NotImplementedError("mle")


# ==========================================================================
# PART 2 - scoring a sentence
# ==========================================================================

def sentence_logprob(uni, bi, sentence, prob_fn=None, padded=True):
    """log P(sentence) under a bigram model.

    Sum the logs of each bigram probability - companion Section 4.6 explains
    why we work in log space rather than multiplying.

    prob_fn(uni, bi, prev, word) supplies the probability; default is mle.
    Return float("-inf") if any bigram has probability 0 (that is the whole
    point of Experiment 1 - do NOT silently skip zeros).

    padded=False scores the words alone, with no <s>/</s> - needed for the
    Berkeley counts, which have no boundary statistics.
    """
    if prob_fn is None:
        prob_fn = mle
    toks = pad(sentence, padded)
    total = 0.0
    # TODO: for each adjacent pair, get its probability; if it is 0 return
    #       -inf, otherwise add its log to total.
    raise NotImplementedError("sentence_logprob")


# ==========================================================================
# PART 3 - smoothing
# ==========================================================================

def add_one(uni, bi, prev, word, V):
    """Laplace add-1 smoothing - companion equation (7).

    P*(word | prev) = (C(prev, word) + 1) / (C(prev) + V)

    THE TRAP: it is + V, not + 1. You added 1 to the count of EVERY one of
    the V possible next words, so the denominator grows by V.
    """
    # TODO
    raise NotImplementedError("add_one")


def reconstituted(uni, bi, prev, word, V):
    """The count that add-1 effectively leaves you with - equation (9).

        c* = (C(prev, word) + 1) * C(prev) / (C(prev) + V)

    Returns a float.
    """
    # TODO
    raise NotImplementedError("reconstituted")


# ==========================================================================
# PART 4 - perplexity
# ==========================================================================

def perplexity(uni, bi, corpus, prob_fn=None, padded=True):
    """Perplexity of a corpus under a bigram model - equation (13).

        PP = P(w1...wN) ** (-1/N)

    Work in log space:  PP = exp( -(1/N) * sum of log probabilities ).

    N is the number of PREDICTED tokens - i.e. the number of bigrams you
    scored, which for a padded sentence of k words is k+1 (every token
    after <s>, including </s>).

    Return float("inf") if any bigram has probability 0 - perplexity really
    is undefined there, and saying so is more honest than returning a number.
    """
    if prob_fn is None:
        prob_fn = mle
    total, n = 0.0, 0
    for sentence in corpus:
        toks = pad(sentence, padded)
        # TODO: accumulate the log probability of every bigram, counting
        #       each scored token in n. Return inf on a zero.
        raise NotImplementedError("perplexity")
    return math.exp(-total / n)


# ==========================================================================
# SELF-CHECK - do not edit below this line
# ==========================================================================

def _check():
    fails = []

    def ck(name, got, want, tol=1e-6):
        ok = (abs(got - want) < tol) if isinstance(want, float) else (got == want)
        if not ok:
            fails.append(f"  {name}\n      got  {got!r}\n      want {want!r}")

    try:
        u, b = ngram_counts(SAM)
        ck("C(<s>)", u[BOS], 3)
        ck("C(I)", u["I"], 3)
        ck("C(am)", u["am"], 2)
        ck("C(<s>, I)", b[(BOS, "I")], 2)

        # ---- the slides' own fractions ----
        ck("SLIDES: P(I|<s>)", mle(u, b, BOS, "I"), 2 / 3)
        ck("SLIDES: P(Sam|<s>)", mle(u, b, BOS, "Sam"), 1 / 3)
        ck("SLIDES: P(am|I)", mle(u, b, "I", "am"), 2 / 3)
        ck("SLIDES: P(do|I)", mle(u, b, "I", "do"), 1 / 3)
        ck("SLIDES: P(Sam|am)", mle(u, b, "am", "Sam"), 0.5)
        ck("SLIDES: P(</s>|Sam)", mle(u, b, "Sam", EOS), 0.5)

        ck("P(<s> I am Sam </s>)",
           math.exp(sentence_logprob(u, b, "I am Sam")), 1 / 9)

        # ---- the real Berkeley numbers ----
        BU, BB = Counter(BERKELEY_UNI), Counter(BERKELEY_BI)
        ck("BERKELEY: P(want|i)", round(mle(BU, BB, "i", "want"), 2), 0.33)
        ck("BERKELEY: P(to|want)", round(mle(BU, BB, "want", "to"), 2), 0.66)
        ck("BERKELEY: P(eat|to)", round(mle(BU, BB, "to", "eat"), 2), 0.28)
        ck("BERKELEY: P(to|i) is a ZERO", mle(BU, BB, "i", "to"), 0.0)

        # ---- smoothing, against the slides ----
        ck("SLIDES: add-1 P(want|i)",
           round(add_one(BU, BB, "i", "want", BERKELEY_V), 2), 0.21)
        ck("SLIDES: add-1 P(to|want)",
           round(add_one(BU, BB, "want", "to", BERKELEY_V), 2), 0.26)
        ck("SLIDES: add-1 P(eat|to)",
           round(add_one(BU, BB, "to", "eat", BERKELEY_V), 2), 0.18)
        ck("add-1 removes the zero",
           round(add_one(BU, BB, "i", "to", BERKELEY_V), 5), 0.00025)

        ck("SLIDES: c*(i, want)",
           round(reconstituted(BU, BB, "i", "want", BERKELEY_V)), 527)
        ck("SLIDES: c*(want, to)",
           round(reconstituted(BU, BB, "want", "to", BERKELEY_V)), 238)

        # ---- perplexity: the branching-factor result ----
        digits = [" ".join("0123456789")]
        du, db = ngram_counts(digits * 1)
        uniform = lambda uu, bb, p, w: 0.1
        pp = perplexity(du, db, digits, prob_fn=uniform)
        ck("BRANCHING FACTOR: uniform over 10 -> PP = 10", round(pp, 6), 10.0)

    except NotImplementedError as e:
        print(f"\n  Not finished: {e}() still raises NotImplementedError.")
        print("  Fill it in, then run again.\n")
        return False

    if fails:
        print("\n  Some checks failed:\n")
        print("\n".join(fails))
        print()
        return False

    print("\n  All checks passed - your numbers match the slides exactly.\n")
    return True


# ==========================================================================
# EXPERIMENTS
# ==========================================================================

def _rule(n, title):
    print("=" * 70)
    print(f"EXPERIMENT {n} - {title}")
    print("=" * 70)


def _experiments():
    BU, BB = Counter(BERKELEY_UNI), Counter(BERKELEY_BI)
    V = BERKELEY_V

    _rule(1, "one zero kills the whole sentence")
    print("\n  Berkeley Restaurant bigram model, unsmoothed.\n")
    for sent in ["i want to eat", "want to eat lunch",
                 "i want chinese food", "i to eat"]:
        lp = sentence_logprob(BU, BB, sent, padded=False)
        if lp == float("-inf"):
            toks = sent.split()
            bad = [f"({a}, {b})" for a, b in zip(toks, toks[1:])
                   if mle(BU, BB, a, b) == 0.0]
            print(f"  {sent:<22} log P = {'-inf':>9}   P = 0        "
                  f"<-- unseen: {', '.join(bad)}")
        else:
            print(f"  {sent:<22} log P = {lp:9.3f}   P = {math.exp(lp):.3e}")
    print()
    print("  Three sentences score fine. The fourth contains exactly ONE")
    print("  unseen bigram - C(i, to) = 0 - and that single zero makes the")
    print("  whole product zero. Not small. Zero.")
    print()
    print("  Note what 'i to eat' is NOT: it is not nonsense the model is")
    print("  rightly rejecting. The model has no opinion about it at all.")
    print("  It simply never saw that pair, and a product cannot recover.")

    _rule(2, "add-1 repairs it, and sends the bill")
    print("\n  The same sentences, smoothed:\n")
    sm = lambda uu, bb, p, w: add_one(uu, bb, p, w, V)
    for s in ["i want to eat", "i want chinese food", "i to eat"]:
        lp = sentence_logprob(BU, BB, s, prob_fn=sm, padded=False)
        print(f"  {s:<22} log P = {lp:8.3f}   P = {math.exp(lp):.3e}")
    print("\n  Every sentence is now scoreable. What did it cost?\n")
    print(f"  {'bigram':<16}{'C(ctx)':>8}{'raw c':>8}{'c*':>9}{'discount':>10}")
    print("  " + "-" * 51)
    for prev, word in [("i", "want"), ("to", "eat"), ("want", "to"),
                       ("eat", "lunch"), ("chinese", "food")]:
        c = BB[(prev, word)]
        cs = reconstituted(BU, BB, prev, word, V)
        print(f"  {prev + ' ' + word:<16}{BU[prev]:>8}{c:>8}{cs:>9.1f}{cs / c:>10.2f}")
    print()
    print("  Read the first and last columns together: the SMALLER the context")
    print("  count, the HARSHER the discount. 'chinese' occurs 158 times, so")
    print("  the +V = +1446 in the denominator swamps it - and 82 real")
    print("  observations are treated as 8. A 10x reduction.")
    print("\n  That is why the slides call add-1 a blunt instrument, and why it")
    print("  is not used for n-grams (though it is fine for text classification,")
    print("  where the zeros are far fewer).")

    _rule(3, "perplexity ranks the models - and exposes add-1")
    covered = ["i want to eat lunch", "i want chinese food", "chinese food"]
    gappy   = covered + ["i to eat"]
    uni_total = sum(BERKELEY_UNI.values())
    unigram = lambda uu, bb, p, w: BERKELEY_UNI.get(w, 0) / uni_total

    def show(title, hs):
        print("\n  " + title)
        for s in hs:
            print("      " + s)
        print()
        print(f"      {'model':<18}{'perplexity':>14}")
        print("      " + "-" * 32)
        for name, fn in (("unigram", unigram), ("bigram, raw", None),
                         ("bigram, add-1", sm)):
            pp = perplexity(BU, BB, hs, prob_fn=fn, padded=False)
            shown = "undefined" if pp == float("inf") else f"{pp:14.1f}"
            print(f"      {name:<18}{shown:>14}")

    show("HELD-OUT SET A - every bigram was seen in training:", covered)
    print()
    print("  Two things to read here.")
    print()
    print("  1. The bigram model beats the unigram model by a wide margin -")
    print("     the same ordering the WSJ table reports (962 vs 170).")
    print()
    print("  2. Add-1 makes perplexity WORSE than the raw model. That is not")
    print("     a bug: on data the raw model already covers, smoothing has")
    print("     nothing to fix and only takes mass away from the evidence.")
    print("     This is Experiment 2's discount table, measured.")

    show("HELD-OUT SET B - the same, plus one sentence with an unseen bigram:",
         gappy)
    print()
    print("  Now the raw model is UNDEFINED. Not 'very large' - undefined.")
    print("  One zero makes the test-set probability zero, and perplexity")
    print("  divides by it.")
    print()
    print("  So the real case for smoothing is not that it improves your")
    print("  score. It is that WITHOUT it you have no score at all the")
    print("  moment the test set steps outside the training data - which")
    print("  real test sets always do.")

    _rule(4, "perplexity IS the branching factor")
    print("\n  A uniform model over k symbols, scored on a sequence of them:\n")
    print(f"  {'k symbols':>12}{'P(each)':>12}{'perplexity':>14}")
    print("  " + "-" * 38)
    for k in (2, 4, 10, 26):
        syms = [" ".join(str(i) for i in range(k))]
        uu, bb = ngram_counts(syms)
        pp = perplexity(uu, bb, syms, prob_fn=lambda a, b, p, w, k=k: 1.0 / k)
        print(f"  {k:>12}{1 / k:>12.4f}{pp:>14.4f}")
    print()
    print("  The perplexity equals k every single time.")
    print()
    print("  THAT is what the formula means. Perplexity is the weighted average")
    print("  BRANCHING FACTOR: a model with perplexity 170 on the WSJ is as")
    print("  uncertain as if it were choosing uniformly among 170 words at")
    print("  every position. Lower perplexity = fewer effective choices =")
    print("  a better model.")
    print()


if __name__ == "__main__":
    if _check():
        _experiments()
