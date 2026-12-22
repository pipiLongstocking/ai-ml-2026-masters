#!/usr/bin/env python3
"""
NLP Unit N6 -- Guided Lab
Neural Language Models
================================================================

    python3 lab.py

No libraries. Pure Python. Trains in a few seconds.

You build a complete feedforward neural language model: embedding lookup,
concatenation, hidden layer, softmax over the vocabulary, and backprop
through all of it.

Experiment 4 is the point of the whole unit. You train on a corpus that
contains "cat gets fed" but never "dog gets fed", then ask both a
count-based model and your neural model what comes after "dog gets".
One of them can answer.
"""
import math, random

LINE = "-" * 68

# =============================================================================
# PART 1 -- THE INPUT LAYER
# =============================================================================

def one_hot(idx, V):
    """A list of V zeros with a single 1.0 at position idx."""
    # TODO
    raise NotImplementedError("implement one_hot")

def lookup(E, idx):
    """E is d x V, stored as a list of d rows. Return COLUMN idx as a list.

    This is the word's embedding. One line with a list comprehension.
    """
    # TODO
    raise NotImplementedError("implement lookup")

def matvec_onehot(E, oh):
    """The honest matrix-vector product E @ oh.

    Implement it the slow way -- every row dotted with the whole vector --
    so Experiment 1 can prove it gives the same answer as lookup().
    """
    # TODO
    raise NotImplementedError("implement matvec_onehot")

def concat(vecs):
    """Join a list of vectors end to end into one long vector."""
    # TODO
    raise NotImplementedError("implement concat")

# =============================================================================
# PART 2 -- THE FORWARD PASS
# =============================================================================

def softmax(z):
    """softmax(z_i) = exp(z_i) / sum_j exp(z_j).

    IMPORTANT: subtract max(z) from every entry before exponentiating.
    Mathematically it changes nothing (the constant cancels top and bottom)
    but it stops exp() overflowing on large scores.
    """
    # TODO
    raise NotImplementedError("implement softmax")

def forward(E, W, b, U, ctx):
    """ctx is a list of N word indices. Return (e, h, z, yhat).

        e    = concat of the N embeddings            (N*d long)
        h    = sigmoid(W e + b)                      (d_h long)
        z    = U h                                   (V long)
        yhat = softmax(z)                            (V long, sums to 1)
    """
    # TODO
    raise NotImplementedError("implement forward")

# =============================================================================
# PART 3 -- TRAINING
# =============================================================================

def backward(E, W, b, U, ctx, target, lr, update_E=True):
    """One SGD step on one example. Return the loss -log(yhat[target]).

    The gradients, in order:

        dz  = yhat - y          where y is one-hot at `target`
                                (same "error times input" shape as N5)
        dh  = U^T dz
        dzh = dh * h * (1 - h)  through the sigmoid
        de  = W^T dzh           only needed if E is being learned

    Then update U, W, b, and (if update_E) the N columns of E you used.
    Note you only touch the columns of E for words in THIS context.
    """
    # TODO
    raise NotImplementedError("implement backward")

def perplexity(E, W, b, U, examples):
    """exp(mean negative log-likelihood). Lower is better -- see Unit N4."""
    tot = 0.0
    for ctx, tgt in examples:
        _, _, _, yhat = forward(E, W, b, U, ctx)
        tot += -math.log(max(yhat[tgt], 1e-12))
    return math.exp(tot / len(examples))


# =============================================================================
#                            CORPUS AND SETUP
# =============================================================================

CORPUS = """
the cat is hungry
the dog is hungry
my cat is hungry
my dog is hungry
i feed the cat every morning
i feed the dog every morning
the cat sleeps every morning
the dog sleeps every morning
my cat sleeps in the garden
my dog sleeps in the garden
i like my cat
i like my dog
the cat runs in the garden
the dog runs in the garden
please watch the cat
please watch the dog
the cat is my friend
the dog is my friend
i have to make sure that the cat gets fed
please make sure that the cat gets fed
i have to make sure that the cat gets fed
the cat gets fed every morning
""".strip().split("\n")

# NOTE ON THE CORPUS. "cat" and "dog" deliberately share almost every
# context -- both are hungry, both sleep, both run in the garden. That is
# what pushes their embeddings together, and it is the only reason
# Experiment 4 can work.
#
# Equally deliberately, "gets" follows ONLY "cat". The context "dog gets"
# NEVER appears, so when Experiment 4 asks for P(w | the dog gets) it is
# asking about a trigram the model has genuinely never seen.

N = 3          # context window
D = 14         # embedding dimension
DH = 24        # hidden layer


def build_vocab(corpus):
    words = sorted({w for line in corpus for w in line.split()})
    return words, {w: i for i, w in enumerate(words)}


def make_examples(corpus, w2i, n=N):
    ex = []
    for line in corpus:
        toks = ["<s>"] * n + line.split()
        for t in range(n, len(toks)):
            ex.append(([w2i[x] for x in toks[t-n:t]], w2i[toks[t]]))
    return ex


def init(V, d=D, dh=DH, seed=11):
    rnd = random.Random(seed)
    r = lambda n_: [rnd.uniform(-0.3, 0.3) for _ in range(n_)]
    E = [r(V) for _ in range(d)]
    W = [r(n_=n*d) for n in [N] for _ in range(dh)]
    b = [0.0] * dh
    U = [r(dh) for _ in range(V)]
    return E, W, b, U


def top_k(yhat, words, k=5):
    order = sorted(range(len(yhat)), key=lambda i: -yhat[i])[:k]
    return [(words[i], yhat[i]) for i in order]


# =============================================================================
#                              EXPERIMENTS
# =============================================================================

def experiment_1():
    print(LINE); print("EXPERIMENT 1  --  the one-hot multiply is a lie"); print(LINE)
    E = [[0.1, 0.9, 0.4],
         [0.8, 0.2, 0.3],
         [0.5, 0.5, 0.9],
         [0.2, 0.7, 0.1]]
    names = ["cat", "dog", "car"]
    print("  E (4 rows x 3 words), one column per word:\n")
    print("            " + "".join(f"{n:>8s}" for n in names))
    for r in range(4):
        print(f"    row {r}:  " + "".join(f"{E[r][c]:8.1f}" for c in range(3)))
    print("\n  Take 'dog', index 1:\n")
    oh = one_hot(1, 3)
    print(f"    one-hot        = {oh}")
    slow = matvec_onehot(E, oh)
    fast = lookup(E, 1)
    print(f"    E @ one-hot    = {slow}      (the honest multiply)")
    print(f"    column 1 of E  = {fast}      (a table lookup)")
    print(f"    identical?       {slow == fast}")
    print("\n  Every term with a zero vanished. Multiplying by a one-hot vector")
    print("  just SELECTS A COLUMN. No real implementation performs this")
    print("  multiplication - it is a lookup, written as a matrix product")
    print("  only because that keeps the equations uniform.")
    print(f"\n  Cost if you really multiplied, with |V| = 10,000 and d = 300:")
    print(f"    {300*10000:,} multiply-adds, of which {300*9999:,} are times zero.")

    print("\n  Now concatenation - how three words become one input vector:\n")
    ctx = [lookup(E, i) for i in (0, 1, 2)]
    e = concat(ctx)
    for n, v in zip(names, ctx):
        print(f"    {n:>4s} -> {v}")
    print(f"    concat -> {e}")
    print(f"    length {len(ctx[0])} x 3 = {len(e)}   <- this is the input layer e")


def experiment_2(E, W, b, U, words, w2i, examples):
    print(); print(LINE)
    print("EXPERIMENT 2  --  the forward pass, before any training")
    print(LINE)
    V = len(words)
    ctx = [w2i[w] for w in ["sure", "that", "the"]]
    e, h, z, yhat = forward(E, W, b, U, ctx)
    print(f"  vocabulary |V| = {V}    d = {D}    N = {N}    d_h = {DH}\n")
    print(f"    context    : {' '.join(words[i] for i in ctx)}")
    print(f"    e          : {len(e)} numbers   ({N} x {D})")
    print(f"    h          : {len(h)} numbers")
    print(f"    z          : {len(z)} numbers   (one score per vocabulary word)")
    print(f"    yhat       : {len(yhat)} numbers, summing to {sum(yhat):.6f}")
    print(f"\n  The softmax output is a genuine probability distribution over")
    print(f"  the WHOLE vocabulary. Untrained, it is nearly uniform:\n")
    for w, p in top_k(yhat, words, 5):
        print(f"      {w:<12s} {p:.4f}")
    print(f"      (uniform would be 1/{V} = {1/V:.4f})")
    print(f"\n  perplexity before training: {perplexity(E,W,b,U,examples):.1f}")
    print(f"  which is about |V| = {V} - the model is choosing at random.")

    tot = D*V + DH*N*D + DH + V*DH
    print(f"\n  parameters in THIS model:")
    print(f"    E  {D:>3} x {V:<4}        = {D*V:>8,}")
    print(f"    W  {DH:>3} x {N*D:<4}        = {DH*N*D:>8,}")
    print(f"    b  {DH:>3}                = {DH:>8,}")
    print(f"    U  {V:>3} x {DH:<4}        = {V*DH:>8,}")
    print(f"    {'total':<22}  {tot:>8,}")
    print(f"\n  a trigram COUNT TABLE over the same vocabulary would need")
    print(f"    |V|^3 = {V}^3 = {V**3:,} cells, i.e. {V**3/tot:.1f}x as many.")
    print(f"\n  At this toy size that barely matters. The point is how the two")
    print(f"  scale. Take a realistic |V| = 10,000, d = 300, d_h = 200:")
    bigV, bigd, bigdh = 10000, 300, 200
    big = bigd*bigV + bigdh*N*bigd + bigdh + bigV*bigdh
    print(f"    neural model   : {big:,} parameters")
    print(f"    trigram table  : {bigV**3:,} cells      ({bigV**3/big:,.0f} : 1)")
    print(f"    4-gram table   : {bigV**4:,} cells  ({bigV**4/big:.2e} : 1)")
    print(f"\n  Compare like with like. A TRIGRAM table sees two words -- one")
    print(f"  FEWER than this model -- and is already 193,000x bigger. The true")
    print(f"  equivalent of an N=3 neural model is a 4-GRAM table, and that is")
    print(f"  nearly two billion times bigger.")
    print(f"\n  Add one word to the window and the count table multiplies by")
    print(f"  |V| again; the neural model only widens W by d columns. The")
    print(f"  parameter count grows LINEARLY with the window, not")
    print(f"  exponentially - that is the first of the two wins.")


def experiment_3(E, W, b, U, words, w2i, examples):
    print(); print(LINE)
    print("EXPERIMENT 3  --  train it")
    print(LINE)
    print(f"  {len(examples)} training examples, drawn free from {len(CORPUS)} sentences.")
    print("  The label is just the next word, so no human annotated anything.")
    print("  That is SELF-SUPERVISION - the same trick word2vec used in N3.\n")
    rnd = random.Random(111)
    print(f"    {'epoch':>6}{'mean loss':>13}{'perplexity':>14}")
    for ep in range(321):
        if ep % 64 == 0:
            print(f"    {ep:>6}{sum(-math.log(max(forward(E,W,b,U,c)[3][t],1e-12)) for c,t in examples)/len(examples):>13.4f}"
                  f"{perplexity(E,W,b,U,examples):>14.2f}")
        order = examples[:]
        rnd.shuffle(order)
        for ctx, tgt in order:
            backward(E, W, b, U, ctx, tgt, lr=0.2)
    pp = perplexity(E, W, b, U, examples)
    print(f"\n  Perplexity fell from about {len(words)} (the vocabulary size) to {pp:.2f}.")
    print("  Unit N4's reading applies unchanged: perplexity is the weighted")
    print(f"  average branching factor, so the model went from choosing at")
    print(f"  random among {len(words)} words to being almost certain at each step.")
    print("\n  Some predictions:\n")
    for ctx_words in [["make","sure","that"], ["sure","that","the"], ["the","cat"]]:
        if len(ctx_words) < N:
            ctx_words = ["<s>"]*(N-len(ctx_words)) + ctx_words
        ctx = [w2i[w] for w in ctx_words]
        _,_,_,yhat = forward(E, W, b, U, ctx)
        preds = ", ".join(f"{w} {p:.2f}" for w,p in top_k(yhat, words, 3))
        print(f"    {' '.join(ctx_words):<24} -> {preds}")


def experiment_4(E, W, b, U, words, w2i):
    print(); print(LINE)
    print("EXPERIMENT 4  --  cat, dog, and the claim this unit rests on")
    print(LINE)
    print("  The training corpus contains, several times over:")
    print("      'the CAT gets FED'")
    print("  and it never once contains:")
    print("      'dog gets fed'\n")
    print("  Check that, honestly, in the corpus itself:")
    n_cat = sum(1 for l in CORPUS if "cat gets fed" in l)
    n_dog = sum(1 for l in CORPUS if "dog gets fed" in l)
    print(f"      occurrences of 'cat gets fed' : {n_cat}")
    print(f"      occurrences of 'dog gets fed' : {n_dog}\n")

    # ---- the count-based model ----
    print("  FIRST, a count-based trigram model asked for P(w | dog gets):\n")
    counts = {}
    for line in CORPUS:
        toks = ["<s>"]*N + line.split()
        for t in range(N, len(toks)):
            counts.setdefault(tuple(toks[t-2:t]), {}).setdefault(toks[t], 0)
            counts[tuple(toks[t-2:t])][toks[t]] += 1
    for ctx in [("cat","gets"), ("dog","gets")]:
        row = counts.get(ctx, {})
        tot = sum(row.values())
        print(f"    context {ctx[0]+' '+ctx[1]:<12} C = {tot}")
        if not row:
            print(f"        this context was NEVER SEEN - the table has no row for it")
        for w in sorted(row, key=lambda x:-row[x]):
            print(f"        P({w} | {ctx[0]} {ctx[1]}) = {row[w]}/{tot} = {row[w]/tot:.3f}")
        pfed = row.get("fed", 0) / tot if tot else 0.0
        if not row or "fed" not in row:
            print(f"        => P(fed | {ctx[0]} gets) = {pfed:.3f}   <-- ZERO\n")
        else:
            print()
    print("  The count model has learned NOTHING about dogs from the cat")
    print("  sentences. To it, 'cat' and 'dog' are unrelated symbols - two")
    print("  different table keys, and evidence cannot cross between keys.\n")

    # ---- the neural model ----
    print("  NOW your neural model, same question:\n")
    for w1 in ("cat", "dog"):
        ctx = [w2i[x] for x in ("the", w1, "gets")]
        _,_,_,yhat = forward(E, W, b, U, ctx)
        preds = ", ".join(f"{w} {p:.3f}" for w,p in top_k(yhat, words, 4))
        print(f"    the {w1} gets ___  ->  {preds}")
    ctx_dog = [w2i[x] for x in ("the","dog","gets")]
    _,_,_,yd = forward(E, W, b, U, ctx_dog)
    p_fed_dog = yd[w2i["fed"]]
    rank = sorted(range(len(yd)), key=lambda i:-yd[i]).index(w2i["fed"]) + 1
    print(f"\n    P(fed | the dog gets) = {p_fed_dog:.4f}   (rank {rank} of {len(words)})")
    print(f"    the count model gave  = 0.0000   (rank: unrankable, it is zero)")

    # ---- why ----
    def cos(a, b):
        da = math.sqrt(sum(v*v for v in a)); db = math.sqrt(sum(v*v for v in b))
        return sum(x*y for x, y in zip(a, b))/(da*db + 1e-12)
    vcat, vdog = lookup(E, w2i["cat"]), lookup(E, w2i["dog"])
    print("\n  WHY. Look at what training did to the embeddings:\n")
    sims = sorted(((cos(vcat, lookup(E, w2i[w])), w) for w in words if w != "cat"),
                  reverse=True)[:4]
    allsim = sorted(((cos(vcat, lookup(E, w2i[w])), w) for w in words if w != "cat"),
                    reverse=True)
    sims = allsim[:5]
    dog_rank = [w for _, w in allsim].index("dog") + 1
    print(f"    nearest neighbours of 'cat' by cosine:")
    for s, w in sims:
        print(f"        {w:<12s} {s:+.3f}{'   <-- dog' if w=='dog' else ''}")
    print(f"        ...")
    print(f"        {allsim[-1][1]:<12s} {allsim[-1][0]:+.3f}   <-- furthest word")
    print(f"\n    dog is rank {dog_rank} of {len(allsim)} by closeness to cat.")
    print("\n  READ THAT LIST HONESTLY. dog need not be cat's single nearest")
    print("  neighbour. In a 22-sentence corpus almost everything co-occurs")
    print("  with almost everything. What matters is that cat and dog ended up")
    print("  on the SAME SIDE of the space, well away from the furthest word --")
    print("  enough for the swap to leave the prediction intact.")
    c = cos(vcat, vdog)
    print(f"\n    cos(cat, dog) = {c:+.3f}")
    print("\n  Nobody told the model that cats and dogs are alike. It placed")
    print("  them together because they KEEP THE SAME COMPANY - look back at")
    print("  the corpus and you will see 'the ___ is hungry', 'my ___ sleeps")
    print("  in the garden', 'i like my ___' all appearing for BOTH. That is")
    print("  N3's distributional hypothesis, still doing the work.")
    print(f"\n  Be honest about the size of the effect: {c:+.2f} is a long way")
    print("  from the near-1.0 cosines real embeddings reach, because this")
    print("  corpus has a couple of dozen sentences rather than a billion")
    print("  words. The DIRECTION is what matters, and it is enough here.")
    print("\n  And because 'dog' sits where 'cat' sits, substituting it barely")
    print("  moves the input vector e, so h barely moves, so the output")
    print("  distribution barely moves - and 'fed' survives in it.")
    print("\n  THE EXAMINABLE SENTENCE:")
    print("  Neural LMs represent words in the prior context by their")
    print("  EMBEDDINGS rather than by their word IDENTITY, and that is what")
    print("  lets them generalise to unseen data.")
    print("\n  One caution worth keeping. The neural model did not win by")
    print("  seeing more context - it used a 3-word window, exactly like a")
    print("  4-gram. It won by generalising ACROSS SIMILAR WORDS inside that")
    print("  window. Saying 'neural LMs are better because they see more")
    print("  context' describes Transformers, not this model.")


def self_check(E, W, b, U, words, w2i):
    print(); print(LINE); print("SELF-CHECK"); print(LINE)
    ok = []
    def chk(name, got, want, tol=1e-6):
        good = (abs(got-want) < tol) if isinstance(want, float) else (got == want)
        ok.append(good)
        print(f"  [{'PASS' if good else 'FAIL'}]  {name}")
        if not good:
            print(f"          got {got!r}, want {want!r}")

    chk("one_hot(1,3) is [0,1,0]", one_hot(1,3), [0.0,1.0,0.0])
    Et = [[0.1,0.9,0.4],[0.8,0.2,0.3],[0.5,0.5,0.9],[0.2,0.7,0.1]]
    chk("lookup selects a column", lookup(Et,1), [0.9,0.2,0.5,0.7])
    chk("matvec_onehot agrees with lookup",
        matvec_onehot(Et, one_hot(1,3)), lookup(Et,1))
    chk("concat joins end to end", concat([[1,2],[3],[4,5]]), [1,2,3,4,5])
    sm = softmax([0.6,1.1,-1.5,1.2,3.2,-1.1])
    chk("softmax sums to 1", sum(sm), 1.0)
    chk("softmax matches N5's worked value", round(sm[4],3), 0.738)
    chk("softmax survives huge inputs (no overflow)", sum(softmax([1000.0,1001.0])), 1.0)
    ctx = [w2i[x] for x in ("the","cat","gets")]
    e,h,z,yhat = forward(E,W,b,U,ctx)
    chk("e has N*d entries", len(e), N*D)
    chk("h has d_h entries", len(h), DH)
    chk("output covers the whole vocabulary", len(yhat), len(words))
    chk("output is a distribution", sum(yhat), 1.0, tol=1e-9)
    chk("trained model predicts 'fed' after 'the cat gets'",
        top_k(yhat, words, 1)[0][0], "fed")
    ctxd = [w2i[x] for x in ("the","dog","gets")]
    _,_,_,yd = forward(E,W,b,U,ctxd)
    chk("'fed' has real probability after 'the dog gets', though never seen",
        yd[w2i["fed"]] > 0.01, True)
    n = sum(ok)
    print(f"\n  {n} / {len(ok)} passed.")
    if n == len(ok):
        print("  You built a neural language model, and it generalises.")
    return n == len(ok)


if __name__ == "__main__":
    print("=" * 68)
    print("  NLP N6 -- Neural Language Models")
    print("=" * 68)
    experiment_1()
    words, w2i = build_vocab(CORPUS + ["<s>"])
    examples = make_examples(CORPUS, w2i)
    E, W, b, U = init(len(words))
    experiment_2(E, W, b, U, words, w2i, examples)
    experiment_3(E, W, b, U, words, w2i, examples)
    experiment_4(E, W, b, U, words, w2i)
    print()
    self_check(E, W, b, U, words, w2i)
