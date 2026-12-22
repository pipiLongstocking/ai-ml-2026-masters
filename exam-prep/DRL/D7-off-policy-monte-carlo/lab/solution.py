"""Reference solutions for the D7 lab."""
from collections import defaultdict


def ratio(pi, b, decisions):
    """Trajectory importance ratio for a list of (state, action) decisions."""
    r = 1.0
    for s, a in decisions:
        r *= pi[s][a] / b[s][a]
    return r


def returns_backward(rewards, gamma):
    G, out = 0.0, [0.0] * len(rewards)
    for t in range(len(rewards) - 1, -1, -1):
        G = gamma * G + rewards[t]
        out[t] = G
    return out


def suffix_ratios(pi, b, episode):
    """rho[t] = product of pi/b over decisions t .. T-1."""
    n = len(episode)
    out = [1.0] * n
    r = 1.0
    for t in range(n - 1, -1, -1):
        s, a, _ = episode[t]
        r *= pi[s][a] / b[s][a]
        out[t] = r
    return out


def ois(samples):
    """samples: list of (rho, G).  Ordinary importance sampling."""
    if not samples:
        return 0.0
    return sum(r * g for r, g in samples) / len(samples)


def wis(samples):
    """Weighted importance sampling; 0 when the weights sum to 0."""
    den = sum(r for r, _ in samples)
    if den == 0.0:
        return 0.0
    return sum(r * g for r, g in samples) / den


def collect(pi, b, episodes, gamma, state, first_visit=True):
    """Gather (rho, G) samples for `state` across episodes."""
    out = []
    for ep in episodes:
        G = returns_backward([r for _, _, r in ep], gamma)
        rho = suffix_ratios(pi, b, ep)
        seen = False
        for t, (s, _, _) in enumerate(ep):
            if s != state:
                continue
            if first_visit and seen:
                continue
            seen = True
            out.append((rho[t], G[t]))
    return out


def n_eff(weights):
    tot = sum(weights)
    sq = sum(w * w for w in weights)
    return 0.0 if sq == 0 else tot * tot / sq


def incremental_wis(pairs):
    """pairs: list of (W, G).  Returns the running (C, V) after each update."""
    C, V, out = 0.0, 0.0, []
    for W, G in pairs:
        C += W
        if C > 0:
            V = V + (W / C) * (G - V)
        out.append((C, V))
    return out


def second_moment_terms(k_max):
    """Terms of E_b[(rho G)^2] for the one-state infinite-variance example."""
    return [(0.5) ** (k + 1) * (0.9) ** k * 0.1 * (2 ** (k + 1)) ** 2
            for k in range(k_max)]


def mc_control_off_policy(episodes, gamma, b, actions_of, tie_break):
    """The textbook algorithm. Returns (Q, C, pi, trace)."""
    Q = defaultdict(float)
    C = defaultdict(float)
    pi = {}

    def greedy(s):
        acts = actions_of(s)
        best, bv = acts[0], Q[(s, acts[0])]
        for a in acts[1:]:
            v = Q[(s, a)]
            if v > bv or (v == bv and tie_break(s, a, best)):
                best, bv = a, v
        return best

    for s in {st for ep in episodes for st, _, _ in ep}:
        pi[s] = greedy(s)

    trace = []
    for ep in episodes:
        G, W = 0.0, 1.0
        steps = []
        for t in range(len(ep) - 1, -1, -1):
            s, a, r = ep[t]
            G = gamma * G + r
            C[(s, a)] += W
            before = Q[(s, a)]
            Q[(s, a)] = before + (W / C[(s, a)]) * (G - before)
            pi[s] = greedy(s)
            steps.append(dict(t=t, s=s, a=a, G=G, W=W,
                              C=C[(s, a)], Q=Q[(s, a)], pi=pi[s]))
            if a != pi[s]:
                steps[-1]['broke'] = True
                break
            W = W * (1.0 / b[s][a])
        trace.append(steps)
    return dict(Q), dict(C), pi, trace
