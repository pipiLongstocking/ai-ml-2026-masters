"""
NLP Unit N3 - Lab: SOLUTION.

Read this only after a real attempt at lab.py.

By the end of this file you will have trained real dense embeddings with
nothing but Python's standard library - no numpy, no PyTorch. Roughly 60
lines of your own code.

HOW TO WORK THROUGH THIS
  1. Fill in each TODO, top to bottom.
  2. Run:  python3 lab.py
     The self-check names the first function that is still wrong. One of the
     checks replays the EXACT worked example from Section 6 of the companion
     (the "ned / stark" step), so when it passes you have reproduced the
     slides' arithmetic with your own code.
  3. When every check passes, training runs and four experiments print.
"""

import math
import random
from collections import Counter

# --------------------------------------------------------------------------
# A corpus with three topics whose vocabularies never overlap. Small enough
# to train in a second; structured enough that the embeddings mean something.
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
    "the sweet cherry and the sweet apricot make the best jam",
    "sugar makes the tart fruit taste sweet in every pie",

    "the digital computer stores data on a fast disk",
    "a modern computer processes digital data very fast",
    "information is stored as digital data inside the computer",
    "the disk holds data that the computer reads fast",
    "digital information moves from the disk into the computer memory",
    "fast computer memory stores the digital data it reads",
    "the computer reads information from the disk as digital data",
    "data and information are stored on every modern digital computer",
    "the digital disk stores computer data and information",
    "a fast disk gives the computer data and digital information",

    "the guitar was loud and the drum kept a fast beat",
    "she played a loud guitar while the drum held the beat",
    "a quiet guitar and a slow drum beat opened the song",
    "the song was slow and the guitar stayed quiet throughout",
    "he sang the song while the loud guitar drowned the drum",
    "the drum beat was fast but the guitar stayed quiet",
    "a slow song needs a quiet guitar and a soft drum beat",
    "the loud drum and the loud guitar ended the song",
    "the guitar and the drum played a loud fast song",
    "a quiet song has a slow guitar and a soft drum beat",
]

STOPWORDS = frozenset("""
a an and are as at be because been both but by can could did do does every
for from had has have he her here his i if in inside into is it its made no
not of on or she so that the their then there these they this those throughout
to turn up was we were what when which while who will with would you best
every gives give makes make needs need held kept
""".split())

WINDOW = 2        # context window, each side
DIM = 12          # embedding dimension d
K = 4             # negative samples per positive
EPOCHS = 220
LR = 0.08
SEED = 7


def sigmoid(x):
    """Equation (6) of the companion. Guarded against overflow."""
    if x >= 0:
        return 1.0 / (1.0 + math.exp(-x))
    e = math.exp(x)
    return e / (1.0 + e)


def dot(u, v):
    return sum(a * b for a, b in zip(u, v))


# ==========================================================================
# PART 1 - build the training pairs
# ==========================================================================

def tokens(doc, stop=STOPWORDS):
    """Whitespace split, with stop words dropped."""
    return [w for w in doc.split() if w not in stop]


def vocabulary(corpus, min_count=2):
    """Sorted list of words occurring at least min_count times."""
    counts = Counter()
    for doc in corpus:
        counts.update(tokens(doc))
    return sorted(w for w, n in counts.items() if n >= min_count)


def positive_pairs(corpus, vocab, window=WINDOW):
    """Every (target, context) pair inside a window - the POSITIVE examples.

    This is Section 4.1 of the companion: one corpus position with a window
    of +/-2 yields up to four positive pairs. Skip any word not in vocab,
    and never pair a word with itself.

    Returns a list of (target, context) string pairs.

    >>> positive_pairs(["pie jam tart"], ["pie","jam","tart"], window=1)
    [('pie', 'jam'), ('jam', 'pie'), ('jam', 'tart'), ('tart', 'jam')]
    """
    pairs = []
    for doc in corpus:
        ws = [w for w in tokens(doc) if w in vocab]
        for i, target in enumerate(ws):
            lo = max(0, i - window)
            hi = min(len(ws), i + window + 1)
            for j in range(lo, hi):
                if j != i:
                    pairs.append((target, ws[j]))
    return pairs


def noise_distribution(corpus, vocab, alpha=0.75):
    """Weights for sampling negative ("noise") words.

    The slides say noise words are chosen by their WEIGHTED unigram
    frequency. word2vec raises each count to the power alpha = 0.75, which
    lifts rare words a little and holds frequent ones back.

    Return a list of weights aligned with vocab.
    """
    counts = Counter()
    for doc in corpus:
        counts.update(tokens(doc))
    return [counts[w] ** alpha for w in vocab]


# ==========================================================================
# PART 2 - one SGNS update
# ==========================================================================

def update(w, c_pos, c_negs, lr=LR):
    """ONE gradient-descent step. This is Section 6 of the companion.

    Arguments
      w       the target embedding               (list of d floats)
      c_pos   the positive context embedding     (list of d floats)
      c_negs  the k negative context embeddings  (list of lists)

    Modify all the vectors IN PLACE and return the loss (a float).

    The recipe, exactly as in the companion:

      1. For the positive and for each negative, compute the dot product
         with w, push it through the sigmoid, and form the prediction
         error (sigma - t). t is 1 for the positive, 0 for each negative.

      2. The gradient for the TARGET is the sum over all of them of
            error * c                                   -- equation (13)

      3. The gradient for EACH CONTEXT is
            error * w                                   -- equations (11), (12)

      4. Update everything by SUBTRACTING lr * gradient.

    THE TRAP (companion Section 6.7): compute every gradient from the OLD
    vectors before you change anything. If you update w first and then use
    the new w for the context gradients, your numbers will be wrong.

    Loss, for reporting: -log(sigma_pos) - sum(log(1 - sigma_neg)).
    """
    d = len(w)
    # ---- 1. forward pass, from the OLD vectors ----
    s_pos = sigmoid(dot(c_pos, w))
    s_negs = [sigmoid(dot(c, w)) for c in c_negs]

    err_pos = s_pos - 1.0            # t = 1
    err_negs = [s for s in s_negs]   # t = 0, so the error is sigma itself

    # ---- 2. gradient for the target, summed over every context ----
    grad_w = [err_pos * c_pos[j] + sum(e * c[j] for e, c in zip(err_negs, c_negs))
              for j in range(d)]

    # ---- 3. gradients for the contexts, each from the OLD w ----
    grad_pos = [err_pos * w[j] for j in range(d)]
    grad_negs = [[e * w[j] for j in range(d)] for e in err_negs]

    # ---- 4. now, and only now, update everything ----
    for j in range(d):
        w[j] -= lr * grad_w[j]
        c_pos[j] -= lr * grad_pos[j]
    for c, g in zip(c_negs, grad_negs):
        for j in range(d):
            c[j] -= lr * g[j]

    eps = 1e-12
    return -math.log(s_pos + eps) - sum(math.log(1.0 - s + eps) for s in s_negs)


def train(corpus, epochs=EPOCHS, dim=DIM, k=K, lr=LR, seed=SEED, verbose=True):
    """The whole training loop. Already written - read it, do not edit."""
    rng = random.Random(seed)
    vocab = vocabulary(corpus)
    idx = {w: i for i, w in enumerate(vocab)}
    pairs = positive_pairs(corpus, set(vocab))
    weights = noise_distribution(corpus, vocab)

    # Two matrices, randomly initialised - companion Section 5.
    W = [[rng.uniform(-0.5, 0.5) / dim for _ in range(dim)] for _ in vocab]
    C = [[rng.uniform(-0.5, 0.5) / dim for _ in range(dim)] for _ in vocab]

    if verbose:
        print(f"  vocabulary {len(vocab)} words | {len(pairs)} positive pairs "
              f"| d = {dim} | k = {k}")
        print(f"  parameters to learn: 2 x {len(vocab)} x {dim} = "
              f"{2*len(vocab)*dim}\n")

    order = list(range(len(pairs)))
    for ep in range(epochs):
        rng.shuffle(order)
        total = 0.0
        for p in order:
            t, c = pairs[p]
            ti, ci = idx[t], idx[c]
            negs = []
            while len(negs) < k:
                n = rng.choices(range(len(vocab)), weights=weights, k=1)[0]
                if n != ti and n != ci:
                    negs.append(n)
            total += update(W[ti], C[ci], [C[n] for n in negs], lr)
        if verbose and (ep == 0 or (ep + 1) % 55 == 0):
            print(f"    epoch {ep+1:>4}   mean loss {total/len(pairs):.4f}")
    if verbose:
        print()
    # Companion Section 5: one vector per word = w_i + c_i
    E = [[W[i][j] + C[i][j] for j in range(dim)] for i in range(len(vocab))]
    return vocab, idx, E


def cosine(u, v):
    nu = math.sqrt(dot(u, u))
    nv = math.sqrt(dot(v, v))
    return 0.0 if nu == 0 or nv == 0 else dot(u, v) / (nu * nv)


def neighbours(word, vocab, idx, E, k=3):
    """The k nearest words to `word` by cosine, excluding itself."""
    target = E[idx[word]]
    scored = [(o, cosine(target, E[idx[o]])) for o in vocab if o != word]
    scored.sort(key=lambda p: -p[1])
    return scored[:k]


# ==========================================================================
# SELF-CHECK - do not edit below this line
# ==========================================================================

def _check():
    fails = []

    def ck(name, got, want, tol=1e-6):
        if isinstance(want, float):
            ok = abs(got - want) < tol
        elif isinstance(want, list) and want and isinstance(want[0], float):
            ok = len(got) == len(want) and all(abs(a-b) < tol for a, b in zip(got, want))
        else:
            ok = got == want
        if not ok:
            fails.append(f"  {name}\n      got  {got!r}\n      want {want!r}")

    try:
        ck("tokens drops stop words", tokens("the cherry pie"), ["cherry", "pie"])
        ck("vocabulary min_count",
           vocabulary(["cherry cherry pie", "cherry jam"], min_count=2), ["cherry"])
        ck("vocabulary drops stop words",
           vocabulary(["the pie the pie"], min_count=1), ["pie"])

        ck("positive_pairs",
           positive_pairs(["pie jam tart"], {"pie", "jam", "tart"}, window=1),
           [("pie", "jam"), ("jam", "pie"), ("jam", "tart"), ("tart", "jam")])
        ck("positive_pairs window 2",
           len(positive_pairs(["pie jam tart"], {"pie", "jam", "tart"}, window=2)), 6)
        ck("dropping a word closes the gap, as with stop words",
           positive_pairs(["pie jam tart"], {"pie", "tart"}, window=1),
           [("pie", "tart"), ("tart", "pie")])

        nd = noise_distribution(["pie pie pie pie jam"], ["pie", "jam"])
        ck("noise_distribution weights rare words up",
           [round(x, 4) for x in nd], [round(4**0.75, 4), 1.0])

        # ---- the companion's worked example, exactly ----
        w = [-0.018, 0.404, -0.317]
        c_pos = [0.116, 0.723, -0.689]                 # stark
        c_negs = [[-0.940, 0.601, 0.146],              # pimples
                  [-0.622, 0.811, 0.640],              # zebra
                  [-0.077, -0.375, -0.056]]            # idiot
        update(w, c_pos, c_negs, lr=0.05)
        ck("WORKED EXAMPLE: new target embedding for 'ned'",
           [round(x, 3) for x in w], [0.029, 0.388, -0.350], tol=1e-9)
        ck("WORKED EXAMPLE: new context embedding for 'stark'",
           [round(x, 3) for x in c_pos], [0.116, 0.731, -0.695], tol=1e-9)
        ck("WORKED EXAMPLE: new context embedding for 'pimples'",
           [round(x, 3) for x in c_negs[0]], [-0.940, 0.590, 0.155], tol=1e-9)
        ck("WORKED EXAMPLE: new context embedding for 'zebra'",
           [round(x, 3) for x in c_negs[1]], [-0.622, 0.800, 0.648], tol=1e-9)
        ck("WORKED EXAMPLE: new context embedding for 'idiot'",
           [round(x, 3) for x in c_negs[2]], [-0.077, -0.384, -0.049], tol=1e-9)

    except NotImplementedError as e:
        print(f"\n  Not finished: {e}() still raises NotImplementedError.")
        print("  Fill it in, then run again.\n")
        return False

    if fails:
        print("\n  Some checks failed:\n")
        print("\n".join(fails))
        print()
        return False

    print("\n  All checks passed - including the slides' own gradient step.\n")
    return True


# ==========================================================================
# EXPERIMENTS
# ==========================================================================

def _rule(n, title):
    print("=" * 70)
    print(f"EXPERIMENT {n} - {title}")
    print("=" * 70)


def _experiments():
    print("=" * 70)
    print("TRAINING")
    print("=" * 70)
    vocab, idx, E = train(CORPUS)

    PROBES = ["sugar", "cherry", "data", "disk", "guitar", "drum"]

    _rule(1, "the embeddings found the three topics")
    print("  Nearest neighbours by cosine, in a space nobody labelled.\n")
    for w in PROBES:
        if w in idx:
            ns = neighbours(w, vocab, idx, E, 3)
            print(f"  {w:<9} -> " + ", ".join(f"{o} ({s:+.2f})" for o, s in ns))
    print()
    print("  Each word's neighbours come from its own topic. The model never")
    print("  saw a topic label - only which words occurred near which.")

    _rule(2, "dense vs sparse: what changed")
    print(f"\n  These vectors have {DIM} dimensions. The sparse vectors of Unit N2")
    print(f"  had one dimension per vocabulary word ({len(vocab)} here, and")
    print("  20,000-50,000 in practice).\n")
    import statistics
    flat = [x for v in E for x in v]
    zeros = sum(1 for x in flat if abs(x) < 1e-9)
    print(f"  cells that are exactly zero: {zeros} of {len(flat)}"
          f"  ({100*zeros/len(flat):.1f}%)")
    print(f"  mean |value|: {statistics.mean(abs(x) for x in flat):.4f}")
    print("\n  Nothing is zero. Every dimension carries a little information")
    print("  about every word - that is what 'dense' means.")

    _rule(3, "no dimension means anything on its own")
    print("\n  The strongest dimension for each probe word, and which other")
    print("  words also load on it:\n")
    for w in PROBES[:3]:
        if w not in idx:
            continue
        v = E[idx[w]]
        d = max(range(DIM), key=lambda j: abs(v[j]))
        others = sorted(vocab, key=lambda o: -abs(E[idx[o]][d]))[:4]
        print(f"  {w:<9} strongest on dim {d:<3} shared with: {', '.join(others)}")
    print()
    print("  No tidy story - no 'this is the fruit dimension'. The meaning")
    print("  lives in the whole vector, not in any one coordinate. That is")
    print("  the price of dense: it works, but you cannot read it.")

    _rule(4, "the analogy test (companion Section 11)")
    print("\n  king - man + woman = queen needs a corpus far larger than this")
    print("  one. But the parallelogram method itself is three lines of code,")
    print("  so here it is on what we do have:\n")

    def analogy(a, astar, b, n=3):
        if not all(x in idx for x in (a, astar, b)):
            return None
        va, vas, vb = E[idx[a]], E[idx[astar]], E[idx[b]]
        target = [vas[j] - va[j] + vb[j] for j in range(DIM)]
        out = [(o, cosine(target, E[idx[o]])) for o in vocab
               if o not in (a, astar, b)]
        out.sort(key=lambda p: -p[1])
        return out[:n]

    for a, astar, b in [("cherry", "sugar", "guitar"), ("data", "disk", "cherry")]:
        r = analogy(a, astar, b)
        if r:
            print(f"  {a} : {astar} :: {b} : ?")
            print("      " + ", ".join(f"{o} ({s:+.2f})" for o, s in r))
    print()
    print("  The answers are weak, and they should be - 30 sentences cannot")
    print("  support analogy structure. Mikolov's results came from billions")
    print("  of words. What you have proved is that the MACHINERY is right;")
    print("  scale is the other half.")
    print()


if __name__ == "__main__":
    if _check():
        _experiments()
