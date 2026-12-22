"""DRL D2 - reference solutions."""
import math, random


def sample_average(rewards):
    """Q(a) from a list of observed rewards. Unseen action -> 0.0."""
    return sum(rewards) / len(rewards) if rewards else 0.0


def greedy_set(Q):
    """Indices of every action tied for the highest estimate."""
    mx = max(Q)
    return [i for i, q in enumerate(Q) if q == mx]


def eps_greedy_probs(Q, eps):
    """Selection probability of every action under epsilon-greedy.

    The greedy mass 1-eps is split between tied greedy actions; every action
    also gets eps/k from the random branch.
    """
    k = len(Q)
    g = greedy_set(Q)
    p = [eps / k] * k
    for i in g:
        p[i] += (1 - eps) / len(g)
    return p


def incremental(Q, n, R):
    """One sample-average update: Q + (R - Q)/n, where n counts THIS reward."""
    return Q + (R - Q) / n


def definitely_explored(history, k, Q0=0.0):
    """Steps (1-based) on which a non-greedy action was taken.

    history: list of (action_index_1based, reward).
    """
    Q = [Q0] * k
    N = [0] * k
    out = []
    for t, (a, r) in enumerate(history, 1):
        if (a - 1) not in greedy_set(Q):
            out.append(t)
        i = a - 1
        N[i] += 1
        Q[i] += (r - Q[i]) / N[i]
    return out, Q


def run_testbed(eps, runs=2000, steps=1000, seed=1, k=10,
                q0=0.0, alpha=None):
    """The 10-armed testbed. Returns (avg_reward_per_step, pct_optimal_per_step)."""
    rng = random.Random(seed)
    R = [0.0] * steps
    OPT = [0.0] * steps
    for _ in range(runs):
        qs = [rng.gauss(0, 1) for _ in range(k)]
        best = qs.index(max(qs))
        Q = [q0] * k
        N = [0] * k
        for t in range(steps):
            if rng.random() < eps:
                a = rng.randrange(k)
            else:
                a = rng.choice(greedy_set(Q))      # random tie-breaking
            r = rng.gauss(qs[a], 1)
            N[a] += 1
            step = alpha if alpha else 1 / N[a]
            Q[a] += step * (r - Q[a])
            R[t] += r
            if a == best:
                OPT[t] += 1.0
    return [x / runs for x in R], [x / runs * 100 for x in OPT]


def two_arm_trial(eps, seed, steps=200, qs=(0.2, 1.8)):
    """One run of a two-armed bandit. Returns (pulls, Q, ended_on_better_arm)."""
    rng = random.Random(seed)
    Q = [0.0] * len(qs)
    N = [0] * len(qs)
    best = max(range(len(qs)), key=lambda i: qs[i])
    for _ in range(steps):
        if eps > 0 and rng.random() < eps:
            a = rng.randrange(len(qs))
        else:
            a = rng.choice(greedy_set(Q))
        r = rng.gauss(qs[a], 1)
        N[a] += 1
        Q[a] += (r - Q[a]) / N[a]
    return N, Q, N[best] > max(N[i] for i in range(len(qs)) if i != best)


def trap_rate(eps, trials=500, steps=200, qs=(0.2, 1.8)):
    """Fraction of runs that END UP mostly pulling the WORSE arm.

    Run this over many seeds rather than one: on any single seed greedy may
    simply get lucky, and a claim built on one seed is not a result.
    """
    bad = sum(0 if two_arm_trial(eps, sd, steps, qs)[2] else 1
              for sd in range(trials))
    return bad / trials
