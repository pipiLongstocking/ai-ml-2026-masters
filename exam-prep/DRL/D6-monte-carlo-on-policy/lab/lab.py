"""
D6 -- Monte Carlo Methods: On-Policy.   GUIDED LAB
=================================================

Six experiments.  Each one reproduces a number from the companion, so every
check tells you whether YOUR implementation agrees with the notes.

Fill in each  # TODO  and run:      python3 lab.py
Stuck on one?  Open solution.py, read that ONE function, come back.

Nothing here needs numpy.  Everything is plain Python and plain arithmetic,
because the whole point of Monte Carlo is that there is no clever step.
"""
from collections import defaultdict

PASS = FAIL = 0


def check(label, got, want, tol=5e-3):
    global PASS, FAIL
    ok = (abs(got - want) <= tol) if isinstance(want, (int, float)) else (got == want)
    PASS, FAIL = PASS + ok, FAIL + (not ok)
    g = f"{got:.4f}" if isinstance(got, float) else repr(got)
    w = f"{want:.4f}" if isinstance(want, float) else repr(want)
    print(f"   [{'PASS' if ok else 'FAIL'}]  {label:<46} got {g:>12}   want {w:>12}")


def banner(n, title):
    print(f"\n{'='*74}\n  EXPERIMENT {n}:  {title}\n{'='*74}")


# =============================================================================
# EXPERIMENT 1 -- returns, computed backward
# =============================================================================
# The whole of Monte Carlo rests on one line:
#
#       G <- gamma * G + R_{t+1}
#
# applied from the END of the episode toward the start.  It works because
# G_t = R_{t+1} + gamma*G_{t+1}, so each return costs one multiply and one add
# instead of a fresh sum.
#
# rewards[t] means R_{t+1}: the reward collected on the way OUT of S_t.

def returns_backward(rewards, gamma):
    """Return a list of G_t, one per t, same length as rewards."""
    out = [0.0] * len(rewards)
    G = 0.0
    # TODO: loop t from len(rewards)-1 down to 0,
    #       set G = gamma*G + rewards[t], and store it in out[t].
    return out


def returns_direct(rewards, gamma):
    """The definition, summed directly.  Used only to check the fast version."""
    out = []
    for t in range(len(rewards)):
        # TODO: sum gamma**k * rewards[t+k] for k = 0 .. len(rewards)-t-1
        out.append(0.0)
    return out


def experiment_1():
    banner(1, "returns, computed backward")
    print("""
  Review question 2 gives R = 2, -1, 5 with gamma = 0.9.  By hand:

      G = 2 + 0.9(-1) + 0.81(5) = 2 - 0.9 + 4.05 = 5.15

  Note the exponent: R_{t+1} carries gamma^0, NOT gamma^1.  Getting that
  wrong is the most common slip in the whole unit, and it costs you every
  subsequent number.
""")
    G = returns_backward([2, -1, 5], 0.9)
    check("Q2: G_t for R = 2, -1, 5 at gamma = 0.9", G[0], 5.15)
    check("      G_{t+1}", G[1], 3.5)
    check("      G_{t+2}", G[2], 5.0)

    print("""
  Now the check that matters: the fast backward scan and the slow direct
  sum must agree EXACTLY on an episode long enough that a bug would show.
""")
    rw = [1, -2, 0, 3, -1, 0, 0, 5, -1, 2, 0, 7]
    a, b = returns_backward(rw, 0.85), returns_direct(rw, 0.85)
    worst = max(abs(x - y) for x, y in zip(a, b)) if a and b else 99
    check("backward scan == direct definition (12 steps)", worst, 0.0, tol=1e-12)

    print(f"""
  G_0 over that episode = {a[0]:.4f}, G_11 = {a[-1]:.4f}.

  WHY THE LAST ONE IS JUST THE REWARD: nothing follows it, so G_T-1 = R_T.
  That is where the backward scan starts, and it is the only return you can
  write down without knowing anything else.
""")


# =============================================================================
# EXPERIMENT 2 -- the five-state grid
# =============================================================================
GRID_EPISODES = [
    (['B', 'C', 'D'], [-1, -1, 10]),
    (['B', 'C', 'D'], [-1, -1, 10]),
    (['E', 'C', 'A'], [-1, -1, -10]),
    (['E', 'C', 'D'], [-1, -1, 10]),
]


def first_visit_returns(states, rewards, gamma):
    """{state: G} using only the EARLIEST occurrence of each state.

    Careful: 'earliest' means earliest in the EPISODE, not the first one the
    backward scan happens to meet.
    """
    G = returns_backward(rewards, gamma)
    out = {}
    # TODO: walk t FORWARD through states; the first time you see a state,
    #       record out[state] = G[t].  Skip it if already recorded.
    return out


def experiment_2():
    banner(2, "the five-state grid, gamma = 1")
    print("""
  Four episodes, no discounting.  With gamma = 1 a return is just a sum of
  rewards, so every number here reads as a sentence: the terminal reward,
  minus one for each step you had to walk to reach it.
""")
    R = defaultdict(list)
    hist = []
    for i, (st, rw) in enumerate(GRID_EPISODES, 1):
        fv = first_visit_returns(st, rw, 1.0)
        for s, g in fv.items():
            R[s].append(g)
        V = {s: sum(v) / len(v) for s, v in R.items()}
        hist.append(V)
        shown = "  ".join(f"{s}={V[s]:6.2f}" if s in V else f"{s}=     -"
                          for s in "ABCDE")
        print(f"    after ep{i}:  {shown}")

    check("ep1  G(B)", hist[0].get('B', 0), 8.0)
    check("ep1  G(C)", hist[0].get('C', 0), 9.0)
    check("ep1  G(D)", hist[0].get('D', 0), 10.0)
    check("ep3  V(C) = (9+9-11)/3", hist[2].get('C', 0), 2.3333)
    check("ep3  V(E)", hist[2].get('E', 0), -12.0)
    check("ep4  V(C) = (9+9-11+9)/4", hist[3].get('C', 0), 4.0)
    check("ep4  V(E) = (-12+8)/2", hist[3].get('E', 0), -2.0)
    check("ep4  V(B)  (never saw the bad exit)", hist[3].get('B', 0), 8.0)

    print(f"""
  V(C) went 9.00 -> 9.00 -> 2.33 -> 4.00.

  THAT SWING IS NOT A BUG. It is the honest report of a state from which
  both endings are reachable, after a run of episodes that had only shown
  one of them.  C's returns are {list(R['C'])}.

  AND NOW THE QUESTION WORTH ASKING: which estimate here do you trust LEAST?

  Not V(C) = 4.  V(B) = 8.  B was only ever seen walking to the good exit,
  so its list is [8, 8] with no spread at all -- confident and uninformed.
  C at least knows that two things can happen.
""")


# =============================================================================
# EXPERIMENT 3 -- first-visit against every-visit
# =============================================================================
REPEAT_EPISODES = [
    (['A','B','C','B','D','C','E','D','E','G'], [-1, 0,-1, 0, 2, 0,-1, 0, 0,10]),
    (['A','C','B','C','D','E','D','B','E','G'], [ 0,-1, 0, 0, 2, 0, 0,-1, 0,10]),
    (['B','A','B','C','D','C','E','D','E','G'], [-1, 0, 0,-1, 2, 0, 0, 0, 0,10]),
    (['C','B','C','B','A','D','E','D','E','G'], [-1, 0,-1, 0, 0, 2, 0, 0, 0,10]),
    (['A','B','D','B','C','E','D','E','C','G'], [-1, 0, 2, 0,-1, 0, 0, 0, 0,10]),
]


def every_visit_returns(states, rewards, gamma):
    """{state: [G, ...]} using EVERY occurrence."""
    G = returns_backward(rewards, gamma)
    out = defaultdict(list)
    # TODO: for every t, append G[t] to out[states[t]].  No skipping at all.
    return dict(out)


def experiment_3():
    banner(3, "first-visit against every-visit, gamma = 0.9")
    print("""
  Five episodes, every one of which revisits something.  B, C, D and E are
  each visited exactly twice per episode; A and G are visited once.

  That makes this the cleanest possible demonstration of the difference.
""")
    FV, EV = defaultdict(list), defaultdict(list)
    for st, rw in REPEAT_EPISODES:
        for s, g in first_visit_returns(st, rw, 0.9).items():
            FV[s].append(g)
        for s, gs in every_visit_returns(st, rw, 0.9).items():
            EV[s].extend(gs)

    print(f"    {'state':<7}{'first-visit':>13}{'every-visit':>14}{'gap':>9}{'n':>12}")
    print("    " + "-" * 55)
    for s in "ABCDEG":
        f = sum(FV[s]) / len(FV[s]) if FV[s] else 0
        e = sum(EV[s]) / len(EV[s]) if EV[s] else 0
        print(f"    {s:<7}{f:13.4f}{e:14.4f}{e-f:9.4f}{len(FV[s]):7d} vs{len(EV[s]):3d}")

    def fv(s): return sum(FV[s]) / len(FV[s]) if FV[s] else 0
    def ev(s): return sum(EV[s]) / len(EV[s]) if EV[s] else 0
    check("first-visit V(A)", fv('A'), 4.63)
    check("first-visit V(B)", fv('B'), 4.73)
    check("first-visit V(C)", fv('C'), 4.65)
    check("first-visit V(D)", fv('D'), 7.34)
    check("first-visit V(E)", fv('E'), 6.64)
    check("every-visit  V(B)", ev('B'), 5.40)
    check("every-visit  V(C)", ev('C'), 5.62)
    check("every-visit  V(D)", ev('D'), 7.47)
    check("every-visit  V(E)", ev('E'), 7.73)
    check("A agrees exactly (never repeats)", abs(fv('A') - ev('A')), 0.0, tol=1e-12)
    check("G agrees exactly (never repeats)", abs(fv('G') - ev('G')), 0.0, tol=1e-12)
    check("every-visit used 10 returns for B", len(EV['B']), 10)
    check("every-visit used  5 returns for A", len(EV['A']), 5)

    print(f"""
  EVERY-VISIT IS HIGHER WHEREVER THEY DIFFER, and never by accident.

  In these episodes the repeat visit always comes LATER, and later means
  closer to the +10 at G and less discounted.  So every-visit's extra
  samples are systematically optimistic ones.

  The largest gap is E, at {ev('E')-fv('E'):+.2f}: E's second visit is usually two
  steps from G, worth about 0.81 x 10 = 8.1, while its first is in the sixes.

  AND NOTICE WHAT FIRST-VISIT IS BUYING with the data it throws away.  The
  second return for B is a TAIL of the same episode as the first -- the same
  rewards, discounted.  They are not two independent samples, and the law of
  large numbers wants independent samples.
""")


# =============================================================================
# EXPERIMENT 4 -- the line world under control
# =============================================================================
LINE = [
    [('x','R',0), ('y','R',0), ('z','Exit',10)],
    [('x','L',0), ('w','Exit',-100)],
    [('y','L',0), ('x','R',0), ('y','R',0), ('z','Exit',10)],
    [('x','R',0), ('y','L',0), ('x','R',0), ('y','R',0), ('z','Exit',10)],
]


def first_visit_pair_returns(traj, gamma):
    """traj = [(s, a, r), ...]  ->  [(s, a, G), ...] for first visits to PAIRS.

    THE TRAP: (y,L) and (y,R) are DIFFERENT pairs.  Visiting y twice with
    two different actions gives TWO first visits, not one.
    """
    G = returns_backward([r for _, _, r in traj], gamma)
    seen, out = set(), []
    # TODO: walk t forward; if (s,a) is not in seen, add it and append
    #       (s, a, G[t]) to out.
    return out


def experiment_4():
    banner(4, "the line world under control, gamma = 0.9")
    print("""
  Four states w, x, y, z.  The left terminal pays -100, the right pays +10.
  Only x and y have a choice.  Watch what the four episodes do to Q(x,R).
""")
    R = defaultdict(list)
    for i, traj in enumerate(LINE, 1):
        got = first_visit_pair_returns(traj, 0.9)
        for s, a, g in got:
            R[(s, a)].append(g)
        pairs = ", ".join(f"({s},{a})={g:.3f}" for s, a, g in got)
        print(f"    ep{i}:  {pairs}")

    Q = {k: sum(v) / len(v) for k, v in R.items()}
    print()
    for k in sorted(Q):
        print(f"      Q{k} = {Q[k]:9.4f}    returns {[round(x,3) for x in R[k]]}")

    check("Q(z,Exit)", Q.get(('z','Exit'), 0), 10.0)
    check("Q(y,R)", Q.get(('y','R'), 0), 9.0)
    check("Q(y,L)  = 0.9^3 x 10", Q.get(('y','L'), 0), 7.29)
    check("Q(x,L)  = 0.9 x (-100)", Q.get(('x','L'), 0), -90.0)
    check("Q(w,Exit)", Q.get(('w','Exit'), 0), -100.0)
    check("Q(x,R)  = (8.1+8.1+6.561)/3", Q.get(('x','R'), 0), 7.587, tol=1e-6)
    check("ep3 appended BOTH (y,L) and (y,R)", len(first_visit_pair_returns(LINE[2], 0.9)), 4)
    check("ep4 skipped the SECOND (x,R)", len(first_visit_pair_returns(LINE[3], 0.9)), 4)

    ev = []
    for traj in LINE:
        G = returns_backward([r for _, _, r in traj], 0.9)
        ev += [G[t] for t, (s, a, _) in enumerate(traj) if (s, a) == ('x','R')]
    print(f"""
  Q(x,R) FELL from 8.1 to {Q.get(('x','R'),0):.3f} over these four episodes,
  and the policy did not change once.  Both halves matter.

  THE FALL IS HONEST.  Under an eps-soft policy the agent sometimes wanders
  y -> x before heading right, and that wandering really does cost discount.
  Q(x,R) is converging to the value of R under THIS EXPLORATORY POLICY --
  not under the optimal one.  That gap is the price of being on-policy, and
  escaping it is what off-policy learning (D7) is for.

  THE EVERY-VISIT ANSWER would have been {sum(ev)/len(ev):.4f}, from {len(ev)} returns
  {[round(x,3) for x in ev]} instead of 3.  The extra 8.1 is the second
  (x,R) in episode 4 -- a perfectly valid return that first-visit discards.
""")


# =============================================================================
# EXPERIMENT 5 -- epsilon-greedy
# =============================================================================
def eps_greedy(Q, s, actions, eps):
    """Equation (5): return ({action: probability}, greedy_action).

    The greedy action gets  1 - eps + eps/|A|.
    Every other action gets eps/|A|.

    That extra eps/|A| on the greedy action is the part everybody forgets:
    the random branch sometimes picks the greedy action too.
    """
    if len(actions) == 1:
        return {actions[0]: 1.0}, actions[0]
    best = max(actions, key=lambda a: Q.get((s, a), float('-inf')))
    k = len(actions)
    probs = {}
    # TODO: fill probs[a] for every a in actions, using best, eps and k.
    return probs, best


def experiment_5():
    banner(5, "epsilon-greedy improvement")
    print("""
  Read equation (5) as a two-stage lottery:

      with probability 1 - eps   take the greedy action
      with probability eps       pick UNIFORMLY among all actions

  The greedy action is in that second lottery too, which is where its extra
  eps/|A| comes from.  Writing 1 - eps alone is the classic lost mark --
  and it is instantly caught by checking that the probabilities sum to 1.
""")
    p, b = eps_greedy({}, 's', ['a1'] + ['a%d' % i for i in range(2, 5)], 0.2)
    check("Q10: |A|=4, eps=0.2, greedy", p.get(b, 0), 0.85)
    check("Q10: each nongreedy", p.get('a2' if b != 'a2' else 'a3', 0), 0.05)
    check("Q10: sums to 1", sum(p.values()), 1.0, tol=1e-12)

    Q = {('s','a1'): 4.0, ('s','a2'): 6.0, ('s','a3'): 5.0}
    p, b = eps_greedy(Q, 's', ['a1','a2','a3'], 0.3)
    check("Q11: greedy action is a2", b, 'a2')
    check("Q11: pi(a2) = 1-0.3+0.1", p.get('a2', 0), 0.8)
    check("Q11: pi(a1)", p.get('a1', 0), 0.1)
    check("Q11: pi(a3)", p.get('a3', 0), 0.1)
    check("Q11: sums to 1", sum(p.values()), 1.0, tol=1e-12)

    p1, _ = eps_greedy(Q, 's', ['a1','a2','a3'], 0.0)
    check("eps=0 is fully greedy", p1.get('a2', 0), 1.0)
    p2, _ = eps_greedy(Q, 's', ['a1','a2','a3'], 1.0)
    check("eps=1 is uniform (1/3 each)", p2.get('a2', 0), 1/3, tol=1e-12)
    p3, _ = eps_greedy({}, 'w', ['Exit'], 0.2)
    check("a state with ONE action: pi = 1 regardless of eps", p3.get('Exit', 0), 1.0)

    print(f"""
  LOOK AT Q11 AGAIN.  Q = 4.0, 6.0, 5.0, and the improved policy is
  0.1, 0.8, 0.1.  a3 is worth a whole point more than a1 and gets exactly
  the same probability.

  eps-greedy only separates THE BEST from THE REST.  It is completely blind
  to how close the runner-up was -- which means it explores a mildly
  suboptimal action and a catastrophic one at precisely the same rate.
  In the line world it probes L at y (costing 1.71) and L at x (costing
  97.59) with the same 0.1.
""")


# =============================================================================
# EXPERIMENT 6 -- grid control
# =============================================================================
GRID_CONTROL = [
    [('B','E',-1), ('C','E',-1), ('D','Exit', 10)],
    [('E','N',-1), ('C','N',-1), ('A','Exit',-10)],
    [('E','N',-1), ('C','E',-1), ('D','Exit', 10)],
    [('B','E',-1), ('C','E',-1), ('D','Exit', 10)],
]
ACTIONS = {'C': ['E','N'], 'B': ['E'], 'E': ['N'], 'D': ['Exit'], 'A': ['Exit']}


def experiment_6():
    banner(6, "grid control, gamma = 0.9, eps = 0.2")
    print("""
  Same five-state grid, now with a decision at C: E toward the +10, or N
  toward the -10.  Everywhere else there is only one displayed action.
""")
    R = defaultdict(list)
    Q, pol = {}, {}
    for i, traj in enumerate(GRID_CONTROL, 1):
        got = first_visit_pair_returns(traj, 0.9)
        for s, a, g in got:
            R[(s, a)].append(g)
            Q[(s, a)] = sum(R[(s, a)]) / len(R[(s, a)])
            pol[s], _ = eps_greedy(Q, s, ACTIONS[s], 0.2)
        pc = pol.get('C', {})
        pcs = f"pi(E|C)={pc.get('E',0):.2f} pi(N|C)={pc.get('N',0):.2f}" if pc else "C not yet visited"
        print(f"    ep{i}:  " + ", ".join(f"({s},{a})={g:.2f}" for s, a, g in got)
              + f"      {pcs}")

    print()
    for k in sorted(Q):
        print(f"      Q{k} = {Q[k]:8.2f}    returns {[round(x,2) for x in R[k]]}")

    check("Q(C,E)  = (8+8+8)/3", Q.get(('C','E'), 0), 8.0)
    check("Q(C,N)", Q.get(('C','N'), 0), -10.0)
    check("Q(B,E)  = (6.2+6.2)/2", Q.get(('B','E'), 0), 6.2)
    check("Q(E,N)  = (-10+6.2)/2", Q.get(('E','N'), 0), -1.9)
    check("pi(E|C) = 1-0.2+0.1", pol.get('C', {}).get('E', 0), 0.9)
    check("pi(N|C) = 0.2/2", pol.get('C', {}).get('N', 0), 0.1)

    print("""
  Q(E,N) = -1.90 IS THE MOST INSTRUCTIVE NUMBER HERE, because N is the only
  action available at E.  The agent has no choice at E at all.

  So what is -1.90 measuring?  Not the quality of a decision -- there is no
  decision.  It is measuring what happens DOWNSTREAM, at C, where there is
  one.  Half the episodes from E went on to the +10, half to the -10.
""")
    extra = [[('E','N',-1), ('C','E',-1), ('D','Exit',10)]] * 20
    for traj in extra:
        for s, a, g in first_visit_pair_returns(traj, 0.9):
            R[(s, a)].append(g)
            Q[(s, a)] = sum(R[(s, a)]) / len(R[(s, a)])
    check("after 20 more good episodes, Q(E,N) climbs", Q.get(('E','N'), 0) > -1.9, True)
    print(f"""  Twenty more episodes in which C chooses E, and Q(E,N) has climbed from
  -1.90 to {Q.get(('E','N'),0):.4f}, heading for 6.2.

  AN ACTION-VALUE IN A STATE WITH NO CHOICE is a thermometer for the policy
  further down the road.  Nothing about E changed; the policy at C did.
""")


# =============================================================================
if __name__ == "__main__":
    print(__doc__)
    for f in (experiment_1, experiment_2, experiment_3,
              experiment_4, experiment_5, experiment_6):
        try:
            f()
        except Exception as e:
            print(f"\n  !! {f.__name__} raised {type(e).__name__}: {e}")
            print("     (that usually means a TODO is still empty)")
    print(f"\n{'='*74}\n  {PASS} passed, {FAIL} failed, {PASS+FAIL} checks total\n{'='*74}")
    if FAIL == 0 and PASS > 0:
        print("""
  ALL CHECKS PASS.  What you have just built, in about 120 lines:

    * the backward scan, verified against the definition
    * first-visit and every-visit prediction
    * first-visit CONTROL over state-action PAIRS
    * the eps-greedy improvement step

  That is the complete on-policy Monte Carlo algorithm.  There is no
  approximation anywhere except the averaging itself -- which is the whole
  idea.

  THE ONE THING STILL MISSING: every episode here was handed to you.  A real
  agent generates each episode by SAMPLING from the policy its own previous
  episode produced.  Add that loop and you have an agent that learns.
""")
