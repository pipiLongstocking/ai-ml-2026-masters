#!/usr/bin/env python3
"""
DRL D5 -- Dynamic Programming: guided lab
=========================================

Six experiments. Fill in the stubs; the checks tell you the target.
Run:  python3 lab.py
Stuck on one? Look at solution.py -- but try first.

Everything here reproduces a number that appears in the course notes, so
when a check passes you have verified the notes, not just your own code.
"""
import numpy as np

PASS = FAIL = 0

def check(label, got, want, tol=1e-6):
    global PASS, FAIL
    try:
        ok = np.allclose(np.asarray(got, dtype=float),
                         np.asarray(want, dtype=float), atol=tol)
    except Exception:
        ok = (got == want)
    if ok:
        PASS += 1; print(f"    PASS  {label}")
    else:
        FAIL += 1; print(f"    FAIL  {label}\n          got    {got}\n          wanted {want}")

def head(n, title):
    print(f"\n{'='*70}\n  EXPERIMENT {n}: {title}\n{'='*70}")

def note(txt):
    print("\n".join("    " + l for l in txt.strip("\n").split("\n")))


# =====================================================================
# EXPERIMENT 1 -- the five-cell line, one sweep at a time
# =====================================================================
# States 1..5. State 1 is the bad terminal (entering it gives -1), state 5
# is the good terminal (+1), states 2,3,4 are nonterminal. Moves are
# deterministic, gamma = 1, every other reward is 0.

def line_backup(V, s, pL, gamma=1.0):
    """One Bellman EXPECTATION backup for nonterminal state s.

        V(s) <- pi(L)[ r_L + gamma V(s-1) ] + pi(R)[ r_R + gamma V(s+1) ]

    V is a dict keyed 1..5, with V[1] = V[5] = 0.
    r is -1 if the move ENTERS state 1, +1 if it enters state 5, else 0.
    The value of a terminal state is 0, always.
    """
    raise NotImplementedError("fill me in")


def line_sweep(V, pL, gamma=1.0, inplace=False):
    """One full sweep over states 2, 3, 4. Returns (new_V, delta).

    delta is the LARGEST change to any single state -- a max, not a sum.
    If inplace is False (the default), every backup must read the OLD
    values, so copy the array before you start writing into it.
    """
    raise NotImplementedError("fill me in")


def run1():
    head(1, "the five-cell line, sweep by sweep")
    note("""
Three policies, four sweeps each. Only states 2, 3 and 4 move.
Watch WHICH states change in sweep 1 -- that is the whole lesson.
""")
    for pL, name, want in [
        (0.8, "A: mostly left  pi(L)=0.8",
         [(-0.80, 0.000, 0.20), (-0.80, -0.600, 0.20),
          (-0.92, -0.600, -0.28), (-0.92, -0.792, -0.28)]),
        (0.5, "B: equal        pi(L)=0.5",
         [(-0.50, 0.000, 0.50)] * 4),
        (0.2, "C: mostly right pi(L)=0.2",
         [(-0.20, 0.000, 0.80), (-0.20, 0.600, 0.80),
          (0.28, 0.600, 0.92), (0.28, 0.792, 0.92)]),
    ]:
        print(f"\n  {name}")
        V = {1: 0.0, 2: 0.0, 3: 0.0, 4: 0.0, 5: 0.0}
        for k in range(4):
            V, d = line_sweep(V, pL)
            got = (V[2], V[3], V[4])
            print(f"      sweep {k+1}: ({got[0]:7.3f},{got[1]:8.3f},{got[2]:7.3f})"
                  f"    delta = {d:.4f}")
            check(f"{name[0]} sweep {k+1}", got, want[k], tol=5e-4)
    note("""
WHAT TO NOTICE IN SWEEP 1. Only the states NEXT TO a terminal moved.
State 3 touches no reward and both its neighbours were still zero, so
its backup had nothing to pick up.

Information travels exactly one state per sweep. That is why the 3x3
grid in experiment 6 fills in one ring at a time, and why a large
problem needs many sweeps before distant states know anything.

AND LOOK AT POLICY B. Its delta is 0.0000 from sweep 2 onward -- it is
not merely 'balanced', it is EXACTLY SOLVED after one sweep. Experiment
2 proves it.
""")


# =====================================================================
# EXPERIMENT 2 -- convergence, delta, and the exact fixed point
# =====================================================================

def line_exact(pL, gamma=1.0):
    """Solve the three Bellman equations as a linear system.

    For each nonterminal s:  v(s) - sum_branches p*gamma*v(s') = sum p*r
    Build M (3x3) and b (3,) for states 2,3,4 and return np.linalg.solve(M,b).
    Terminal successors contribute to b only -- they have no column.
    """
    raise NotImplementedError("fill me in")


def run2():
    head(2, "how far is four sweeps from the answer?")
    note("""
The notes stop at sweep 4. Experiment 1 reproduced those numbers.
But is sweep 4 the ANSWER, or just where the printing stopped?
""")
    for pL, name, four in [(0.8, "A", (-0.92, -0.792, -0.28)),
                           (0.5, "B", (-0.50, 0.000, 0.50)),
                           (0.2, "C", (0.28, 0.792, 0.92))]:
        exact = line_exact(pL)
        gap = max(abs(a - b) for a, b in zip(four, exact))
        print(f"\n  policy {name}  (pi(L) = {pL})")
        print(f"      after 4 sweeps : {np.round(four, 4)}")
        print(f"      exact solution : {np.round(exact, 4)}")
        print(f"      worst gap      : {gap:.4f}")
        # run to convergence and count the sweeps
        V = {1: 0.0, 2: 0.0, 3: 0.0, 4: 0.0, 5: 0.0}
        n = 0
        while True:
            V, d = line_sweep(V, pL)
            n += 1
            if d < 1e-10 or n > 500:
                break
        print(f"      sweeps to delta < 1e-10: {n}")
        check(f"policy {name} converged value", (V[2], V[3], V[4]), exact)
    check("policy B is exact after one sweep", line_exact(0.5), (-0.5, 0.0, 0.5))
    note("""
POLICY B WAS DONE AFTER ONE SWEEP. Its exact fixed point is the linear
ramp -0.5, 0, +0.5, and starting from zeros, one sweep lands on it.

Why? The walk it induces is symmetric and the two terminal rewards are
symmetric, so the two branches of every backup cancel into exactly the
right answer immediately. It is a coincidence of THIS problem -- not a
property of equiprobable policies. Do not generalise it.

POLICIES A AND C WERE NOT DONE. State 4 under policy A is still 0.2259
away from its true value at sweep 4 -- a quarter of the whole range --
and the sweep counts above show it takes 42 sweeps to settle.

(Policy B's counter reads 2, not 1, because the loop needs a SECOND
sweep to observe that nothing moved. The answer was correct after the
first; confirming it took one more.)

THE LESSON ABOUT delta. You cannot test |V - v_pi| because v_pi is the
unknown. delta measures how far V MOVED, and an array that has stopped
moving is a fixed point. It is a proxy, and a good one -- but the four
sweeps printed in a textbook are not a converged answer.
""")


# =====================================================================
# EXPERIMENT 3 -- the race car, and evaluating a policy exactly
# =====================================================================
RACE = {
    ("Cool", "Slow"): [(1.0, "Cool",  1.0)],
    ("Cool", "Fast"): [(0.5, "Cool",  2.0), (0.5, "Warm", 2.0)],
    ("Warm", "Slow"): [(0.5, "Cool",  1.0), (0.5, "Warm", 1.0)],
    ("Warm", "Fast"): [(1.0, "Over", -10.0)],
}
STATES, ACTIONS = ["Cool", "Warm"], ["Slow", "Fast"]


def q_value(V, s, a, model=RACE, gamma=0.9):
    """One-step lookahead:  sum_{s',r} p(s',r|s,a) [ r + gamma V(s') ].

    model[(s,a)] is a list of (probability, next_state, reward) triples.
    V.get(s', 0.0) -- 'Over' is terminal and is not in V, so it reads 0.
    """
    raise NotImplementedError("fill me in")


def evaluate_policy_exact(policy, model=RACE, states=STATES, gamma=0.9):
    """Solve V = R + gamma P V for a DETERMINISTIC policy. Return a dict.

    Build A = I - gamma*P restricted to the nonterminal states, and
    b[i] = sum_branches p*r for state i under its policy action.
    """
    raise NotImplementedError("fill me in")


def run3():
    head(3, "the race car: evaluate a fixed policy")
    note("""
Three states (Cool, Warm, Overheated), two actions (Slow, Fast).
Start from the all-Slow policy and work out what it is worth.
""")
    pi0 = {"Cool": "Slow", "Warm": "Slow"}
    V = evaluate_policy_exact(pi0)
    print(f"\n  v_pi0(Cool) = {V['Cool']:.6f}")
    print(f"  v_pi0(Warm) = {V['Warm']:.6f}")
    check("v(Cool) under all-Slow", V["Cool"], 10.0)
    check("v(Warm) under all-Slow", V["Warm"], 10.0)
    note("""
BY HAND, FOR THE EXAM:

  Cool under Slow stays Cool with probability 1:
      v(Cool) = 1 + 0.9 v(Cool)   ->   0.1 v = 1   ->   v(Cool) = 10

  Warm under Slow splits evenly:
      v(Warm) = 0.5[1 + 0.9(10)] + 0.5[1 + 0.9 v(Warm)]
              = 5.5 + 0.45 v(Warm)
      0.55 v(Warm) = 5.5   ->   v(Warm) = 10

The notes say 'approximately 10 and 10'. They are EXACTLY 10 and 10,
and solving the 2x2 system above is how you know.
""")


# =====================================================================
# EXPERIMENT 4 -- policy improvement
# =====================================================================

def greedy_policy(V, model=RACE, states=STATES, actions=ACTIONS, gamma=0.9):
    """pi'(s) = argmax_a q(s,a). Return a dict state -> action."""
    raise NotImplementedError("fill me in")


def run4():
    head(4, "policy improvement: one greedy step")
    V = {"Cool": 10.0, "Warm": 10.0}
    print()
    qs = {}
    for s in STATES:
        for a in ACTIONS:
            qs[(s, a)] = q_value(V, s, a)
            print(f"      q({s:5s}, {a:5s}) = {qs[(s,a)]:8.4f}")
    check("q(Cool, Slow)", qs[("Cool", "Slow")], 10.0)
    check("q(Cool, Fast)", qs[("Cool", "Fast")], 11.0)
    check("q(Warm, Slow)", qs[("Warm", "Slow")], 10.0)
    check("q(Warm, Fast)", qs[("Warm", "Fast")], -10.0)
    pi1 = greedy_policy(V)
    print(f"\n      improved policy: {pi1}")
    check("pi1(Cool)", pi1["Cool"] == "Fast", True)
    check("pi1(Warm)", pi1["Warm"] == "Slow", True)
    note("""
READ THE TWO MARGINS, NOT JUST THE ARGMAX.

  In Cool the decision is CLOSE: 11 against 10. Both successors are
  worth the same 10, so the gamma*V(s') terms cancel exactly and the
  comparison reduces to +2 against +1. The IMMEDIATE REWARD decided.

  In Warm the decision is NOT CLOSE: 10 against -10. Fast goes to a
  TERMINAL state worth 0, so it collects -10 and nothing else, ever.
  The SUCCESSOR decided.

One improvement step, both halves of the course's message.

AND NOTE THE GUARANTEE. max_a q(s,a) >= sum_a pi(a|s) q(s,a) = v_pi(s),
because a maximum is never below an average of the same numbers. The
policy improvement theorem's hypothesis therefore holds automatically.
Greedy improvement CANNOT make a policy worse.
""")


# =====================================================================
# EXPERIMENT 5 -- value iteration, in-place and not
# =====================================================================

def value_iteration_race(gamma=0.9, sweeps=None, theta=1e-13, inplace=False):
    """Bellman OPTIMALITY backup:  V(s) <- max_a q(s,a).

    Return (V, n_sweeps, history) where history[k] is a dict copy of V
    after k sweeps (so history[0] is the all-zero start).
    Stop after `sweeps` sweeps if given, else when delta < theta.
    """
    raise NotImplementedError("fill me in")


def run5():
    head(5, "value iteration: one symbol changes everything")
    note("""
Policy evaluation averaged over actions:   sum_a pi(a|s) ...
Value iteration takes the best instead:    max_a ...
Nothing else differs. Not the dynamics, not the bracket, not gamma.
""")
    V, n, hist = value_iteration_race(sweeps=3)
    print()
    for k in (1, 2, 3):
        print(f"      sweep {k}: Cool = {hist[k]['Cool']:7.4f}   "
              f"Warm = {hist[k]['Warm']:7.4f}")
    check("sweep 1", (hist[1]["Cool"], hist[1]["Warm"]), (2.00, 1.00))
    check("sweep 2", (hist[2]["Cool"], hist[2]["Warm"]), (3.35, 2.35))
    check("sweep 3", (hist[3]["Cool"], hist[3]["Warm"]), (4.565, 3.565))

    print("\n  NOT-IN-PLACE vs IN-PLACE, sweep 2 (Cool updated first)")
    V1 = {"Cool": 2.0, "Warm": 1.0}
    notinplace = max(q_value(V1, "Warm", a) for a in ACTIONS)
    Vmid = {"Cool": 3.35, "Warm": 1.0}
    inplace = max(q_value(Vmid, "Warm", a) for a in ACTIONS)
    print(f"      not-in-place: 0.5[1+0.9(2.00)] + 0.5[1+0.9(1)] = {notinplace:.4f}")
    print(f"      in-place    : 0.5[1+0.9(3.35)] + 0.5[1+0.9(1)] = {inplace:.4f}")
    check("not-in-place V2(Warm)", notinplace, 2.35)
    check("in-place V(Warm)", inplace, 2.9575)

    Va, na, _ = value_iteration_race()
    Vb, nb, _ = value_iteration_race(inplace=True)
    print(f"\n      not-in-place fixed point: Cool {Va['Cool']:.4f}  "
          f"Warm {Va['Warm']:.4f}   ({na} sweeps)")
    print(f"      in-place     fixed point: Cool {Vb['Cool']:.4f}  "
          f"Warm {Vb['Warm']:.4f}   ({nb} sweeps)")
    check("v*(Cool)", Va["Cool"], 15.5, tol=1e-4)
    check("v*(Warm)", Va["Warm"], 14.5, tol=1e-4)
    check("same fixed point either way", (Vb["Cool"], Vb["Warm"]),
          (Va["Cool"], Va["Warm"]), tol=1e-4)

    pol = {k: greedy_policy(dict(hist[k])) for k in (1, 2, 3)}
    print(f"\n      greedy policy after sweep 1: {pol[1]}")
    print(f"      greedy policy after sweep 2: {pol[2]}")
    print(f"      greedy policy at convergence: {greedy_policy(Va)}")
    check("the greedy policy never changed",
          pol[1] == pol[2] == pol[3] == greedy_policy(Va), True)
    note(f"""
SAME DESTINATION, DIFFERENT PATH. Both conventions reach (15.5, 14.5).
The in-place version got there in {nb} sweeps against {na}, because new
information propagates WITHIN a sweep instead of waiting for the next.

The intermediate numbers differ -- 2.9575 against 2.35 -- and the
in-place one depends on the sweep ORDER, which is why textbooks print
not-in-place numbers. Always check which convention a question wants.

AND HERE IS THE ONE WORTH REMEMBERING: the greedy policy was
Fast/Slow after the FIRST sweep and never changed again. {na} sweeps
ran; {na-1} of them improved decimals and changed no decision.

If a good POLICY is what you want, 'has the policy stopped changing?'
is a far better stopping test than 'is delta small?'. That is section
10.3 of the notes, and it is also why policy iteration halts when the
policy is stable.
""")


# =====================================================================
# EXPERIMENT 6 -- the 3x3 grid: value spreading outward
# =====================================================================
GOOD, BAD = (0, 2), (2, 0)
MOVES = {"north": (-1, 0), "south": (1, 0), "east": (0, 1), "west": (0, -1)}


def grid_step(r, c, move):
    """Return (next_r, next_c, reward).

    Off the board -> stay put, reward 0.
    Into GOOD -> reward +5.   Into BAD -> reward -5.   Otherwise 0.
    """
    raise NotImplementedError("fill me in")


def grid_value_iteration(gamma=0.9, sweeps=None, theta=1e-12):
    """V(s) <- max over the four moves of [ r + gamma V(s') ].

    Terminals stay pinned at 0 -- skip them.
    Return (V, n_sweeps, history) with history[k] a 3x3 array copy.
    """
    raise NotImplementedError("fill me in")


def run6():
    head(6, "the 3x3 grid: watch value flood outward")
    note("""
Good terminal top-right (+5 on entry), bad terminal bottom-left (-5).
All other rewards 0. Walls leave you put. gamma = 0.9, start from zeros.
""")
    V, n, hist = grid_value_iteration(sweeps=3)
    want = [np.zeros((3, 3)),
            np.array([[0, 5, 0], [0, 0, 5], [0, 0, 0]], float),
            np.array([[4.5, 5, 0], [0, 4.5, 5], [0, 0, 4.5]], float),
            np.array([[4.5, 5, 0], [4.05, 4.5, 5], [0, 4.05, 4.5]], float)]
    for k in range(4):
        print(f"\n      k = {k}")
        for row in hist[k]:
            print("        " + "  ".join(f"{v:6.3f}" for v in row))
        check(f"matrix at k = {k}", hist[k], want[k], tol=1e-6)
    print()
    check("V2(2,2) = 0 + 0.9(5)", hist[2][1, 1], 4.5)
    check("V3(2,1) = 0 + 0.9(4.5)", hist[3][1, 0], 4.05)

    Vf, nf, histf = grid_value_iteration()
    print(f"\n      converged after {nf} sweeps:")
    for row in Vf:
        print("        " + "  ".join(f"{v:6.3f}" for v in row))
    neg = int((Vf < 0).sum())
    check("no cell is negative at convergence", neg, 0)
    note(f"""
5, THEN 4.5, THEN 4.05 -- each is 0.9 times the one before, because
each is one move further from the +5. gamma^k is not an abstraction
here; it is literally how much of the goal's value survives a journey
of k steps.

AND THE -5 NEVER APPEARS. Not one cell is negative, at any sweep.
max_a is free to avoid the bad terminal: a cell beside it has four
actions, at most one walks in, and the other three are worth at least
0, so the max never selects it.

A NEGATIVE TERMINAL ONLY SHAPES v* IF THE AGENT CAN BE FORCED INTO IT
-- by a wall, by a stochastic transition, or by a layout with no way
round. In this deterministic grid it is an irrelevance. Under a RANDOM
policy it would not be: the walk would stumble in regularly, and the
cells near it would be sharply negative. The same -5, two completely
different value functions.
""")


# =====================================================================
if __name__ == "__main__":
    print(__doc__)
    for fn in (run1, run2, run3, run4, run5, run6):
        try:
            fn()
        except NotImplementedError as e:
            print(f"\n  [stub] {fn.__name__}: {e} -- fill in the functions above.")
            break
    print(f"\n{'='*70}\n  {PASS} passed, {FAIL} failed\n{'='*70}")
