"""Reference solutions for the D8 lab -- temporal-difference learning."""
import random


def td_error(R, V_next, V_cur, gamma):
    """The one-step TD error: R + gamma*V(S') - V(S)."""
    return R + gamma * V_next - V_cur


def td0_episode(V, transitions, gamma, alpha):
    """Run online TD(0) over one episode.

    transitions: list of (state, reward, next_state), next_state None = terminal.
    Updates V in place and returns the trace of (state, target, delta, new_value).
    """
    trace = []
    for (s, R, sp) in transitions:
        V_next = 0.0 if sp is None else V[sp]
        target = R + gamma * V_next
        d = target - V[s]
        V[s] = V[s] + alpha * d
        trace.append((s, target, d, V[s]))
    return trace


def mc_returns(rewards, gamma):
    """Returns G_t for every t, computed backwards."""
    G = [0.0] * len(rewards)
    acc = 0.0
    for t in range(len(rewards) - 1, -1, -1):
        acc = gamma * acc + rewards[t]
        G[t] = acc
    return G


def td_error_sum(deltas, gamma, t):
    """sum_{k>=t} gamma^(k-t) delta_k."""
    return sum(gamma ** (k - t) * deltas[k] for k in range(t, len(deltas)))


def random_walk_episode(rng, start=2, n=5):
    """One episode of the 5-state random walk. Returns (s, R, s') triples."""
    s = start
    out = []
    while True:
        nxt = s + (1 if rng.random() < 0.5 else -1)
        R = 1.0 if nxt == n else 0.0
        out.append((s, R, None if (nxt < 0 or nxt >= n) else nxt))
        if nxt < 0 or nxt >= n:
            break
        s = nxt
    return out


def rms_error(V, true):
    return (sum((V[k] - true[k]) ** 2 for k in range(len(true))) / len(true)) ** 0.5


def batch_td(episodes, states, gamma, alpha=0.01, sweeps=2000):
    """Repeatedly sweep a FIXED set of episodes until TD(0) stops changing.

    Accumulates all increments over a sweep, then applies them (batch updating).
    """
    V = {s: 0.0 for s in states}
    for _ in range(sweeps):
        inc = {s: 0.0 for s in states}
        for ep in episodes:
            for (s, R, sp) in ep:
                V_next = 0.0 if sp is None else V[sp]
                inc[s] += alpha * (R + gamma * V_next - V[s])
        if max(abs(v) for v in inc.values()) < 1e-12:
            break
        for s in states:
            V[s] += inc[s]
    return V


def batch_mc(episodes, states, gamma):
    """Average of observed returns from each state (every-visit)."""
    tot = {s: 0.0 for s in states}
    cnt = {s: 0 for s in states}
    for ep in episodes:
        rewards = [r for (_, r, _) in ep]
        G = mc_returns(rewards, gamma)
        for i, (s, _, _) in enumerate(ep):
            tot[s] += G[i]
            cnt[s] += 1
    return {s: (tot[s] / cnt[s] if cnt[s] else 0.0) for s in states}


def sarsa_target(R, Q_next_sa, gamma):
    return R + gamma * Q_next_sa


def qlearning_target(R, Q_next_row, gamma):
    return R + gamma * max(Q_next_row)


def expected_sarsa_target(R, Q_next_row, probs, gamma):
    return R + gamma * sum(p * q for p, q in zip(probs, Q_next_row))


def eps_greedy_probs(Q_row, eps):
    """Probabilities of an epsilon-greedy policy over a row of action values."""
    n = len(Q_row)
    best = max(range(n), key=lambda a: Q_row[a])
    return [eps / n + (1 - eps if a == best else 0.0) for a in range(n)]


def expected_max_of_noise(n_actions, sd, trials, seed=0):
    """E[max of n unbiased N(0, sd) estimates] -- the maximization bias."""
    rng = random.Random(seed)
    tot = 0.0
    for _ in range(trials):
        tot += max(rng.gauss(0, sd) for _ in range(n_actions))
    return tot / trials


def double_q_target(R, Q_sel_row, Q_eval_row, gamma):
    """One table selects the argmax; the OTHER supplies the value."""
    a_star = max(range(len(Q_sel_row)), key=lambda a: Q_sel_row[a])
    return R + gamma * Q_eval_row[a_star], a_star


def cliff_run(method, episodes=500, eps=0.1, alpha=0.5, gamma=1.0, seed=0,
              rows=4, cols=12):
    """Cliff walking with Sarsa or Q-learning. Returns (rewards, Q)."""
    rng = random.Random(seed)
    mv = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    Q = [[[0.0] * 4 for _ in range(cols)] for _ in range(rows)]
    out = []
    def pick(r, c):
        if rng.random() < eps:
            return rng.randrange(4)
        row = Q[r][c]
        return max(range(4), key=lambda a: row[a])
    for _ in range(episodes):
        r, c = 0, 0
        a = pick(r, c)
        tot = 0
        for _ in range(400):
            dr, dc = mv[a]
            nr = min(max(r + dr, 0), rows - 1)
            nc = min(max(c + dc, 0), cols - 1)
            rew = -1
            if nr == 0 and 0 < nc < cols - 1:
                rew = -100
                nr, nc = 0, 0
            tot += rew
            done = (nr == 0 and nc == cols - 1)
            na = pick(nr, nc)
            if method == 'sarsa':
                tgt = rew + (0.0 if done else gamma * Q[nr][nc][na])
            else:
                tgt = rew + (0.0 if done else gamma * max(Q[nr][nc]))
            Q[r][c][a] += alpha * (tgt - Q[r][c][a])
            r, c, a = nr, nc, na
            if done:
                break
        out.append(tot)
    return out, Q


def greedy_path(Q, rows=4, cols=12, max_steps=60):
    """The greedy route from S, as a list of (row, col)."""
    mv = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    r, c = 0, 0
    path = [(r, c)]
    for _ in range(max_steps):
        a = max(range(4), key=lambda i: Q[r][c][i])
        dr, dc = mv[a]
        r = min(max(r + dr, 0), rows - 1)
        c = min(max(c + dc, 0), cols - 1)
        path.append((r, c))
        if (r, c) == (0, cols - 1) or (r == 0 and 0 < c < cols - 1):
            break
    return path
