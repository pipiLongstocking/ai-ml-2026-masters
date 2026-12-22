"""Reference solutions for the D5 lab. Try lab.py first."""
import numpy as np

# ---------------------------------------------------------------- the line
def line_backup(V, s, pL, gamma=1.0):
    """One Bellman expectation backup for state s on the five-cell line.
    V is a dict keyed 1..5 with V[1] = V[5] = 0 (terminals)."""
    total = 0.0
    for p, ns in ((pL, s - 1), (1.0 - pL, s + 1)):
        r = -1.0 if ns == 1 else (1.0 if ns == 5 else 0.0)
        nxt = 0.0 if ns in (1, 5) else V[ns]
        total += p * (r + gamma * nxt)
    return total

def line_sweep(V, pL, gamma=1.0, inplace=False):
    """One full not-in-place sweep. Returns (new V, delta)."""
    src = V if inplace else dict(V)
    out = dict(V)
    delta = 0.0
    for s in (2, 3, 4):
        old = out[s]
        out[s] = line_backup(src, s, pL, gamma)
        if inplace:
            src[s] = out[s]
        delta = max(delta, abs(old - out[s]))
    return out, delta

def line_evaluate(pL, sweeps=None, theta=1e-12, gamma=1.0, inplace=False):
    """Run sweeps (fixed count) or until delta < theta. Returns (V, n_sweeps)."""
    V = {1: 0.0, 2: 0.0, 3: 0.0, 4: 0.0, 5: 0.0}
    n = 0
    while True:
        V, d = line_sweep(V, pL, gamma, inplace)
        n += 1
        if sweeps is not None:
            if n >= sweeps:
                return V, n
        elif d < theta:
            return V, n

def line_exact(pL, gamma=1.0):
    """Solve the three Bellman equations directly. Returns [v2, v3, v4]."""
    M = np.zeros((3, 3)); b = np.zeros(3)
    for i, s in enumerate((2, 3, 4)):
        M[i, i] = 1.0
        for p, ns in ((pL, s - 1), (1.0 - pL, s + 1)):
            if ns == 1:   b[i] += p * (-1.0)
            elif ns == 5: b[i] += p * (1.0)
            else:         M[i, ns - 2] -= p * gamma
    return np.linalg.solve(M, b)

# ------------------------------------------------------------- the race car
RACE = {
    ("Cool", "Slow"): [(1.0, "Cool", 1.0)],
    ("Cool", "Fast"): [(0.5, "Cool", 2.0), (0.5, "Warm", 2.0)],
    ("Warm", "Slow"): [(0.5, "Cool", 1.0), (0.5, "Warm", 1.0)],
    ("Warm", "Fast"): [(1.0, "Over", -10.0)],
}
RACE_STATES = ["Cool", "Warm"]
RACE_ACTIONS = ["Slow", "Fast"]

def q_value(V, s, a, model=RACE, gamma=0.9):
    """One-step lookahead: sum_{s',r} p [ r + gamma V(s') ]."""
    return sum(p * (r + gamma * V.get(sp, 0.0)) for p, sp, r in model[(s, a)])

def evaluate_policy_exact(policy, model=RACE, states=RACE_STATES, gamma=0.9):
    """Solve V = R + gamma P V for a deterministic policy. Returns a dict."""
    n = len(states); idx = {s: i for i, s in enumerate(states)}
    A = np.eye(n); b = np.zeros(n)
    for s in states:
        i = idx[s]
        for p, sp, r in model[(s, policy[s])]:
            b[i] += p * r
            if sp in idx:
                A[i, idx[sp]] -= gamma * p
    v = np.linalg.solve(A, b)
    return {s: float(v[idx[s]]) for s in states}

def greedy_policy(V, model=RACE, states=RACE_STATES, actions=RACE_ACTIONS, gamma=0.9):
    return {s: max(actions, key=lambda a: q_value(V, s, a, model, gamma)) for s in states}

def value_iteration_race(gamma=0.9, sweeps=None, theta=1e-13, inplace=False):
    """Returns (V, n_sweeps, history). history[k] is V after k sweeps."""
    V = {s: 0.0 for s in RACE_STATES}; V["Over"] = 0.0
    hist = [dict(V)]; n = 0
    while True:
        src = V if inplace else dict(V)
        out = dict(V); delta = 0.0
        for s in RACE_STATES:
            old = out[s]
            out[s] = max(q_value(src, s, a, RACE, gamma) for a in RACE_ACTIONS)
            if inplace:
                src[s] = out[s]
            delta = max(delta, abs(old - out[s]))
        V = out; n += 1; hist.append(dict(V))
        if sweeps is not None:
            if n >= sweeps: return V, n, hist
        elif delta < theta:
            return V, n, hist

# ------------------------------------------------------------- the 3x3 grid
GOOD, BAD = (0, 2), (2, 0)
MOVES = {"north": (-1, 0), "south": (1, 0), "east": (0, 1), "west": (0, -1)}

def grid_step(r, c, move):
    """Returns (next_r, next_c, reward). Walls leave you put, reward 0."""
    dr, dc = MOVES[move]
    nr, nc = r + dr, c + dc
    if not (0 <= nr < 3 and 0 <= nc < 3):
        return r, c, 0.0
    if (nr, nc) == GOOD: return nr, nc, 5.0
    if (nr, nc) == BAD:  return nr, nc, -5.0
    return nr, nc, 0.0

def grid_value_iteration(gamma=0.9, sweeps=None, theta=1e-12):
    """Returns (V, n_sweeps, history) with terminals pinned at 0."""
    V = np.zeros((3, 3)); hist = [V.copy()]; n = 0
    while True:
        nv = np.zeros((3, 3)); delta = 0.0
        for r in range(3):
            for c in range(3):
                if (r, c) in (GOOD, BAD):
                    continue
                nv[r, c] = max(rw + gamma * V[a, b]
                               for a, b, rw in (grid_step(r, c, m) for m in MOVES))
                delta = max(delta, abs(nv[r, c] - V[r, c]))
        V = nv; n += 1; hist.append(V.copy())
        if sweeps is not None:
            if n >= sweeps: return V, n, hist
        elif delta < theta:
            return V, n, hist

def grid_greedy(V, gamma=0.9):
    """The greedy policy as a dict (r,c) -> sorted list of tied best moves."""
    pol = {}
    for r in range(3):
        for c in range(3):
            if (r, c) in (GOOD, BAD):
                continue
            sc = {m: rw + gamma * V[a, b]
                  for m, (a, b, rw) in ((m, grid_step(r, c, m)) for m in MOVES)}
            best = max(sc.values())
            pol[(r, c)] = sorted(m for m in sc if abs(sc[m] - best) < 1e-9)
    return pol
