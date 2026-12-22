"""N7 lab -- SOLUTIONS. Try lab.py first."""
import math, itertools
from collections import defaultdict

def count_matrices(corpus, start="*", stop="STOP"):
    """corpus: list of (sentence, tagstring). Returns (trans, emit, tagcount).

    trans[a][b] = C(a then b);  emit[t][w] = C(t emits w);  tagcount[a] = C(a as predecessor)
    """
    trans = defaultdict(lambda: defaultdict(int))
    emit = defaultdict(lambda: defaultdict(int))
    tagcount = defaultdict(int)
    for sent, tagstr in corpus:
        words, tags = sent.split(), tagstr.split()
        prev = start
        for w, t in zip(words, tags):
            trans[prev][t] += 1
            tagcount[prev] += 1
            if t != stop:
                emit[t][w] += 1
            prev = t
    return trans, emit, tagcount

def p_trans(trans, tagcount, a, b):
    return trans[a][b] / tagcount[a] if tagcount[a] else 0.0

def p_emit(emit, t, w):
    tot = sum(emit[t].values())
    return emit[t][w] / tot if tot else 0.0

def score_path(tags, obs, T, E, start="<S>"):
    """Product of transition x emission along one path -- Equation (hmm)."""
    p = 1.0
    prev = start
    for t, o in zip(tags, obs):
        p *= T[prev][t] * E[t][o]
        prev = t
    return p

def viterbi(obs, tags, T, E, start="<S>", stop=None):
    """Returns (best_path, best_prob, V, BP).

    V[j][t]  = score of the best path that ends in tag t at position j
    BP[j][t] = the tag at j-1 that this best path came from
    """
    n = len(obs)
    V = [dict() for _ in range(n)]
    BP = [dict() for _ in range(n)]
    for t in tags:                                   # initialise column 1
        V[0][t] = T[start].get(t, 0.0) * E[t].get(obs[0], 0.0)
        BP[0][t] = None
    for j in range(1, n):                            # fill columns 2..n
        for t in tags:
            best, arg = -1.0, None
            for p in tags:
                v = V[j-1][p] * T[p].get(t, 0.0) * E[t].get(obs[j], 0.0)
                if v > best:
                    best, arg = v, p
            V[j][t], BP[j][t] = best, arg
    if stop:                                         # optional STOP transition
        last = max(tags, key=lambda t: V[n-1][t] * T[t].get(stop, 0.0))
        prob = V[n-1][last] * T[last].get(stop, 0.0)
    else:
        last = max(tags, key=lambda t: V[n-1][t])
        prob = V[n-1][last]
    path = [last]                                    # backtrace
    for j in range(n-1, 0, -1):
        path.append(BP[j][path[-1]])
    return path[::-1], prob, V, BP

def brute_force(obs, tags, T, E, start="<S>", stop=None):
    """Score every possible tagging. Only for tiny examples -- that is the point."""
    best, arg = -1.0, None
    for cand in itertools.product(tags, repeat=len(obs)):
        p = score_path(cand, obs, T, E, start)
        if stop:
            p *= T[cand[-1]].get(stop, 0.0)
        if p > best:
            best, arg = p, list(cand)
    return arg, best

def greedy(obs, tags, T, E, start="<S>"):
    """Decide each word on the spot, never revisit. Returns (path, prob)."""
    path, prev = [], start
    for o in obs:
        t = max(tags, key=lambda x: T[prev].get(x, 0.0) * E[x].get(o, 0.0))
        path.append(t)
        prev = t
    return path, score_path(path, obs, T, E, start)
