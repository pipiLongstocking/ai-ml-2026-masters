"""M27 lab -- text classification with naive Bayes, and the logistic connection.

Fill in the three TODOs, then run. Each step prints what it found and says
what it means. solution.py has the answers if you get stuck.

Run:  python3 solution.py
"""
import numpy as np, warnings
from collections import Counter
warnings.filterwarnings("ignore")

TRAIN1 = [("a great game", "S"), ("the election was over", "N"),
          ("very clean match", "S"), ("a clean but forgettable game", "S"),
          ("it was a close election", "N")]
TEST1 = "a very close game".split()

TRAIN2 = [("chinese beijing chinese", "c"), ("chinese chinese shanghai", "c"),
          ("chinese macao", "c"), ("tokyo japan chinese", "n")]
TEST2 = "chinese chinese chinese tokyo japan".split()


def fit(train):
    """Collect everything a multinomial naive Bayes model needs."""
    classes = sorted({t for _, t in train})
    docs = {k: [d for d, t in train if t == k] for k in classes}
    tokens = {k: [w for d in docs[k] for w in d.split()] for k in classes}
    return {"classes": classes, "docs": docs, "tokens": tokens,
            "counts": {k: Counter(tokens[k]) for k in classes},
            "vocab": sorted({w for d, _ in train for w in d.split()}),
            "prior": {k: len(docs[k]) / len(train) for k in classes}}


# ---------------------------------------------------------------- TODO 1
def p_word(model, w, k, alpha=1.0):
    """P(word | class) with add-alpha smoothing.

        (count of w in class k + alpha) / (tokens in class k + alpha * |V|)

    Note the denominator counts TOKENS, and |V| counts DISTINCT words.
    """
    # Return (count of w in class k + alpha)
    #        / (number of TOKENS in class k + alpha * size of the vocabulary)
    #
    # model["counts"][k][w]  -- how many times w appears in class k
    # model["tokens"][k]     -- the list of all word tokens in class k
    # model["vocab"]         -- the sorted list of distinct words
    raise NotImplementedError("TODO 1: add-alpha smoothing")


# ---------------------------------------------------------------- TODO 2
def score_multinomial(model, test, k, alpha=1.0):
    """Unnormalised P(class | document): the prior times one factor per
    word POSITION, so a word appearing three times contributes three times."""
    # Start from model["prior"][k] and multiply in p_word(...) once for
    # EVERY WORD POSITION in `test` -- a word appearing three times
    # contributes its factor three times. That is the whole multinomial idea.
    raise NotImplementedError("TODO 2: the multinomial score")


# ---------------------------------------------------------------- TODO 3
def score_bernoulli(model, test, k, alpha=1.0):
    """The OTHER naive Bayes for text: each vocabulary word is a yes/no
    feature. Repeats do not count, and ABSENT words are scored too."""
    # The other naive Bayes for text. Each vocabulary word is a yes/no
    # feature, so:
    #   - count DOCUMENTS containing w, not occurrences of w
    #   - smoothing denominator is (number of docs in class + 2*alpha)
    #   - loop over the WHOLE vocabulary, not just the test words:
    #     multiply by pw if w is in the test document, by (1 - pw) if not
    raise NotImplementedError("TODO 3: the Bernoulli score")


def norm(a, b):
    return a / (a + b) if (a + b) > 0 else float("nan")


def main():
    m1 = fit(TRAIN1)

    print("=" * 70)
    print("STEP 1  the counts behind example 1")
    print("=" * 70)
    for k, name in (("S", "Sports"), ("N", "Not Sports")):
        print("  %-11s %d documents, %2d tokens, prior %.1f"
              % (name, len(m1["docs"][k]), len(m1["tokens"][k]), m1["prior"][k]))
    print("  vocabulary |V| = %d" % len(m1["vocab"]))
    print("    %s" % ", ".join(m1["vocab"]))
    print()
    print("  11 and 9 are the slide's denominators; 14 is its '+14'.")
    print("  TOKENS for the denominator, DISTINCT WORDS for |V|. Different numbers.")
    assert len(m1["tokens"]["S"]) == 11 and len(m1["tokens"]["N"]) == 9
    assert len(m1["vocab"]) == 14

    print()
    print("=" * 70)
    print("STEP 2  try it with no smoothing at all")
    print("=" * 70)
    print("  %-8s %-9s %-9s %-9s %-9s" % ("class", "a", "very", "close", "game"))
    for k in "SN":
        print("  %-8s %-9s %-9s %-9s %-9s"
              % (k, *["%d/%d" % (m1["counts"][k][w], len(m1["tokens"][k]))
                      for w in TEST1]))
    s0, n0 = score_multinomial(m1, TEST1, "S", 0), score_multinomial(m1, TEST1, "N", 0)
    print()
    print("  P(Sports)     = %g" % s0)
    print("  P(Not Sports) = %g" % n0)
    print()
    print("  BOTH are exactly zero. 'close' never appears in a Sports sentence,")
    print("  and 'very' and 'game' never appear in a Not-Sports one. One missing")
    print("  word vetoes an entire class however well every other word fits --")
    print("  and here each class has a veto, so there is nothing to compare.")
    print("  The classifier is not biased. It is undefined.")
    assert s0 == 0.0 and n0 == 0.0

    print()
    print("=" * 70)
    print("STEP 3  Laplace smoothing, and the slide's two numbers")
    print("=" * 70)
    s1, n1 = score_multinomial(m1, TEST1, "S"), score_multinomial(m1, TEST1, "N")
    print("  denominators now  Sports 11+14 = %d    Not Sports 9+14 = %d"
          % (11 + 14, 9 + 14))
    print()
    print("  %-14s %14s %14s" % ("", "ours", "the slide"))
    print("  %-14s %14.10f %14.8f" % ("P(Sports)", s1, 0.00002765))
    print("  %-14s %14.10f %14.8f" % ("P(Not Sports)", n1, 0.00002396))
    print()
    print("  Our Sports figure matches the slide exactly.")
    print("  Our Not-Sports figure is %.1fx SMALLER than the slide's."
          % (0.00002396 / n1))
    print("  We could not reproduce 0.00002396 under any reading we tried.")
    print()
    print("  The verdict is the same either way -- Sports wins. The CONFIDENCE")
    print("  is not:")
    print("    ratio           ours %.2f    slide %.2f"
          % (s1 / n1, 0.00002765 / 0.00002396))
    print("    P(Sports | X)   ours %.4f  slide %.4f"
          % (norm(s1, n1), norm(0.00002765, 0.00002396)))
    print("  The slide's numbers make a fairly confident call look like a toss-up.")
    assert abs(s1 - 0.00002765) < 5e-9

    print()
    print("=" * 70)
    print("STEP 4  smoothing is a choice, not a formality")
    print("=" * 70)
    print("  %-10s %16s" % ("alpha", "P(Sports | X)"))
    for a in (0.01, 0.1, 0.5, 1.0, 2.0, 5.0, 20.0):
        s, n = score_multinomial(m1, TEST1, "S", a), score_multinomial(m1, TEST1, "N", a)
        print("  %-10g %16.4f" % (a, norm(s, n)))
    print()
    print("  From 0.996 down to 0.627. Heavy smoothing washes out the evidence")
    print("  from the words and drags the answer back toward the prior, 3/5 = 0.6.")
    print("  Adding 1 is conventional -- but you are choosing a point on that curve.")

    print()
    print("=" * 70)
    print("STEP 5  example 2: the prior and the repeats BOTH matter")
    print("=" * 70)
    m2 = fit(TRAIN2)
    print("  |V| = %d, tokens: China %d, not-China %d"
          % (len(m2["vocab"]), len(m2["tokens"]["c"]), len(m2["tokens"]["n"])))
    m2["prior"] = {"c": 3 / 4, "n": 1 / 4}
    for w in ("chinese", "tokyo"):
        print("  P(%-8s| China) = %.6f    P(%-8s| not) = %.6f"
              % (w, p_word(m2, w, "c"), w, p_word(m2, w, "n")))
    c, n = score_multinomial(m2, TEST2, "c"), score_multinomial(m2, TEST2, "n")
    print()
    print("  P(China | d5)     = %.6f    the slide rounds to 0.0003" % c)
    print("  P(not China | d5) = %.6f    the slide rounds to 0.0001" % n)
    print("  -> %s, ratio %.2f, P(China) = %.4f"
          % ("CHINA" if c > n else "NOT CHINA", c / n, norm(c, n)))
    print()
    rc = p_word(m2, "chinese", "c") / p_word(m2, "chinese", "n")
    rt = p_word(m2, "tokyo", "c") / p_word(m2, "tokyo", "n")
    prior_r = m2["prior"]["c"] / m2["prior"]["n"]
    words_r = rc ** 3 * rt ** 2
    print("  Why it won is NOT the obvious reason. Split the odds:")
    print("    prior                  %.4f" % prior_r)
    print("    'Chinese' x3           %.4f" % rc ** 3)
    print("    'Tokyo' and 'Japan'    %.4f" % rt ** 2)
    print("    words together         %.4f   <-- BELOW ONE" % words_r)
    print("    all together           %.4f" % (prior_r * words_r))
    print()
    print("  On the words alone this looks like a NOT-China document: the")
    print("  penalty from Tokyo and Japan outweighs even three helpings of")
    print("  'Chinese'. What carries the decision is the PRIOR -- three of the")
    print("  four training documents are about China.")
    print()
    print("  Neither ingredient is enough alone:")
    print("    equal prior instead of 3:1  -> odds %.4f  -> NOT China" % words_r)
    for k in (1, 2, 3):
        r = prior_r * rc ** k * rt ** 2
        print("    'Chinese' counted %d time%s  -> odds %.4f  -> %s"
              % (k, " " if k == 1 else "s", r, "China" if r > 1 else "NOT China"))
    print("  The repeat count is what makes the prior ENOUGH.")
    assert abs(c - 0.0003) < 5e-5
    assert words_r < 1 < prior_r * words_r

    print()
    print("=" * 70)
    print("STEP 6  the same data, the other naive Bayes")
    print("=" * 70)
    bc, bn = score_bernoulli(m2, TEST2, "c"), score_bernoulli(m2, TEST2, "n")
    print("  Bernoulli:   P(China) = %.6f   P(not China) = %.6f" % (bc, bn))
    print("  -> %s" % ("CHINA" if bc > bn else "NOT CHINA"))
    print()
    print("  multinomial says %s; Bernoulli says %s."
          % ("China" if c > n else "not China", "China" if bc > bn else "not China"))
    if (c > n) != (bc > bn):
        print("  *** THEY DISAGREE ON A FOUR-DOCUMENT EXAMPLE ***")
    print()
    absent = [w for w in m2["vocab"] if w not in set(TEST2)]
    print("  Why: Bernoulli counts 'chinese' ONCE however often it occurs, and")
    print("  it also scores the ABSENT words %s." % ", ".join(absent))
    print("  Each of those is common in China documents, so each contributes a")
    print("  (1-p) penalty to China and almost none to not-China. Three absences")
    print("  outvote one presence.")
    print()
    print("  Neither is broken. They encode different stories about how a document")
    print("  is made. 'Naive Bayes' alone does not name a classifier.")

    print()
    print("=" * 70)
    print("STEP 7  Gaussian naive Bayes IS a logistic model")
    print("=" * 70)
    rng = np.random.default_rng(0)
    nn, d = 4000, 4
    mu1 = np.array([1.2, -0.8, 0.5, 1.0]); sd = np.array([1., 1.5, 0.8, 1.2])
    y = rng.integers(0, 2, nn)
    X = np.where(y[:, None] == 1, mu1, 0.0) + rng.normal(0, 1, (nn, d)) * sd

    pi = float((y == 1).mean())
    mus = [X[y == k].mean(0) for k in (0, 1)]
    var = np.average([X[y == k].var(0) for k in (0, 1)], axis=0,
                     weights=[(y == 0).sum(), (y == 1).sum()])

    def gnb_posterior(X):
        lp = []
        for k in (0, 1):
            v = np.log(pi if k else 1 - pi)
            v = v - 0.5 * (((X - mus[k]) ** 2) / var + np.log(2 * np.pi * var)).sum(1)
            lp.append(v)
        L = np.array(lp).T; L = L - L.max(1, keepdims=True)
        e = np.exp(L); return e[:, 1] / e.sum(1)

    theta = (mus[0] - mus[1]) / var
    theta0 = np.log((1 - pi) / pi) + ((mus[1] ** 2 - mus[0] ** 2) / (2 * var)).sum()
    closed = 1.0 / (1.0 + np.exp(theta0 + X @ theta))
    gap = np.abs(closed - gnb_posterior(X)).max()
    print("  theta_i = (mu_i0 - mu_i1) / sigma_i^2")
    print("  theta_0 = ln((1-pi)/pi) + sum_i (mu_i1^2 - mu_i0^2) / (2 sigma_i^2)")
    print()
    print("  largest gap between the closed form and the GNB posterior,")
    print("  over %d points: %.2e" % (nn, gap))
    print("  -> an IDENTITY, not an approximation.")
    assert gap < 1e-10

    from sklearn.linear_model import LogisticRegression
    lr = LogisticRegression(C=1e6, max_iter=5000).fit(X, y)
    print()
    print("  %-34s %s" % ("GNB-implied weights:", np.round(-theta, 4)))
    print("  %-34s %s" % ("logistic regression's weights:", np.round(lr.coef_[0], 4)))
    print("  mean |difference| = %.4f" % np.abs(-theta - lr.coef_[0]).mean())
    print()
    print("  Same family of boundaries; each picks a different member. GNB computes")
    print("  its weights from estimated means and variances; logistic regression")
    print("  ignores all that and tunes the weights to fit the labels.")
    print()
    print("  (Sign: the lecture writes 1/(1+exp(th0 + sum th_i x_i)), the usual")
    print("  form is 1/(1+exp(-beta.x)). They agree with beta = -theta.)")

    print()
    print("=" * 70)
    print("STEP 8  so which one wins?")
    print("=" * 70)

    class SharedVarGNB:
        def fit(self, X, y):
            self.pi = float((y == 1).mean())
            self.m = [X[y == k].mean(0) for k in (0, 1)]
            self.v = np.maximum(np.average([X[y == k].var(0) for k in (0, 1)], axis=0,
                                weights=[(y == 0).sum(), (y == 1).sum()]), 1e-9)
            return self
        def predict(self, X):
            lp = []
            for k in (0, 1):
                v = np.log(max(self.pi, 1e-12) if k else max(1 - self.pi, 1e-12))
                v = v - 0.5 * (((X - self.m[k]) ** 2) / self.v
                               + np.log(2 * np.pi * self.v)).sum(1)
                lp.append(v)
            return np.array(lp).T.argmax(1)

    def race(rho, label):
        D = 20
        mu = np.r_[np.full(8, 0.9), np.zeros(D - 8)]
        sdv = np.linspace(0.8, 1.6, D)
        print("\n  %s" % label)
        print("  %-7s %10s %10s %20s" % ("n", "GNB", "LogReg", "paired difference"))
        for ntr in (10, 40, 160, 1500):
            ds = []; A = []; B = []
            for s in range(25):
                r = np.random.default_rng(7000 + s * 53 + int(rho * 1000))
                N = ntr + 3000
                yy = r.integers(0, 2, N)
                if rho > 0:
                    z = r.normal(0, 1, (N, 1)); e = r.normal(0, 1, (N, D))
                    XX = np.where(yy[:, None] == 1, mu, 0.0) + np.sqrt(rho) * z \
                         + np.sqrt(1 - rho) * e
                else:
                    XX = np.where(yy[:, None] == 1, mu, 0.0) + r.normal(0, 1, (N, D)) * sdv
                Xtr, ytr, Xte, yte = XX[:ntr], yy[:ntr], XX[ntr:], yy[ntr:]
                if len(set(ytr)) < 2:
                    continue
                a = float((SharedVarGNB().fit(Xtr, ytr).predict(Xte) == yte).mean())
                b = float(LogisticRegression(max_iter=5000).fit(Xtr, ytr).score(Xte, yte))
                A.append(a); B.append(b); ds.append(a - b)
            ds = np.array(ds); se = ds.std(ddof=1) / np.sqrt(len(ds))
            tag = "GNB" if ds.mean() > 2 * se else ("LogReg" if -ds.mean() > 2 * se else "tie")
            print("  %-7d %10.4f %10.4f   %+.4f +/- %.4f  %s"
                  % (ntr, np.mean(A), np.mean(B), ds.mean(), 2 * se, tag))

    race(0.0, "independence HOLDS (exactly what naive Bayes believes):")
    print("    Naive Bayes ahead everywhere, and its lead DECAYS as data arrives.")
    print("    A true assumption is free information: it needs fewer examples to")
    print("    pin down a few means and variances than logistic regression needs")
    print("    to find the same boundary from labels alone.")
    race(0.9, "independence FAILS (rho = 0.9, strongly correlated features):")
    print("    Logistic regression reaches 99.9%. Naive Bayes stalls near 68% and")
    print("    gets NO BETTER with more data -- at n=1500 it is no further ahead")
    print("    than at n=40. It is not short of data; it is confidently fitting")
    print("    the wrong model. No amount of data repairs a false assumption.")

    print()
    print("=" * 70)
    print("  Done. Same family of boundaries, two ways of choosing inside it --")
    print("  and which one wins depends entirely on whether the story is true.")
    print("=" * 70)


if __name__ == "__main__":
    main()
