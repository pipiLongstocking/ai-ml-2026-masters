"""Reference solutions for the D4 lab. Read AFTER you have tried lab.py."""
import numpy as np

# --- Experiment 1 : reading a dynamics table -----------------------------
def transition_probs(table):
    """table: list of (s_next, reward, prob). Return {s_next: p(s_next|s,a)}."""
    out = {}
    for sp, r, p in table:
        out[sp] = out.get(sp, 0.0) + p
    return out

def reward_sa(table):
    """r(s,a) = sum over (s',r) of r * p(s',r|s,a)."""
    return sum(r * p for _, r, p in table)

def reward_sas(table, s_next):
    """r(s,a,s') = sum_r r*p(s',r|s,a) / p(s'|s,a).  NOTE the denominator."""
    num = sum(r * p for sp, r, p in table if sp == s_next)
    den = sum(p for sp, _, p in table if sp == s_next)
    return num / den

# --- Experiment 2 : returns ----------------------------------------------
def discounted_return(rewards, gamma):
    """G_t = sum_k gamma^k R_{t+k+1}, computed directly from the definition."""
    return sum(r * gamma ** k for k, r in enumerate(rewards))

def return_by_recursion(rewards, gamma):
    """Same quantity via G_t = R_{t+1} + gamma*G_{t+1}, working backwards."""
    G = 0.0
    for r in reversed(rewards):
        G = r + gamma * G
    return G

def effective_horizon(gamma):
    """sum_k gamma^k = 1/(1-gamma) for gamma < 1; infinite at gamma = 1."""
    return float('inf') if gamma >= 1.0 else 1.0 / (1.0 - gamma)

# --- Experiment 3 : the gridworld ----------------------------------------
N = 5
A, APRIME = (0, 1), (4, 1)
B, BPRIME = (0, 3), (2, 3)
MOVES = {'north': (-1, 0), 'south': (1, 0), 'east': (0, 1), 'west': (0, -1)}

def grid_step(r, c, move):
    """Return (next_r, next_c, reward) for one move from cell (r, c)."""
    if (r, c) == A:
        return APRIME[0], APRIME[1], 10.0
    if (r, c) == B:
        return BPRIME[0], BPRIME[1], 5.0
    dr, dc = MOVES[move]
    nr, nc = r + dr, c + dc
    if not (0 <= nr < N and 0 <= nc < N):
        return r, c, -1.0          # off the edge: stay put, pay -1
    return nr, nc, 0.0

def solve_v_pi(gamma=0.9):
    """Solve the 25 Bellman equations exactly for the equiprobable policy."""
    idx = lambda r, c: r * N + c
    M = np.zeros((N * N, N * N))
    b = np.zeros(N * N)
    for r in range(N):
        for c in range(N):
            i = idx(r, c)
            M[i, i] = 1.0
            for move in MOVES:
                nr, nc, rew = grid_step(r, c, move)
                M[i, idx(nr, nc)] -= 0.25 * gamma
                b[i] += 0.25 * rew
    return np.linalg.solve(M, b).reshape(N, N)

# --- Experiment 4 : the Bellman residual ---------------------------------
def bellman_residual(V, gamma=0.9):
    """v(s) - sum_a pi(a|s) sum_{s',r} p [ r + gamma v(s') ], for every state."""
    R = np.zeros((N, N))
    for r in range(N):
        for c in range(N):
            backup = 0.0
            for move in MOVES:
                nr, nc, rew = grid_step(r, c, move)
                backup += 0.25 * (rew + gamma * V[nr, nc])
            R[r, c] = V[r, c] - backup
    return R

# --- Experiment 5 : value iteration --------------------------------------
def value_iteration(gamma=0.9, tol=1e-12, max_sweeps=10000):
    """Apply the Bellman OPTIMALITY backup until it stops moving."""
    V = np.zeros((N, N))
    for sweep in range(max_sweeps):
        nxt = np.zeros((N, N))
        for r in range(N):
            for c in range(N):
                nxt[r, c] = max(rew + gamma * V[nr, nc]
                                for nr, nc, rew in
                                (grid_step(r, c, m) for m in MOVES))
        delta = np.abs(nxt - V).max()
        V = nxt
        if delta < tol:
            return V, sweep + 1
    return V, max_sweeps

def greedy_policy(V, gamma=0.9):
    """For each cell, the set of moves achieving the max one-step value."""
    pol = {}
    for r in range(N):
        for c in range(N):
            scores = {m: rew + gamma * V[nr, nc]
                      for m in MOVES
                      for nr, nc, rew in [grid_step(r, c, m)]}
            best = max(scores.values())
            pol[(r, c)] = sorted(m for m, v in scores.items()
                                 if abs(v - best) < 1e-9)
    return pol

# --- Experiment 6 : one-step lookahead -----------------------------------
def lookahead(branches, gamma):
    """branches: list of (prob, reward, value_of_next_state). Return the
    expected return of a single action."""
    return sum(p * (r + gamma * v) for p, r, v in branches)

def greedy_action(actions, gamma):
    """actions: {name: branches}.  Return (best_name, {name: score})."""
    scores = {name: lookahead(br, gamma) for name, br in actions.items()}
    return max(scores, key=scores.get), scores
