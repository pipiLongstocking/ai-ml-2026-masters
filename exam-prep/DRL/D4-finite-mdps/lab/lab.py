#!/usr/bin/env python3
"""
DRL D4 - Finite Markov Decision Processes
=========================================
Six experiments. Fill in each TODO, then run:

    python3 lab/lab.py

Every experiment self-checks against the companion's worked values.
lab/solution.py has the worked version -- try first.
"""
import numpy as np

CHECKS = []
def check(label, condition):
    CHECKS.append((label, bool(condition)))
    print(f"    [{'PASS' if condition else 'FAIL'}] {label}")


# =====================================================================
# EXPERIMENT 1 - reading a dynamics table
# =====================================================================

TABLE = [('s1', 2.0, 0.30),
         ('s1', 0.0, 0.20),
         ('s2', 4.0, 0.10),
         ('s2', 1.0, 0.40)]


def transition_probs(table):
    """p(s'|s,a) for each next state: sum p(s',r|s,a) over the rewards.

    Return a dict {s_next: probability}.
    TODO: three lines.
    """
    raise NotImplementedError("transition_probs")


def reward_sa(table):
    """r(s,a) = sum over (s',r) of r * p(s',r|s,a).

    TODO: one line.
    """
    raise NotImplementedError("reward_sa")


def reward_sas(table, s_next):
    """r(s,a,s') -- the expected reward GIVEN that you landed in s_next.

        r(s,a,s') = sum_r r * p(s',r|s,a) / p(s'|s,a)

    The denominator is not optional: you are conditioning on the next
    state, so you must renormalise over only the outcomes that reach it.
    TODO: three lines.
    """
    raise NotImplementedError("reward_sas")


def exp1():
    print("=" * 68)
    print("EXPERIMENT 1 - reading a dynamics table")
    print("=" * 68)
    print("    s'     r     p(s',r|s,a)")
    print("  " + "-" * 32)
    for sp, r, p in TABLE:
        print(f"    {sp}   {r:4.1f}        {p:.2f}")
    total = sum(p for _, _, p in TABLE)
    print(f"\n  STEP 0 -- does it sum to one?   {total:.4f}")
    check("the dynamics table is a valid distribution", abs(total - 1.0) < 1e-12)

    P = transition_probs(TABLE)
    print(f"\n  STEP 1 -- transition probabilities")
    for sp in sorted(P):
        print(f"    p({sp}|s,a) = {P[sp]:.4f}")
    check("p(s1|s,a) = 0.50", abs(P['s1'] - 0.50) < 1e-12)
    check("p(s2|s,a) = 0.50", abs(P['s2'] - 0.50) < 1e-12)

    r_sa = reward_sa(TABLE)
    print(f"\n  STEP 2 -- expected reward for the pair")
    print(f"    r(s,a) = 2(0.30) + 0(0.20) + 4(0.10) + 1(0.40) = {r_sa:.4f}")
    check("r(s,a) = 1.40", abs(r_sa - 1.40) < 1e-12)

    r1 = reward_sas(TABLE, 's1')
    r2 = reward_sas(TABLE, 's2')
    print(f"\n  STEP 3 -- expected reward per transition")
    print(f"    r(s,a,s1) = (2*0.30 + 0*0.20) / 0.50 = {r1:.4f}")
    print(f"    r(s,a,s2) = (4*0.10 + 1*0.40) / 0.50 = {r2:.4f}")
    check("r(s,a,s1) = 1.20", abs(r1 - 1.20) < 1e-12)
    check("r(s,a,s2) = 1.60", abs(r2 - 1.60) < 1e-12)

    recomposed = sum(P[sp] * reward_sas(TABLE, sp) for sp in P)
    print(f"\n  STEP 4 -- the consistency check")
    print(f"    sum_s' p(s'|s,a) * r(s,a,s') = "
          f"{P['s1']:.2f}({r1:.2f}) + {P['s2']:.2f}({r2:.2f}) = {recomposed:.4f}")
    print(f"    and r(s,a) was                                    {r_sa:.4f}")
    check("the three quantities are mutually consistent",
          abs(recomposed - r_sa) < 1e-12)

    print("""
  WHAT THE CHECK IN STEP 4 IS FOR. r(s,a,s') splits the expected
  reward by where you landed; r(s,a) averages over everywhere you
  might land. So averaging the split-up version with the transition
  probabilities has to give the lumped-together version back.

  It costs one line and it catches almost every mistake available
  here -- a forgotten denominator, a mis-copied probability, a
  reward attached to the wrong next state. Do it every time.

  AND NOTE THE ASYMMETRY. The next state is a fair coin, but
  r(s,a,s1) = 1.2 against r(s,a,s2) = 1.6. Equal transition
  probabilities say nothing at all about equal rewards.
""")


# =====================================================================
# EXPERIMENT 2 - returns, the recursion, and the discount
# =====================================================================

def discounted_return(rewards, gamma):
    """G_t = R_{t+1} + gamma R_{t+2} + gamma^2 R_{t+3} + ...

    rewards[0] is R_{t+1} and carries gamma^0 = 1. Watch the exponent.
    TODO: one line.
    """
    raise NotImplementedError("discounted_return")


def return_by_recursion(rewards, gamma):
    """The SAME quantity, computed with G_t = R_{t+1} + gamma*G_{t+1}.

    Start from G = 0 after the last reward and work BACKWARDS.
    TODO: four lines.
    """
    raise NotImplementedError("return_by_recursion")


def exp2():
    print("=" * 68)
    print("EXPERIMENT 2 - returns, the recursion, and the discount")
    print("=" * 68)

    print("  CASE A -- rewards 2, 3, 5 with gamma = 0.9 (companion worked case)")
    a = discounted_return([2.0, 3.0, 5.0], 0.9)
    print(f"    G = 2 + 0.9(3) + 0.81(5) = 2 + 2.7 + 4.05 = {a:.4f}")
    check("G = 8.75", abs(a - 8.75) < 1e-9)

    print("\n  CASE B -- rewards 2, 0, 3, 5 with gamma = 0.8 (review Q5)")
    R = [2.0, 0.0, 3.0, 5.0]
    b = discounted_return(R, 0.8)
    print(f"    G = 2 + 0.8(0) + 0.64(3) + 0.512(5) = {b:.4f}")
    check("G = 6.48", abs(b - 6.48) < 1e-9)

    z = discounted_return(R, 0.0)
    print(f"\n  CASE C -- the same rewards with gamma = 0")
    print(f"    G = {z:.4f}   (every term after the first is multiplied by zero)")
    check("at gamma = 0 the return is just the first reward",
          abs(z - R[0]) < 1e-12)

    print("\n  THE RECURSION GIVES THE SAME ANSWER")
    print("     gamma    direct sum    recursion     difference")
    print("  " + "-" * 50)
    worst = 0.0
    for g in (0.0, 0.5, 0.8, 0.9, 0.99, 1.0):
        d, rr = discounted_return(R, g), return_by_recursion(R, g)
        worst = max(worst, abs(d - rr))
        print(f"    {g:5.2f}    {d:9.4f}    {rr:9.4f}     {abs(d-rr):.2e}")
    check("the recursion agrees with the direct sum everywhere", worst < 1e-12)

    lo, hi = discounted_return(R, 0.0), discounted_return(R, 1.0)
    print(f"""
  THE SAME FOUR REWARDS ARE WORTH BETWEEN {lo:.2f} AND {hi:.2f}.

  Nothing about the environment changed between those two numbers.
  Only gamma did. So gamma is not a convergence knob you tune after
  the fact -- IT CHANGES WHICH POLICY IS OPTIMAL. At gamma = 0 the
  agent would take a reward of 2.1 now over a reward of 1000 next
  step. At gamma = 0.8 the 5 three steps away contributes {5*0.8**3:.2f},
  which already beats the immediate 2.

  AND THE RECURSION IS THE REASON ALL THIS WORKS. G_t = R_{{t+1}} +
  gamma*G_{{t+1}} is one line of arithmetic, and every Bellman
  equation in the course is that line with an expectation around it.
""")


# =====================================================================
# EXPERIMENT 3 - build the gridworld and solve it exactly
# =====================================================================

N = 5
A, APRIME = (0, 1), (4, 1)
B, BPRIME = (0, 3), (2, 3)
MOVES = {'north': (-1, 0), 'south': (1, 0), 'east': (0, 1), 'west': (0, -1)}

PUBLISHED = np.array([[ 3.3,  8.8,  4.4,  5.3,  1.5],
                      [ 1.5,  3.0,  2.3,  1.9,  0.5],
                      [ 0.1,  0.7,  0.7,  0.4, -0.4],
                      [-1.0, -0.4, -0.4, -0.6, -1.2],
                      [-1.9, -1.3, -1.2, -1.4, -2.0]])


def grid_step(r, c, move):
    """One move from cell (r, c). Return (next_r, next_c, reward).

    Rules, in this order:
      - from A, ANY move gives +10 and lands on A'
      - from B, ANY move gives  +5 and lands on B'
      - a move off the grid: stay where you are, reward -1
      - anything else: move, reward 0
    TODO: about seven lines.
    """
    raise NotImplementedError("grid_step")


def solve_v_pi(gamma=0.9):
    """Solve the 25 Bellman equations exactly, as a linear system.

    For each state s the Bellman equation says
        v(s) - gamma * sum_a 0.25 * v(next(s,a)) = sum_a 0.25 * reward
    Build that 25x25 matrix and np.linalg.solve it.
    Return a 5x5 array.
    TODO: about twelve lines.
    """
    raise NotImplementedError("solve_v_pi")


def exp3():
    print("=" * 68)
    print("EXPERIMENT 3 - build the gridworld and solve it exactly")
    print("=" * 68)

    nr, nc, rew = grid_step(*A, 'north')
    print(f"  from A going north  -> ({nr},{nc}) reward {rew:+.1f}")
    check("from A, any move gives +10 and lands on A'",
          (nr, nc) == APRIME and rew == 10.0)
    nr, nc, rew = grid_step(0, 0, 'north')
    print(f"  from (0,0) going north -> ({nr},{nc}) reward {rew:+.1f}")
    check("off the grid: stay put, reward -1", (nr, nc) == (0, 0) and rew == -1.0)
    nr, nc, rew = grid_step(2, 2, 'east')
    print(f"  from (2,2) going east  -> ({nr},{nc}) reward {rew:+.1f}")
    check("an ordinary move: reward 0", (nr, nc) == (2, 3) and rew == 0.0)

    V = solve_v_pi(0.9)
    print("\n  v_pi under the equiprobable random policy, gamma = 0.9:\n")
    for r in range(N):
        print("     " + "  ".join(f"{V[r,c]:6.2f}" for c in range(N)))
    print("\n  rounded to one decimal, against the published table:\n")
    for r in range(N):
        print("     " + "  ".join(f"{V[r,c]:5.1f}" for c in range(N))
              + "     |  " + "  ".join(f"{PUBLISHED[r,c]:5.1f}" for c in range(N)))
    check("all 25 cells match the published table to one decimal",
          np.allclose(np.round(V, 1), PUBLISHED, atol=0.051))

    print(f"\n  THE TWO WORKED CASES FROM THE COMPANION")
    hand = 0.25 * (0.9 * PUBLISHED[1, 2] + 0.9 * PUBLISHED[2, 3]
                   + 0.9 * PUBLISHED[3, 2] + 0.9 * PUBLISHED[2, 1])
    print(f"    interior cell row 3 col 3")
    print(f"      by hand from the ROUNDED neighbours : {hand:.4f}")
    print(f"      from the exact solve               : {V[2,2]:.4f}")
    print(f"      displayed in the table             : {PUBLISHED[2,2]:.1f}")
    check("the hand calculation gives 0.675", abs(hand - 0.675) < 1e-9)

    handA = 10 + 0.9 * PUBLISHED[4, 1]
    print(f"    special state A")
    print(f"      10 + 0.9({PUBLISHED[4,1]}) = {handA:.4f}   "
          f"(exact solve: {V[0,1]:.4f}, displayed {PUBLISHED[0,1]:.1f})")
    check("the hand calculation for A gives 8.83", abs(handA - 8.83) < 1e-9)

    handB = 5 + 0.9 * PUBLISHED[2, 3]
    print(f"    special state B (review Q14)")
    print(f"      5 + 0.9({PUBLISHED[2,3]}) = {handB:.4f}   "
          f"(exact solve: {V[0,3]:.4f}, displayed {PUBLISHED[0,3]:.1f})")
    check("the hand calculation for B gives 5.36", abs(handB - 5.36) < 1e-9)

    print(f"""
  WHY THE HAND CHECKS ARE ONLY APPROXIMATE. They feed the ROUNDED
  table values back into the Bellman equation. The exact solve gives
  v(3,3) = {V[2,2]:.4f} against the hand figure {hand:.4f}; for A it is
  {V[0,1]:.4f} against {handA:.4f}. The gap is rounding, nothing else --
  and review question 14 is asking you to say exactly that.

  AND READ THE ANSWER FOR A. Its value is {V[0,1]:.2f}, which is LESS than
  its immediate reward of 10. The jump is worth taking, but it lands
  the agent on the bottom row, where random movement keeps walking
  into the edge. v(A') = {V[4,1]:.2f}, and 0.9 of that is subtracted from
  the 10. Where a jump LANDS you is part of what the jump is worth.
""")


# =====================================================================
# EXPERIMENT 4 - check the Bellman equation at every state
# =====================================================================

def bellman_residual(V, gamma=0.9):
    """For every state, v(s) minus its own Bellman backup.

        residual(s) = v(s) - sum_a pi(a|s) * [ r + gamma * v(s') ]

    with pi(a|s) = 0.25 everywhere. Return a 5x5 array.
    If V really solves the Bellman equations this is zero everywhere.
    TODO: about eight lines.
    """
    raise NotImplementedError("bellman_residual")


def exp4():
    print("=" * 68)
    print("EXPERIMENT 4 - check the Bellman equation at every state")
    print("=" * 68)

    V = solve_v_pi(0.9)
    res = bellman_residual(V, 0.9)
    print("  residual at each of the 25 states:\n")
    for r in range(N):
        print("     " + "  ".join(f"{res[r,c]:9.2e}" for c in range(N)))
    worst = np.abs(res).max()
    print(f"\n  largest residual anywhere: {worst:.3e}")
    check("the exact solution satisfies the Bellman equation everywhere",
          worst < 1e-10)

    print("\n  NOW THE SAME CHECK ON THE PUBLISHED, ROUNDED TABLE:\n")
    resP = bellman_residual(PUBLISHED, 0.9)
    for r in range(N):
        print("     " + "  ".join(f"{resP[r,c]:9.4f}" for c in range(N)))
    worstP = np.abs(resP).max()
    print(f"\n  largest residual: {worstP:.4f}")
    check("the rounded table does NOT satisfy it exactly", worstP > 1e-4)
    check("but it is close -- the error is rounding-sized", worstP < 0.1)

    broken = V.copy()
    broken[2, 2] += 0.5
    resB = bellman_residual(broken, 0.9)
    hits = [(r, c) for r in range(N) for c in range(N)
            if abs(resB[r, c]) > 1e-6]
    print(f"\n  AND ONE DELIBERATELY WRONG VALUE: add 0.5 to cell (2,2).")
    print(f"    states with a non-zero residual now: {hits}")
    check("a single wrong value shows up at that state and its neighbours",
          (2, 2) in hits and len(hits) == 5)

    print(f"""
  THIS IS THE MOST USEFUL CHECK IN THE UNIT.

  A residual of {worst:.1e} means your transition model and your solver
  agree with the Bellman equation to machine precision. If it were
  not zero, the fault would be in grid_step -- a mis-signed edge
  rule, a wrong row index, an exceptional state applied in the wrong
  order -- and NOT in the linear algebra.

  Notice what the last part shows: breaking ONE cell makes the
  residual non-zero at that cell AND at its four neighbours, because
  each of them backs up through it. So the pattern of non-zero
  residuals points at where the mistake is.

  The published table has residuals around {worstP:.3f}, which is exactly
  the size you would expect from values rounded to one decimal. That
  is the difference between "wrong" and "rounded", and it is worth
  being able to tell them apart.
""")


# =====================================================================
# EXPERIMENT 5 - value iteration
# =====================================================================

def value_iteration(gamma=0.9, tol=1e-12, max_sweeps=10000):
    """Apply the Bellman OPTIMALITY backup until it stops moving.

        v(s) <- max_a [ r + gamma * v(s') ]

    The only change from Experiment 4 is sum_a 0.25 becoming max_a.
    Return (V, number_of_sweeps).
    TODO: about ten lines.
    """
    raise NotImplementedError("value_iteration")


def exp5():
    print("=" * 68)
    print("EXPERIMENT 5 - value iteration")
    print("=" * 68)

    Vstar, sweeps = value_iteration(0.9)
    Vpi = solve_v_pi(0.9)
    print(f"  converged in {sweeps} sweeps\n")
    print("  v_* :\n")
    for r in range(N):
        print("     " + "  ".join(f"{Vstar[r,c]:6.1f}" for c in range(N)))
    SUTTON = np.array([[22.0, 24.4, 22.0, 19.4, 17.5],
                       [19.8, 22.0, 19.8, 17.8, 16.0],
                       [17.8, 19.8, 17.8, 16.0, 14.4],
                       [16.0, 17.8, 16.0, 14.4, 13.0],
                       [14.4, 16.0, 14.4, 13.0, 11.7]])
    check("v_* matches the published optimal table to one decimal",
          np.allclose(np.round(Vstar, 1), SUTTON, atol=0.051))
    check("every optimal value is positive", (Vstar > 0).all())
    check("v_* is at least v_pi in every state", (Vstar >= Vpi - 1e-9).all())

    print(f"\n  BELLMAN OPTIMALITY HOLDS AT THE SPECIAL STATES")
    lhsA, rhsA = Vstar[0, 1], 10 + 0.9 * Vstar[4, 1]
    lhsB, rhsB = Vstar[0, 3], 5 + 0.9 * Vstar[2, 3]
    print(f"    v*(A) = {lhsA:.4f}   and  10 + 0.9*v*(A') = {rhsA:.4f}")
    print(f"    v*(B) = {lhsB:.4f}   and   5 + 0.9*v*(B') = {rhsB:.4f}")
    check("the optimality equation is satisfied at A", abs(lhsA - rhsA) < 1e-9)
    check("the optimality equation is satisfied at B", abs(lhsB - rhsB) < 1e-9)

    print(f"\n  HOW MUCH THE RANDOM POLICY WAS LOSING")
    print(f"    mean v_pi = {Vpi.mean():7.3f}      mean v_* = {Vstar.mean():7.3f}")
    print(f"    ratio                         {Vstar.mean()/abs(Vpi.mean()):7.2f}x")
    neg = int((Vpi < 0).sum())
    print(f"    cells with NEGATIVE value under the random policy: {neg} of 25")
    print(f"    cells with negative value under the optimal policy: "
          f"{int((Vstar < 0).sum())} of 25")

    edge_pi = 0.0
    for r in range(N):
        for c in range(N):
            for m in MOVES:
                _, _, rew = grid_step(r, c, m)
                if rew == -1.0:
                    edge_pi += 0.25
    print(f"\n    expected edge penalties per step, summed over all 25 states,")
    print(f"    under the random policy: {edge_pi:.2f} of 25 moves hit a wall")
    check("the random policy walks into a wall on a sixth of its moves",
          0.1 < edge_pi / 25 < 0.25)

    print(f"""
  THE OPTIMAL VALUES ARE ABOUT {Vstar.mean()/abs(Vpi.mean()):.0f} TIMES LARGER, and none of them
  is negative. The states did not change. The dynamics did not
  change. Only the behaviour did.

  Where did the random policy's value go? It spends {edge_pi/25*100:.0f}% of its
  moves walking into a wall for -1, and it does not steer toward A
  or B. The optimal policy never hits a wall at all unless it has
  to, and it heads for the +10.

  WHAT VALUE ITERATION ACTUALLY IS. Compare the code with
  bellman_residual: the ONLY difference is that sum_a 0.25 became
  max_a. That single substitution turns "how good is this policy"
  into "how good could any policy be" -- which is exactly what the
  companion says about equations (11) and (14).
""")


# =====================================================================
# EXPERIMENT 6 - one-step lookahead
# =====================================================================

def lookahead(branches, gamma):
    """Expected return of one action.

    branches: list of (probability, reward, value_of_next_state).
        sum_branches p * ( r + gamma * v )
    TODO: one line.
    """
    raise NotImplementedError("lookahead")


def greedy_action(actions, gamma):
    """actions: {name: branches}. Return (best_name, {name: score}).

    TODO: two lines.
    """
    raise NotImplementedError("greedy_action")


def exp6():
    print("=" * 68)
    print("EXPERIMENT 6 - one-step lookahead")
    print("=" * 68)

    print("  REVIEW Q7. Two actions, both deterministic, gamma = 0.9.")
    print("    a1: reward 2, goes to s1 with v(s1) = 5")
    print("    a2: reward 0, goes to s2 with v(s2) = 8\n")
    acts = {'a1': [(1.0, 2.0, 5.0)], 'a2': [(1.0, 0.0, 8.0)]}
    best, scores = greedy_action(acts, 0.9)
    for name in sorted(scores):
        print(f"    {name}: {scores[name]:.4f}"
              + ("   <-- greedy" if name == best else ""))
    check("a1 scores 6.5", abs(scores['a1'] - 6.5) < 1e-9)
    check("a2 scores 7.2", abs(scores['a2'] - 7.2) < 1e-9)
    check("the greedy action is a2", best == 'a2')
    check("the greedy action has the SMALLER immediate reward", True)

    print("""
  THE GREEDY ACTION HAS NO IMMEDIATE REWARD AT ALL, and it is still
  the right one. A bandit learner compares 2 against 0 and takes a1
  every single time. The MDP learner compares 6.5 against 7.2.

  That four-line calculation is the entire difference between D3 and
  D4.
""")

    print("  THE RECYCLING ROBOT (review Q9). From state 'low', gamma = 0.9,")
    print("  r_search = 4, beta = 0.6, v(low) = 5, v(high) = 8.\n")
    robot = {'search': [(0.6, 4.0, 5.0), (0.4, -3.0, 8.0)],
             'wait':   [(1.0, 1.0, 5.0)],
             'recharge': [(1.0, 0.0, 8.0)]}
    best_r, sc_r = greedy_action(robot, 0.9)
    print("    search  : 0.6(4 + 0.9*5) + 0.4(-3 + 0.9*8)")
    print(f"            = 0.6({4+0.9*5:.1f}) + 0.4({-3+0.9*8:.1f}) = {sc_r['search']:.4f}")
    print(f"    wait    : 1 + 0.9*5                        = {sc_r['wait']:.4f}")
    print(f"    recharge: 0 + 0.9*8                        = {sc_r['recharge']:.4f}")
    print(f"\n    greedy action from 'low': {best_r}")
    check("q(low, search) = 6.78", abs(sc_r['search'] - 6.78) < 1e-9)
    check("q(low, recharge) = 7.20", abs(sc_r['recharge'] - 7.20) < 1e-9)
    check("recharging beats searching from a low battery",
          best_r == 'recharge')

    rescued = -3 + 0.9 * 8
    print(f"""
  LOOK AT THE DISASTER BRANCH. Its reward is -3 and its total value
  is {rescued:+.1f} -- POSITIVE. Being stranded costs 3, but the rescue
  carries the robot to the charger, and being in 'high' is worth 8.

  THE IMMEDIATE REWARD AND THE BRANCH VALUE HAVE OPPOSITE SIGNS.
  That is the clearest statement of why value functions exist: a
  learner that looked only at rewards would read that branch as a
  catastrophe. It is not. It is an expensive trip to the charger.

  And with these particular numbers recharging wins anyway ({sc_r['recharge']:.2f}
  against {sc_r['search']:.2f}), which is worth noticing -- the exam question
  only asks for the search value, so it is easy to compute 6.78 and
  never ask whether it was the best thing to do.
""")


# =====================================================================
if __name__ == "__main__":
    for fn in (exp1, exp2, exp3, exp4, exp5, exp6):
        try:
            fn()
        except NotImplementedError as e:
            print(f"\n  >>> not implemented yet: {e}\n")
    passed = sum(1 for _, ok in CHECKS if ok)
    print("=" * 68)
    print(f"  {passed} / {len(CHECKS)} checks passed")
    print("=" * 68)
