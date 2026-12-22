"""DRL D3 - reference solutions."""
import math, random


def incremental(Q, n, R):
    """One sample-average update. n counts THIS reward (1-based)."""
    return Q + (R - Q) / n


def constant_step(Q, alpha, R):
    """One constant-step-size update."""
    return Q + alpha * (R - Q)


def recency_weights(alpha, n):
    """(weight_on_Q1, [weights on R_1..R_n]) for a constant step size.

    Q_{n+1} = (1-a)^n Q1 + sum_i a(1-a)^(n-i) R_i
    """
    w0 = (1 - alpha) ** n
    ws = [alpha * (1 - alpha) ** (n - i) for i in range(1, n + 1)]
    return w0, ws


def track(rewards, alpha):
    """Return (constant-alpha trace, sample-average trace) over `rewards`."""
    qa, qn = 0.0, 0.0
    A, N = [], []
    for i, r in enumerate(rewards, 1):
        qa = constant_step(qa, alpha, r)
        qn = incremental(qn, i, r)
        A.append(qa)
        N.append(qn)
    return A, N


def ucb_scores(Q, N, t, c):
    """UCB score for each arm. An unpulled arm scores +inf (selected first)."""
    return [float("inf") if n == 0 else q + c * math.sqrt(math.log(t) / n)
            for q, n in zip(Q, N)]


def softmax(H):
    m = max(H)
    e = [math.exp(h - m) for h in H]
    s = sum(e)
    return [x / s for x in e]


def gradient_update(H, pi, A, R, Rbar, alpha):
    """Gradient-bandit preference update. Returns the list of DELTAS."""
    d = R - Rbar
    return [alpha * d * (1 - pi[i]) if i == A else -alpha * d * pi[i]
            for i in range(len(H))]


def testbed(method, runs=400, steps=1000, seed=7, k=10,
            eps=0.0, q0=0.0, alpha=None, c=None):
    """10-armed testbed. method in {'eps','optimistic','ucb'}.

    Returns (avg_reward_per_step, pct_optimal_per_step).
    """
    rng = random.Random(seed)
    R = [0.0] * steps
    O = [0.0] * steps
    for _ in range(runs):
        qs = [rng.gauss(0, 1) for _ in range(k)]
        best = qs.index(max(qs))
        Q = [q0] * k
        N = [0] * k
        for t in range(steps):
            if method == "ucb":
                un = [i for i in range(k) if N[i] == 0]
                if un:
                    a = un[0]
                else:
                    sc = ucb_scores(Q, N, t + 1, c)
                    mx = max(sc)
                    a = rng.choice([i for i in range(k) if sc[i] == mx])
            elif eps > 0 and rng.random() < eps:
                a = rng.randrange(k)
            else:
                mx = max(Q)
                a = rng.choice([i for i in range(k) if Q[i] == mx])
            r = rng.gauss(qs[a], 1)
            N[a] += 1
            Q[a] += (alpha if alpha else 1 / N[a]) * (r - Q[a])
            R[t] += r
            if a == best:
                O[t] += 1.0
    return [x / runs for x in R], [x / runs * 100 for x in O]


def optimistic_trace(q0, qs, steps=30, alpha=0.1, seed=3):
    """Pure greedy from an initial q0. Returns (picks, final Q)."""
    rng = random.Random(seed)
    k = len(qs)
    Q = [q0] * k
    picks = []
    for _ in range(steps):
        mx = max(Q)
        a = rng.choice([i for i in range(k) if Q[i] == mx])
        r = rng.gauss(qs[a], 1)
        Q[a] += alpha * (r - Q[a])
        picks.append(a)
    return picks, Q
