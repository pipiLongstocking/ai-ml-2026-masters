"""
DRL D7 - Off-Policy Monte Carlo Methods : guided lab
=====================================================

Six experiments. Fill in each TODO, run `python3 lab.py`, and the checks tell
you whether your function reproduces the numbers in the companion.

Everything here is checked against the lecture notes, so a PASS means you have
reproduced the course's own worked example exactly.

    python3 lab.py            # run the checks
    python3 lab.py --solution # run with the reference answers
"""
import sys
from collections import defaultdict

USE_SOLUTION = "--solution" in sys.argv
if USE_SOLUTION:
    import solution

# ---------------------------------------------------------------- the data
PI = {'X': {'L': 0.6, 'M': 0.3, 'R': 0.1},
      'Y': {'L': 0.2, 'M': 0.5, 'R': 0.3}}
B = {'X': {'L': 0.3, 'M': 0.4, 'R': 0.3},
     'Y': {'L': 0.4, 'M': 0.3, 'R': 0.3}}
EPISODES = [
    [('X', 'L', 1), ('Y', 'M', 0), ('X', 'L', 4)],
    [('X', 'R', 0), ('Y', 'L', 2), ('X', 'M', 1)],
    [('X', 'M', -1), ('Y', 'R', 1), ('X', 'L', 3)],
]
GAMMA = 0.9

LINE_B = {'x': {'R': 0.8, 'L': 0.2}, 'y': {'R': 0.8, 'L': 0.2},
          'z': {'Exit': 1.0}, 'w': {'Exit': 1.0}}
LINE_EP1 = [('x', 'R', 0), ('y', 'R', 0), ('z', 'Exit', 10)]
LINE_EP2 = [('x', 'R', 0), ('y', 'L', 0), ('x', 'R', 0),
            ('y', 'R', 0), ('z', 'Exit', 10)]


# ============================================================ EXPERIMENT 1
def ratio(pi, b, decisions):
    """Trajectory importance ratio over a list of (state, action) pairs.

    rho = product over k of pi(a_k|s_k) / b(a_k|s_k).
    """
    if USE_SOLUTION:
        return solution.ratio(pi, b, decisions)
    # TODO: multiply pi[s][a] / b[s][a] over every decision.
    return None


def returns_backward(rewards, gamma):
    """G[t] for every t, computed by one backward scan.

    G <- gamma * G + R[t], starting from G = 0 at the end.
    """
    if USE_SOLUTION:
        return solution.returns_backward(rewards, gamma)
    # TODO: scan backward, building each return from the next one.
    return None


# ============================================================ EXPERIMENT 2
def suffix_ratios(pi, b, episode):
    """rho[t] = product of pi/b over the decisions at times t .. T-1.

    Note this is a BACKWARD scan too: rho[t] = (pi/b at t) * rho[t+1].
    """
    if USE_SOLUTION:
        return solution.suffix_ratios(pi, b, episode)
    # TODO: scan backward multiplying in each decision's ratio.
    return None


def ois(samples):
    """Ordinary IS.  samples is a list of (rho, G).  Divide by the COUNT."""
    if USE_SOLUTION:
        return solution.ois(samples)
    # TODO: sum(rho * G) / number of samples.  Return 0.0 if there are none.
    return None


def wis(samples):
    """Weighted IS.  Divide by the SUM OF WEIGHTS; return 0.0 if that is 0."""
    if USE_SOLUTION:
        return solution.wis(samples)
    # TODO: sum(rho * G) / sum(rho), guarding the zero denominator.
    return None


# ============================================================ EXPERIMENT 3
def collect(pi, b, episodes, gamma, state, first_visit=True):
    """Gather (rho, G) samples for `state`.

    first_visit=True takes at most one sample per episode (the first time the
    state appears); first_visit=False takes every occurrence.
    """
    if USE_SOLUTION:
        return solution.collect(pi, b, episodes, gamma, state, first_visit)
    # TODO: for each episode compute returns and suffix ratios, then walk
    # forward appending (rho[t], G[t]) at each qualifying visit.
    return None


# ============================================================ EXPERIMENT 4
def n_eff(weights):
    """Effective sample size: (sum W)^2 / sum(W^2).  0.0 if all weights are 0."""
    if USE_SOLUTION:
        return solution.n_eff(weights)
    # TODO: implement the formula.
    return None


# ============================================================ EXPERIMENT 5
def incremental_wis(pairs):
    """Run C <- C + W ; V <- V + (W/C)(G - V) over a list of (W, G).

    Return the list of (C, V) AFTER each update.
    """
    if USE_SOLUTION:
        return solution.incremental_wis(pairs)
    # TODO: keep running C and V, appending (C, V) after each pair.
    return None


def second_moment_terms(k_max):
    """Terms of E_b[(rho G)^2] for the one-state example, k = 0 .. k_max-1.

    term(k) = (1/2)^(k+1) * (0.9)^k * (0.1) * (2^(k+1))^2
    """
    if USE_SOLUTION:
        return solution.second_moment_terms(k_max)
    # TODO: build the list of terms.
    return None


# ============================================================ EXPERIMENT 6
def mc_control_off_policy(episodes, gamma, b, actions_of, tie_break):
    """The textbook off-policy MC control algorithm.

    Returns (Q, C, pi, trace) where trace[i] is a list of per-step dicts with
    keys t, s, a, G, W, C, Q, pi, and 'broke' on the step that exits the loop.

    The loop body, in order:
        (a) G <- gamma*G + R           (d) pi(s) <- argmax_a Q(s,a)
        (b) C(s,a) <- C(s,a) + W       (e) if a != pi(s): BREAK
        (c) Q(s,a) <- Q + (W/C)(G-Q)   (f) W <- W / b(a|s)
    """
    if USE_SOLUTION:
        return solution.mc_control_off_policy(episodes, gamma, b,
                                              actions_of, tie_break)
    # TODO: implement the six lines above, processing each episode backward.
    return None


# ================================================================== checks
PASS = FAIL = 0


def check(label, got, want, tol=1e-4):
    global PASS, FAIL
    ok = got is not None and abs(got - want) <= tol
    PASS, FAIL = PASS + ok, FAIL + (not ok)
    sym = "  ok  " if ok else " FAIL "
    shown = "None" if got is None else f"{got:.6g}"
    print(f"   [{sym}] {label:<52} got {shown:>12}   want {want:.6g}")


def check_list(label, got, want, tol=1e-4):
    global PASS, FAIL
    ok = (got is not None and len(got) == len(want)
          and all(abs(a - b) <= tol for a, b in zip(got, want)))
    PASS, FAIL = PASS + ok, FAIL + (not ok)
    print(f"   [{'  ok  ' if ok else ' FAIL '}] {label}")
    if not ok:
        print(f"            got  {got}")
        print(f"            want {want}")


def head(n, t):
    print(f"\n{'='*72}\n  EXPERIMENT {n}: {t}\n{'='*72}")


# ---------------------------------------------------------------- 1
head(1, "the ratio, and why the dynamics cancel")
print("""
   Three decisions with pi = (0.8, 0.7, 0.8) and b = (0.5, 0.4, 0.5).
   The environment's p(s',r|s,a) is in BOTH the numerator and the
   denominator at every step, so it cancels and never appears below.
""")
P3 = {'s': {'a0': 0.8, 'a1': 0.7, 'a2': 0.8}}
B3 = {'s': {'a0': 0.5, 'a1': 0.4, 'a2': 0.5}}
d3 = [('s', 'a0'), ('s', 'a1'), ('s', 'a2')]
check("rho(0:2) = (0.8/0.5)(0.7/0.4)(0.8/0.5)", ratio(P3, B3, d3), 4.48)
check("one decision only: 0.8/0.5", ratio(P3, B3, [('s', 'a0')]), 1.6)
check_list("returns of [2, -1, 5] at gamma = 0.9",
           returns_backward([2, -1, 5], 0.9), [5.15, 3.5, 5.0])
if ratio(P3, B3, d3) is not None:
    print(f"\n   review question 4: pi = (0.7,0.4,0.9), b = (0.5,0.8,0.3)")
    P4 = {'s': {'a0': 0.7, 'a1': 0.4, 'a2': 0.9}}
    B4 = {'s': {'a0': 0.5, 'a1': 0.8, 'a2': 0.3}}
    r4 = ratio(P4, B4, d3)
    check("   rho = 1.4 x 0.5 x 3.0", r4, 2.1)
    print(f"   -> rho > 1, so this trajectory is MORE typical under pi.")

# ---------------------------------------------------------------- 2
head(2, "ordinary and weighted IS on the three episodes")
print("""
   The SAME numerator, two denominators.  Watch where each estimate lands
   relative to the observed returns 4.24, 2.61 and 2.33.
""")
for i, ep in enumerate(EPISODES, 1):
    rs = suffix_ratios(PI, B, ep)
    gs = returns_backward([r for _, _, r in ep], GAMMA)
    if rs is not None and gs is not None:
        print(f"   episode {i}:  G0 = {gs[0]:7.4f}   rho(0:2) = {rs[0]:8.4f}")
check("episode 1 return", (returns_backward([1, 0, 4], GAMMA) or [None])[0], 4.24)
check("episode 1 ratio", (suffix_ratios(PI, B, EPISODES[0]) or [None])[0], 6.6667)
check("episode 2 ratio", (suffix_ratios(PI, B, EPISODES[1]) or [None])[0], 0.1250)
check("episode 3 ratio", (suffix_ratios(PI, B, EPISODES[2]) or [None])[0], 1.5000)
sx = collect(PI, B, EPISODES, GAMMA, 'X', first_visit=True)
check("V_OIS(X)  -- divides by 3", ois(sx) if sx else None, 10.6960)
check("V_WIS(X)  -- divides by 8.2917", wis(sx) if sx else None, 3.8699)
if sx:
    lo, hi = 2.33, 4.24
    print(f"\n   observed returns span [{lo}, {hi}].")
    print(f"   WIS = {wis(sx):.4f}  inside?  {lo <= wis(sx) <= hi}")
    print(f"   OIS = {ois(sx):.4f}  inside?  {lo <= ois(sx) <= hi}")
    print("   OIS is above every return it averaged -- it is not an average of them.")

# ---------------------------------------------------------------- 3
head(3, "first visit against every visit, with ratios")
print("""
   One episode, gamma = 1:   A -(1)-> B -(0)-> A -(2)-> T
   with per-decision ratios 2, 0.5 and 1.5.
""")
PI2 = {'A': {'a': 2.0}, 'B': {'b': 0.5}}
B2 = {'A': {'a': 1.0}, 'B': {'b': 1.0}}
EP = [('A', 'a', 1), ('B', 'b', 0), ('A', 'c', 2)]
PI2['A']['c'] = 1.5
B2['A']['c'] = 1.0
fv = collect(PI2, B2, [EP], 1.0, 'A', first_visit=True)
ev = collect(PI2, B2, [EP], 1.0, 'A', first_visit=False)
check("first visit: one sample", float(len(fv)) if fv is not None else None, 1.0)
check("every visit: two samples", float(len(ev)) if ev is not None else None, 2.0)
check("rho(0:2) = 2 x 0.5 x 1.5", fv[0][0] if fv else None, 1.5)
check("G0 at gamma = 1", fv[0][1] if fv else None, 3.0)
check("first-visit OIS contribution 1.5(3)", ois(fv) if fv else None, 4.5)
check("first-visit WIS  4.5 / 1.5", wis(fv) if fv else None, 3.0)
check("every-visit WIS  7.5 / 3.0", wis(ev) if ev else None, 2.5)
if ev:
    print("\n   The two every-visit samples share the whole trajectory after t=2.")
    print("   They are CORRELATED, which is why every-visit OIS is biased.")

# ---------------------------------------------------------------- 4
head(4, "the diagnostic nobody runs")
print("""
   An estimate is one number and hides how it was assembled.
   N_eff = (sum W)^2 / sum(W^2) says how many BALANCED samples it is worth.
""")
check("N_eff of [6.6667, 0.125, 1.5]", n_eff([6.6667, 0.125, 1.5]), 1.4719)
check("N_eff of three equal weights", n_eff([2.0, 2.0, 2.0]), 3.0)
check("N_eff when one dominates", n_eff([1000.0, 0.001, 0.001]), 1.0, tol=1e-3)
if n_eff([6.6667, 0.125, 1.5]) is not None:
    w = [6.6667, 0.125, 1.5]
    print(f"\n   We ran 3 episodes.  N_eff = {n_eff(w):.3f}.")
    print(f"   Episode 1 alone carries {100*max(w)/sum(w):.0f}% of the weight.")
    print("   Report '3.87 from N_eff = 1.5', never '3.87' on its own.")

# ---------------------------------------------------------------- 5
head(5, "the incremental update, and infinite variance")
print("""
   C <- C + W ;  V <- V + (W/C)(G - V).   The step size W/C shrinks on its own.
""")
steps = incremental_wis([(2, 5), (1, 2), (3, 4)])
if steps:
    for (C, V), (W, G) in zip(steps, [(2, 5), (1, 2), (3, 4)]):
        print(f"   (W,G) = ({W},{G})   C = {C:.0f}   step = {W/C:.4f}   V = {V:.6f}")
check_list("the running C", [c for c, _ in steps] if steps else None, [2, 3, 6])
check_list("the running V", [v for _, v in steps] if steps else None, [5.0, 4.0, 4.0])
check("equals the batch weighted average 24/6",
      steps[-1][1] if steps else None, 4.0)
if steps:
    print("\n   Update 3 has the LARGEST weight and moves nothing, because")
    print("   G - V = 0.  A sample that agrees with you teaches you nothing.")
terms = second_moment_terms(6)
check_list("terms 0.2(1.8)^k for k = 0..5", terms,
           [0.2, 0.36, 0.648, 1.1664, 2.09952, 3.779136])
if terms:
    ratios = [terms[i+1]/terms[i] for i in range(len(terms)-1)]
    print(f"\n   consecutive ratios: {[round(r,4) for r in ratios]}")
    print("   Every one is 1.8 > 1, so the series DIVERGES: infinite variance.")
    print("   0.9 (survive one more step) x 2^2 (square the ratio) / 2 = 1.8")

# ---------------------------------------------------------------- 6
head(6, "off-policy control on the line world")
print("""
   gamma = 0.9, b picks Right with probability 0.8.  Ties break to Right.
   Episode 1 is target-consistent; episode 2 contains one exploratory Left.
""")
acts = lambda s: ['L', 'R'] if s in ('x', 'y') else ['Exit']
tb = lambda s, a, best: a == 'R'
out = mc_control_off_policy([LINE_EP1], 0.9, LINE_B, acts, tb)
if out:
    Q, C, pol, tr = out
    for st in reversed(tr[0]):
        print(f"   t={st['t']}  ({st['s']},{st['a']})  G={st['G']:7.4f}  "
              f"W={st['W']:.4f}  C={st['C']:.4f}  Q={st['Q']:.4f}")
    check("Q(z,Exit) after episode 1", Q.get(('z', 'Exit')), 10.0)
    check("Q(y,R)   after episode 1", Q.get(('y', 'R')), 9.0)
    check("Q(x,R)   after episode 1", Q.get(('x', 'R')), 8.1)
    check("C(x,R)   -- 1.25, not 1", C.get(('x', 'R')), 1.25)
else:
    for lab, want in [("Q(z,Exit) after episode 1", 10.0),
                      ("Q(y,R)   after episode 1", 9.0),
                      ("Q(x,R)   after episode 1", 8.1),
                      ("C(x,R)   -- 1.25, not 1", 1.25)]:
        check(lab, None, want)

out2 = mc_control_off_policy([LINE_EP1, LINE_EP2], 0.9, LINE_B, acts, tb)
if out2:
    Q, C, pol, tr = out2
    print("\n   episode 2, backward, until the break:")
    for st in tr[1]:
        mark = "   <-- A_t != pi(s): BREAK" if st.get('broke') else ""
        print(f"   t={st['t']}  ({st['s']},{st['a']})  G={st['G']:7.4f}  "
              f"W={st['W']:.4f}  C={st['C']:.4f}  Q={st['Q']:.4f}{mark}")
    check("Q(y,L) from the exploratory step", Q.get(('y', 'L')), 7.29)
    check("C(y,L) = (1/0.8)(1/0.8)", C.get(('y', 'L')), 1.5625)
    check("Q(y,R) unchanged", Q.get(('y', 'R')), 9.0)
    check("Q(x,R) unchanged", Q.get(('x', 'R')), 8.1)
    check("C(x,R) grew to 2.5", C.get(('x', 'R')), 2.5)
    check("the loop broke after 4 steps",
          float(len(tr[1])), 4.0)
    print(f"\n   The (x,R) at t=0 was NOT updated: pi(L|y) = 0 would zero")
    print(f"   every earlier ratio, so breaking is exact, not a shortcut.")
else:
    for lab, want in [("Q(y,L) from the exploratory step", 7.29),
                      ("C(y,L) = (1/0.8)(1/0.8)", 1.5625),
                      ("Q(y,R) unchanged", 9.0),
                      ("Q(x,R) unchanged", 8.1),
                      ("C(x,R) grew to 2.5", 2.5),
                      ("the loop broke after 4 steps", 4.0)]:
        check(lab, None, want)

out3 = mc_control_off_policy([LINE_EP1, LINE_EP1], 0.9, LINE_B, acts, tb)
if out3:
    Q, C, _, _ = out3
    print("\n   review question 14: a SECOND identical episode 1.")
    check("Q(x,R) still 8.1", Q.get(('x', 'R')), 8.1)
    check("Q(y,R) still 9.0", Q.get(('y', 'R')), 9.0)
    check("C(x,R) doubled to 2.5", C.get(('x', 'R')), 2.5)
    check("C(y,R) doubled to 2.0", C.get(('y', 'R')), 2.0)
    print("   Unchanged because G - Q = 0, not because the step was small.")
else:
    for lab, want in [("Q(x,R) still 8.1", 8.1), ("Q(y,R) still 9.0", 9.0),
                      ("C(x,R) doubled to 2.5", 2.5),
                      ("C(y,R) doubled to 2.0", 2.0)]:
        check(lab, None, want)

print(f"\n{'='*72}")
print(f"  {PASS} passed, {FAIL} failed"
      + ("   -- everything reproduces the companion." if FAIL == 0 else
         "   -- fill in the TODOs and run again."))
print(f"{'='*72}")
