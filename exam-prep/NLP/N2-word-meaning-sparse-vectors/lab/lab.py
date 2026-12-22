"""
NLP Unit N2 - Lab: build a word space from scratch.

You start with 24 plain sentences and finish with a program that answers
"which words mean something like THIS one?" - using nothing but counting,
the cosine formula, and tf-idf. No libraries. Pure Python.

HOW TO WORK THROUGH THIS
  1. Fill in each TODO, top to bottom. Every one is a few lines.
  2. Run:  python3 lab.py
     The self-check names the first function that is still wrong.
  3. When every check passes, four experiments run on their own. Read them;
     they are the point of the lab, and two of them show the method FAILING.

solution.py sits next to this file. Try first.
"""

import math
from collections import Counter, defaultdict

# --------------------------------------------------------------------------
# A tiny corpus with three topics - baking, computing, music - and no
# vocabulary shared between them except ordinary English. Small enough that
# you can check any number by hand, big enough that the counts mean something.
# --------------------------------------------------------------------------
CORPUS = [
    "the cherry pie tastes sweet because the sugar melts into the fruit",
    "she baked a cherry tart and the sugar made the fruit taste sweet",
    "an apricot tart needs sugar or the fruit will not taste sweet",
    "the apricot jam is sweet and the sugar keeps the fruit fresh",
    "strawberry jam on a tart is sweet and the fruit smells of sugar",
    "the strawberry pie was sweet and the baked fruit smelled of sugar",
    "he spread apricot jam on the pie and tasted the sweet fruit",
    "cherry and strawberry fruit both turn sweet when you add sugar",

    "the digital computer stores data on a fast disk",
    "a modern computer processes digital data very fast",
    "information is stored as digital data inside the computer",
    "the disk holds data that the computer reads fast",
    "digital information moves from the disk into the computer memory",
    "fast computer memory stores the digital data it reads",
    "the computer reads information from the disk as digital data",
    "data and information are stored digitally on every modern computer",

    "the guitar was loud and the drum kept a fast beat",
    "she played a loud guitar while the drum held the beat",
    "a quiet guitar and a slow drum beat opened the song",
    "the song was slow and the guitar stayed quiet throughout",
    "he sang the song while the loud guitar drowned the drum",
    "the drum beat was fast but the guitar stayed quiet",
    "a slow song needs a quiet guitar and a soft drum beat",
    "the loud drum and the loud guitar ended the song",
]

# Function words. They appear everywhere, so they tell you nothing about
# which topic a word belongs to. Experiment 1 shows what happens when you
# leave them in - which is why this list exists.
STOPWORDS = frozenset("""
a an and are as at be because been both but by can could did do does every
for from had has have he her here his i if in inside into is it its made no
not of on or she so that the their then there these they this those throughout
to turn up was we were what when which while who will with would you
""".split())


# ==========================================================================
# PART 1 - from text to a word-word matrix
# ==========================================================================

def tokens(doc):
    """Split a document into word tokens.

    The corpus is already lowercase with no punctuation, so this is a plain
    whitespace split.

    >>> tokens("the cherry pie")
    ['the', 'cherry', 'pie']
    """
    # TODO: return the whitespace-separated tokens of doc
    raise NotImplementedError("tokens")


def vocabulary(corpus, stop=frozenset(), min_count=1):
    """The sorted list of words we will use as vector dimensions.

    Two filters, both of which the slides justify:
      - drop anything in `stop`;
      - drop anything occurring fewer than `min_count` times in the whole
        corpus. (The slides note that keeping words past roughly the 50,000
        most frequent "is generally not helpful" - rare words have too
        little evidence behind them to place reliably.)

    Sorting matters only so your dimensions line up with everyone else's.

    >>> vocabulary(["b a a", "c a"], min_count=2)
    ['a']
    """
    # TODO: count every token across the corpus, then return the sorted list
    #       of words that survive BOTH filters.
    raise NotImplementedError("vocabulary")


def cooccurrence(corpus, window=2, stop=frozenset()):
    """Build the word-word (term-context) matrix of Section 6.

    For each token position, look `window` tokens to its LEFT and `window`
    tokens to its RIGHT. Every context word in that span gets +1 in the
    target word's row.

    Returns a dict-of-dicts:  M[target][context] = count

    Three rules that matter:
      - Remove stop words BEFORE measuring the window, so that dropping
        "the" pulls the real words closer together rather than leaving a gap.
      - Never run past either end of a document.
      - A word is not its own context: skip position i itself.

    With window=1 and the document "a b c":
        M["a"]["b"] == 1
        M["b"]["a"] == 1  and  M["b"]["c"] == 1
        M["a"]["c"] == 0          (two apart - outside the window)
        M["a"]["a"] == 0          (never its own context)
    """
    M = defaultdict(lambda: defaultdict(int))
    for doc in corpus:
        ws = [w for w in tokens(doc) if w not in stop]
        for i, target in enumerate(ws):
            # TODO: compute the window bounds, then add 1 to M[target][ws[j]]
            #       for every j inside the window other than i.
            # Hint: lo = max(0, i - window)
            #       hi = min(len(ws), i + window + 1)
            raise NotImplementedError("cooccurrence")
    return M


def to_vector(M, word, vocab):
    """One row of the matrix, as a plain list of numbers.

    One entry per vocabulary word, IN VOCAB ORDER, so that any two words'
    vectors can be compared position by position. Words that never
    co-occurred contribute 0.
    """
    # TODO: return the count of each vocab word in M[word], in vocab order
    raise NotImplementedError("to_vector")


# ==========================================================================
# PART 2 - measuring similarity
# ==========================================================================

def dot(v, w):
    """Dot product: multiply elementwise, then sum."""
    # TODO
    raise NotImplementedError("dot")


def norm(v):
    """Euclidean length: the square root of the sum of the squares."""
    # TODO
    raise NotImplementedError("norm")


def cosine(v, w):
    """Cosine similarity - equation (12) of the companion.

        cos(v, w) = (v . w) / (|v| * |w|)

    GUARD: if either vector is all zeros its length is 0 and you would
    divide by zero. Return 0.0 - a word with no recorded context is
    similar to nothing.
    """
    # TODO
    raise NotImplementedError("cosine")


def neighbours(M, word, vocab, k=3):
    """The k words most similar to `word` by cosine, excluding itself.

    Returns (other_word, score) pairs, highest score first.
    """
    # TODO: vectorise `word`, score it against every OTHER word in vocab,
    #       sort by score descending, return the top k.
    raise NotImplementedError("neighbours")


# ==========================================================================
# PART 3 - tf-idf
# ==========================================================================

def tf(word, doc):
    """Squashed term frequency - equation (15).

        tf = log10(count of word in doc + 1)
    """
    # TODO
    raise NotImplementedError("tf")


def idf(word, corpus):
    """Inverse document frequency - equation (16).

        idf = log10(N / df)

    N is the number of documents; df is the number of documents the word
    appears IN - not the total number of occurrences.

    GUARD: a word in no document would divide by zero. Return 0.0.
    """
    # TODO
    raise NotImplementedError("idf")


def tfidf(word, doc, corpus):
    """The product of the two factors - equation (17)."""
    # TODO
    raise NotImplementedError("tfidf")


# ==========================================================================
# SELF-CHECK - do not edit below this line
# ==========================================================================

def _check():
    fails = []

    def ck(name, got, want, tol=1e-6):
        ok = abs(got - want) < tol if isinstance(want, float) else got == want
        if not ok:
            fails.append(f"  {name}\n      got  {got!r}\n      want {want!r}")

    try:
        ck("tokens", tokens("the cherry pie"), ["the", "cherry", "pie"])

        ck("vocabulary plain", vocabulary(["b a", "c a"]), ["a", "b", "c"])
        ck("vocabulary min_count", vocabulary(["b a a", "c a"], min_count=2), ["a"])
        ck("vocabulary stop", vocabulary(["b a", "c a"], stop={"a"}), ["b", "c"])

        M = cooccurrence(["a b c"], window=1)
        ck("cooccurrence a-b", M["a"]["b"], 1)
        ck("cooccurrence b-a", M["b"]["a"], 1)
        ck("cooccurrence b-c", M["b"]["c"], 1)
        ck("cooccurrence a-c (outside window)", M["a"]["c"], 0)
        ck("cooccurrence self", M["a"]["a"], 0)
        ck("cooccurrence repeated word",
           cooccurrence(["a b a"], window=1)["b"]["a"], 2)
        ck("cooccurrence closes the gap left by a stop word",
           cooccurrence(["a the b"], window=1, stop={"the"})["a"]["b"], 1)

        ck("to_vector", to_vector(M, "b", ["a", "b", "c"]), [1, 0, 1])

        ck("dot", dot([1, 2, 3], [4, 5, 6]), 32)
        ck("norm", norm([3, 4]), 5.0)
        ck("cosine identical", cosine([1, 2], [1, 2]), 1.0)
        ck("cosine orthogonal", cosine([1, 0], [0, 1]), 0.0)
        ck("cosine ignores length", cosine([1, 2], [10, 20]), 1.0)
        ck("cosine zero-vector guard", cosine([0, 0], [1, 2]), 0.0)

        # The slides' own three-dimensional example.
        cherry = [442.0, 8.0, 2.0]
        digital = [5.0, 1683.0, 1670.0]
        info = [5.0, 3982.0, 3325.0]
        ck("slides: cos(cherry, information)", cosine(cherry, info), 0.0178, 5e-4)
        ck("slides: cos(digital, information)", cosine(digital, info), 0.9963, 5e-4)

        ck("tf", tf("a", "a a a"), math.log10(4))
        ck("tf of an absent word", tf("z", "a a a"), 0.0)
        ck("idf of a word in every document", idf("a", ["a b", "a c"]), 0.0)
        ck("idf of a word in one of four",
           idf("a", ["a b", "c", "d", "e"]), math.log10(4.0))
        ck("idf unseen-word guard", idf("zz", ["a b", "c"]), 0.0)
        ck("tfidf is the product",
           tfidf("a", "a a", ["a a", "b", "c", "d"]),
           math.log10(3) * math.log10(4))

        # The slides' "wit" example: tf = 1.322, idf = 0.037, tf-idf = 0.049
        ck("slides: wit tf", round(math.log10(21), 3), 1.322)
        ck("slides: wit idf", round(math.log10(37 / 34), 3), 0.037)
        ck("slides: wit tf-idf", round(math.log10(21) * math.log10(37 / 34), 3), 0.049)

    except NotImplementedError as e:
        print(f"\n  Not finished: {e}() still raises NotImplementedError.")
        print("  Fill it in, then run again.\n")
        return False

    if fails:
        print("\n  Some checks failed:\n")
        print("\n".join(fails))
        print()
        return False

    print("\n  All checks passed.\n")
    return True


# ==========================================================================
# EXPERIMENTS
# ==========================================================================

def _rule(n, title):
    print("=" * 70)
    print(f"EXPERIMENT {n} - {title}")
    print("=" * 70)


def _experiments():
    PROBES = ["sugar", "cherry", "data", "disk", "guitar", "drum"]

    # Two matrices: one raw, one filtered. The contrast IS the lesson.
    raw_vocab = vocabulary(CORPUS)
    raw_M = cooccurrence(CORPUS, window=2)

    vocab = vocabulary(CORPUS, stop=STOPWORDS, min_count=3)
    M = cooccurrence(CORPUS, window=2, stop=STOPWORDS)

    _rule(1, "raw counts do NOT discover the topics")
    print("  Nearest neighbours by cosine, counting every word including")
    print(f'  "the", "and", "was". Vocabulary: {len(raw_vocab)} words.\n')
    for w in PROBES:
        ns = neighbours(raw_M, w, raw_vocab, k=3)
        print(f"  {w:<9} -> " + ", ".join(f"{o} ({s:.2f})" for o, s in ns))
    print()
    print("  Mostly junk. Baking words have computing neighbours and the")
    print("  scores are all middling. Every content word sits next to the")
    print("  same handful of function words, so every content word looks")
    print("  a bit like every other one.")
    print("  This is the slides' point: RAW FREQUENCY IS A BAD REPRESENTATION.")

    print()
    _rule(2, "drop the function words and the topics appear")
    print("  The same code, the same corpus, the same cosine. The only")
    print("  change is which words are allowed to be dimensions:")
    print(f"  stop words removed, and words seen fewer than 3 times dropped.")
    print(f"  Vocabulary: {len(raw_vocab)} words -> {len(vocab)} words.\n")
    for w in PROBES:
        ns = neighbours(M, w, vocab, k=3)
        print(f"  {w:<9} -> " + ", ".join(f"{o} ({s:.2f})" for o, s in ns))
    print()
    print("  Now every neighbour is from the right topic, and the scores are")
    print("  higher and better separated. Nobody told the program that")
    print("  'sugar' is food or 'disk' is hardware. Counting found it.")

    print()
    _rule(3, "why the raw dot product is not a similarity measure")
    print('  "the" is the most frequent word here, so its row is by far the')
    print("  longest. Section 7.2 says that alone will win it the dot")
    print("  product. Watch the two measures disagree.\n")
    print(f"  {'pair':<30}{'dot':>8}{'cosine':>10}")
    print("  " + "-" * 48)
    for a, b in [("cherry", "strawberry"), ("cherry", "the"),
                 ("data", "information"), ("data", "the")]:
        va, vb = to_vector(raw_M, a, raw_vocab), to_vector(raw_M, b, raw_vocab)
        print(f"  {a + ' vs ' + b:<30}{dot(va, vb):>8}{cosine(va, vb):>10.3f}")
    lens = {w: norm(to_vector(raw_M, w, raw_vocab))
            for w in ["the", "cherry", "data"]}
    print()
    print("  Vector lengths: " + ", ".join(f"|{w}| = {v:.1f}" for w, v in lens.items()))
    print()
    print("  Read it in pairs. By raw dot product, 'cherry' is closer to")
    print("  'the' than to 'strawberry', and 'data' is closer to 'the' than")
    print("  to 'information'. Both are absurd, and both come from length")
    print("  alone. Cosine divides the length out and the ranking flips.")

    print()
    _rule(4, "tf-idf finds what each document is ABOUT")
    print("  Top 3 words of a document by tf-idf, against top 3 by raw count.\n")
    for i in (0, 8, 16):
        doc = CORPUS[i]
        ws = sorted(set(tokens(doc)) & set(vocab))
        by_tfidf = sorted(ws, key=lambda w: -tfidf(w, doc, CORPUS))[:3]
        by_count = sorted(set(tokens(doc)),
                          key=lambda w: (-tokens(doc).count(w), w))[:3]
        print(f"  doc {i}: {doc}")
        print(f"      by tf-idf    -> {', '.join(by_tfidf)}")
        print(f"      by raw count -> {', '.join(by_count)}")
    print()
    print("  Raw count keeps electing 'the' and 'a'. tf-idf never does:")
    print("  those words appear in nearly every document, so their idf is")
    print("  near zero and the product collapses no matter how often they")
    print("  occur. tf-idf discovered the stop list by itself.")

    print()
    _rule(5, "where distributional semantics breaks (Section 2.5)")
    for a, b in [("loud", "quiet"), ("fast", "slow")]:
        if a in vocab and b in vocab:
            s = cosine(to_vector(M, a, vocab), to_vector(M, b, vocab))
            print(f"\n  cosine({a}, {b}) = {s:.3f}")
    print()
    print("  These are ANTONYMS, and the model calls them similar. That is")
    print("  not a bug you can tune away: 'loud' and 'quiet' genuinely do")
    print("  occupy the same slot in the same kind of sentence. Distribution")
    print("  measures 'same context', and same context is not same meaning.")
    print("  Remember this one - it is the standard criticism of the whole")
    print("  approach, and a very common exam question.")
    print()


if __name__ == "__main__":
    if _check():
        _experiments()
