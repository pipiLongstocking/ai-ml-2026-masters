"""D6 -- Monte Carlo methods, on-policy.  Reference solutions."""
from collections import defaultdict


# ---------------------------------------------------------------- returns ---
def returns_backward(rewards, gamma):
    """G_t for every t, computed backward with G <- gamma*G + R_{t+1}.

    rewards[t] is R_{t+1}, the reward received on the transition out of S_t.
    Returns a list the same length as rewards.
    """
    out = [0.0] * len(rewards)
    G = 0.0
    for t in range(len(rewards) - 1, -1, -1):
        G = gamma * G + rewards[t]
        out[t] = G
    return out


def returns_direct(rewards, gamma):
    """The same thing straight from the definition -- O(T^2), for checking."""
    return [sum(gamma ** k * rewards[t + k] for k in range(len(rewards) - t))
            for t in range(len(rewards))]


# ------------------------------------------------------------- prediction ---
def first_visit_returns(states, rewards, gamma):
    """{state: G} using only the EARLIEST occurrence of each state."""
    G = returns_backward(rewards, gamma)
    seen, out = set(), {}
    for t, s in enumerate(states):
        if s not in seen:
            seen.add(s)
            out[s] = G[t]
    return out


def every_visit_returns(states, rewards, gamma):
    """{state: [G, ...]} using EVERY occurrence."""
    G = returns_backward(rewards, gamma)
    out = defaultdict(list)
    for t, s in enumerate(states):
        out[s].append(G[t])
    return dict(out)


def mc_predict(episodes, gamma, every_visit=False):
    """Run MC prediction over episodes = [(states, rewards), ...].

    Returns (V, Returns, history) where history[k] is V after episode k.
    """
    R = defaultdict(list)
    history = []
    for states, rewards in episodes:
        if every_visit:
            for s, gs in every_visit_returns(states, rewards, gamma).items():
                R[s].extend(gs)
        else:
            for s, g in first_visit_returns(states, rewards, gamma).items():
                R[s].append(g)
        history.append({s: sum(v) / len(v) for s, v in R.items()})
    V = {s: sum(v) / len(v) for s, v in R.items()}
    return V, dict(R), history


# ---------------------------------------------------------------- control ---
def first_visit_pair_returns(traj, gamma):
    """traj = [(s, a, r), ...].  Returns [(s, a, G), ...] for FIRST visits
    to each PAIR -- note that (s,a1) and (s,a2) are different pairs."""
    G = returns_backward([r for _, _, r in traj], gamma)
    seen, out = set(), []
    for t, (s, a, _) in enumerate(traj):
        if (s, a) not in seen:
            seen.add((s, a))
            out.append((s, a, G[t]))
    return out


def every_visit_pair_returns(traj, gamma):
    G = returns_backward([r for _, _, r in traj], gamma)
    return [(s, a, G[t]) for t, (s, a, _) in enumerate(traj)]


def eps_greedy(Q, s, actions, eps):
    """Equation (5).  Returns ({a: prob}, greedy_action)."""
    if len(actions) == 1:
        return {actions[0]: 1.0}, actions[0]
    best = max(actions, key=lambda a: Q.get((s, a), float('-inf')))
    k = len(actions)
    return ({a: (1 - eps + eps / k if a == best else eps / k) for a in actions},
            best)


def mc_control(trajectories, gamma, eps, actions_of, every_visit=False):
    """On-policy first-visit MC control over a FIXED list of trajectories.

    (The episodes are given rather than generated, so the numbers match the
    notes exactly.  A real agent would generate each one under the policy
    produced by the previous episode.)

    Returns (Q, Returns, policy, history).
    """
    R = defaultdict(list)
    Q, policy, history = {}, {}, []
    get = every_visit_pair_returns if every_visit else first_visit_pair_returns
    for traj in trajectories:
        for s, a, g in get(traj, gamma):
            R[(s, a)].append(g)
            Q[(s, a)] = sum(R[(s, a)]) / len(R[(s, a)])
            policy[s], _ = eps_greedy(Q, s, actions_of(s), eps)
        history.append(dict(Q))
    return Q, dict(R), policy, history
