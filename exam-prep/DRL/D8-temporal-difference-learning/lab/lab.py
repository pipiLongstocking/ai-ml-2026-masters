"""
DRL D8 - Temporal-Difference Learning : guided lab
===================================================

Six experiments. Fill in each TODO, run `python3 lab.py`, and the checks tell
you whether your function reproduces the numbers in the companion.

Everything here is checked against the lecture notes, so a PASS means you have
reproduced the course's own worked example exactly.

    python3 lab.py            # run the checks
    python3 lab.py --solution # run with the reference answers
"""
import sys
import random

USE_SOLUTION = "--solution" in sys.argv
if USE_SOLUTION:
    import solution

GAMMA = 0.9

# the line world from section 3.5 : x -> y -> z, entering z gives -100
LINE_EP = [('x', 0, 'y'), ('y', -100, None)]

# the Q4 trajectory : s0 -1-> s1 -(-2)-> s2 -5-> T
TRAJ = [('s0', 1, 's1'), ('s1', -2, 's2'), ('s2', 5, None)]

# the random walk : states 0..4 are A..E, terminal on either side
WALK_NAMES = "ABCDE"
WALK_TRUE = [(i + 1) / 6 for i in range(5)]

# the certainty-equivalence dataset from section 6
CE_EPISODES = (
    [[('A', 0, 'B'), ('B', 0, None)]]
    + [[('B', 1, None)]] * 6
    + [[('B', 0, None)]]
)


# ============================================================ EXPERIMENT 1
def td_error(R, V_next, V_cur, gamma):
    """The one-step TD error.

    delta = R + gamma * V(S') - V(S).

    V_next is already 0 when S' is terminal, so you do not handle that here.
    """
    if USE_SOLUTION:
        return solution.td_error(R, V_next, V_cur, gamma)
    # TODO: one line.
    return None


def td0_episode(V, transitions, gamma, alpha):
    """Run ONLINE TD(0) over one episode, updating V in place.

    transitions is a list of (state, reward, next_state); next_state is None
    when the episode terminates on that step, and a terminal state has value 0.

    Return a list of (state, target, delta, new_value), one per transition.

    ONLINE means each update happens immediately, so a later transition in the
    SAME episode sees the values changed by the earlier ones.
    """
    if USE_SOLUTION:
        return solution.td0_episode(V, transitions, gamma, alpha)
    # TODO: for each transition, build the target, take the error,
    #       move V[s] by alpha * delta, and record the row.
    return None


# ============================================================ EXPERIMENT 2
def mc_returns(rewards, gamma):
    """G[t] for every t, by one BACKWARD scan: G <- gamma*G + R[t]."""
    if USE_SOLUTION:
        return solution.mc_returns(rewards, gamma)
    # TODO: start from G = 0 at the end and walk backwards.
    return None


def td_error_sum(deltas, gamma, t):
    """sum over k >= t of gamma^(k-t) * delta_k."""
    if USE_SOLUTION:
        return solution.td_error_sum(deltas, gamma, t)
    # TODO: one comprehension.
    return None


# ============================================================ EXPERIMENT 3
def random_walk_episode(rng, start=2, n=5):
    """One episode of the 5-state random walk.

    From each nonterminal state go left or right with probability 1/2.
    Reward is 0 everywhere EXCEPT entering the right terminal, which gives 1.

    Return a list of (state, reward, next_state), next_state None at a terminal.
    """
    if USE_SOLUTION:
        return solution.random_walk_episode(rng, start, n)
    # TODO: step until you leave [0, n-1]. Use rng.random() < 0.5 for left.
    return None


def rms_error(V, true):
    """Root-mean-square error between a list of estimates and the true values."""
    if USE_SOLUTION:
        return solution.rms_error(V, true)
    # TODO: sqrt of the mean squared difference.
    return None


# ============================================================ EXPERIMENT 4
def batch_td(episodes, states, gamma, alpha=0.01, sweeps=2000):
    """Sweep a FIXED set of episodes with TD(0) until the values stop moving.

    Accumulate every increment over one whole sweep, THEN apply them together.
    That is what makes it a batch method: within a sweep, the targets all use
    the same V.

    Start every value at 0 and return the dict of converged values.
    """
    if USE_SOLUTION:
        return solution.batch_td(episodes, states, gamma, alpha, sweeps)
    # TODO: outer loop over sweeps; inner loop accumulating alpha*delta per
    #       state into an increment dict; apply at the end of the sweep.
    return None


def batch_mc(episodes, states, gamma):
    """Every-visit Monte Carlo: average the observed return from each state."""
    if USE_SOLUTION:
        return solution.batch_mc(episodes, states, gamma)
    # TODO: compute mc_returns for each episode and average per state.
    return None


# ============================================================ EXPERIMENT 5
def sarsa_target(R, Q_next_sa, gamma):
    """R + gamma * Q(S', A') -- the action ACTUALLY selected next."""
    if USE_SOLUTION:
        return solution.sarsa_target(R, Q_next_sa, gamma)
    # TODO: one line.
    return None


def qlearning_target(R, Q_next_row, gamma):
    """R + gamma * max_a Q(S', a) -- the GREEDY continuation."""
    if USE_SOLUTION:
        return solution.qlearning_target(R, Q_next_row, gamma)
    # TODO: one line.
    return None


def expected_sarsa_target(R, Q_next_row, probs, gamma):
    """R + gamma * sum_a pi(a|S') Q(S', a) -- the policy EXPECTATION."""
    if USE_SOLUTION:
        return solution.expected_sarsa_target(R, Q_next_row, probs, gamma)
    # TODO: one line.
    return None


def eps_greedy_probs(Q_row, eps):
    """Action probabilities of an epsilon-greedy policy over one row.

    Every action gets eps/n; the greedy one additionally gets (1 - eps).
    """
    if USE_SOLUTION:
        return solution.eps_greedy_probs(Q_row, eps)
    # TODO: find the argmax, then build the list.
    return None


# ============================================================ EXPERIMENT 6
def expected_max_of_noise(n_actions, sd, trials, seed=0):
    """E[max of n unbiased N(0, sd) estimates] -- the maximization bias.

    Use random.Random(seed) and rng.gauss(0, sd). All TRUE values are 0, so
    whatever this returns above 0 is pure bias.
    """
    if USE_SOLUTION:
        return solution.expected_max_of_noise(n_actions, sd, trials, seed)
    # TODO: average the max of n draws, over `trials` repetitions.
    return None


def double_q_target(R, Q_sel_row, Q_eval_row, gamma):
    """One table SELECTS the argmax; the OTHER supplies the value.

    Return (target, a_star).
    """
    if USE_SOLUTION:
        return solution.double_q_target(R, Q_sel_row, Q_eval_row, gamma)
    # TODO: argmax over Q_sel_row, then index Q_eval_row with it.
    return None


# ================================================================== CHECKS
PASS = FAIL = 0


def check(label, got, want, tol=1e-9):
    global PASS, FAIL
    ok = got is not None and abs(got - want) <= tol
    if ok:
        PASS += 1
        print(f"   PASS   {label:<52} {got:>12.6f}")
    else:
        FAIL += 1
        shown = "None" if got is None else f"{got:.6f}"
        print(f"   FAIL   {label:<52} {shown:>12}  want {want:.6f}")
    return ok


def head(n, title):
    print(f"\n{'=' * 74}\n  EXPERIMENT {n} -- {title}\n{'=' * 74}")


# ---------------------------------------------------------------- run them
head(1, "the TD error, and a penalty travelling backwards")
print("""
  The line world: x -> y -> z. Entering z gives -100 and ends the episode.
  gamma = 0.9, alpha = 0.5, and both values start at 0.

  Watch WHICH state learns, and when.
""")
V = {'x': 0.0, 'y': 0.0}
tr = td0_episode(V, LINE_EP, 0.9, 0.5)
if tr:
    print(f"   {'transition':<14}{'target':>10}{'delta':>10}{'new value':>12}")
    for (s, tgt, d, nv), (_, R, sp) in zip(tr, LINE_EP):
        arrow = f"{s} -> {sp if sp else 'z (term)'}"
        print(f"   {arrow:<14}{tgt:>10.2f}{d:>10.2f}{nv:>12.2f}")
check("delta on x -> y (both values still 0)", td_error(0, 0.0, 0.0, 0.9), 0.0)
check("delta on y -> z (terminal, R = -100)", td_error(-100, 0.0, 0.0, 0.9), -100.0)
check("V(x) after the episode  (it does NOT move)", V['x'] if tr else None, 0.0)
check("V(y) after the episode", V['y'] if tr else None, -50.0)
print("""
  V(x) did not move AT ALL. The target at x was built from V(y), which was
  still 0 when that transition was processed.

  Now let a LATER episode take the same x -> y step, with V(y) = -50:
""")
V2 = {'x': 0.0, 'y': -50.0}
tr2 = td0_episode(V2, [('x', 0, 'y')], 0.9, 0.5)
if tr2:
    print(f"   target = {tr2[0][1]:.2f},  delta = {tr2[0][2]:.2f},  "
          f"V(x) = {tr2[0][3]:.2f}")
check("V(x) on the LATER visit", V2['x'] if tr2 else None, -22.5)
print("""
  THAT is bootstrapping. The -100 reached y in the episode where it happened,
  and reached x one visit later -- one state per visit, no further.
""")

head(2, "the Monte Carlo error IS a sum of TD errors")
print("""
  Trajectory: s0 -(1)-> s1 -(-2)-> s2 -(5)-> T,  gamma = 0.9,
  with V(s0)=2, V(s1)=3, V(s2)=1 HELD FIXED.

  The identity   G_t - V(S_t) = sum_k gamma^(k-t) delta_k   is exact only
  while V is held fixed. Here it is, checked.
""")
Vf = {'s0': 2.0, 's1': 3.0, 's2': 1.0}
rewards = [r for (_, r, _) in TRAJ]
G = mc_returns(rewards, GAMMA)
if G:
    print(f"   returns:   G(s0) = {G[0]:.4f}   G(s1) = {G[1]:.4f}   "
          f"G(s2) = {G[2]:.4f}")
    check("G(s0)", G[0], 3.25)
    check("G(s1)", G[1], 2.50)
    check("G(s2)", G[2], 5.00)
deltas = []
for (s, R, sp) in TRAJ:
    deltas.append(td_error(R, 0.0 if sp is None else Vf[sp], Vf[s], GAMMA))
if all(d is not None for d in deltas):
    print(f"   TD errors: d0 = {deltas[0]:+.4f}   d1 = {deltas[1]:+.4f}   "
          f"d2 = {deltas[2]:+.4f}")
    check("delta_0", deltas[0], 1.7)
    check("delta_1", deltas[1], -4.1)
    check("delta_2", deltas[2], 4.0)
    print()
    for t, s in enumerate(['s0', 's1', 's2']):
        lhs = G[t] - Vf[s]
        rhs = td_error_sum(deltas, GAMMA, t)
        if rhs is not None:
            print(f"   t={t}:  G - V = {lhs:+.6f}   sum of discounted deltas"
                  f" = {rhs:+.6f}")
            check(f"the identity holds at t={t}", rhs, lhs)
print("""
  Every intermediate V term cancelled. That is why the two sides agree to the
  last decimal -- it is an algebraic identity, not an approximation.
""")

head(3, "the random walk, and what a step size costs")
print("""
  Five states A..E between two terminals. All rewards 0 except entering the
  RIGHT terminal, which gives 1. So the true value of a state is just the
  probability of eventually exiting right:  1/6, 2/6, 3/6, 4/6, 5/6.

  Start every estimate at 0.5 -- exactly right for C, wrong for the rest.
""")
print("   true values: " + "   ".join(
    f"{nm} = {WALK_TRUE[i]:.4f}" for i, nm in enumerate(WALK_NAMES)))
print("""
  First, the notes' own episode:  C -> B -> A -> left terminal, alpha = 0.1.
""")
Vw = [0.5] * 5
notes_ep = [(2, 0.0, 1), (1, 0.0, 0), (0, 0.0, None)]
Vd = {i: 0.5 for i in range(5)}
trw = td0_episode(Vd, notes_ep, 1.0, 0.1)
if trw:
    for (s, tgt, d, nv) in trw:
        print(f"   {WALK_NAMES[s]} :  target = {tgt:.3f},  delta = {d:+.3f},"
              f"  V = {nv:.3f}")
check("V(C) is unchanged", Vd[2] if trw else None, 0.5)
check("V(B) is unchanged", Vd[1] if trw else None, 0.5)
check("V(A) moved", Vd[0] if trw else None, 0.45)
print("""
  ONLY V(A) moved. The first two transitions joined states whose estimates
  were EQUAL, so there was no discrepancy to report. Information enters this
  chain only at a terminal, where the value is actually known.

  Now three step sizes, measured at four points along the way.
""")
if random_walk_episode(random.Random(0)) is not None and rms_error([0.5] * 5, WALK_TRUE):
    ALPHAS = (0.05, 0.15, 0.5)
    MARKS = (5, 10, 25, 100)
    table = {}
    for al in ALPHAS:
        errs = [[] for _ in MARKS]
        for run in range(120):
            rng = random.Random(500 + run)
            Vr = [0.5] * 5
            done = 0
            for mi, upto in enumerate(MARKS):
                while done < upto:
                    for (s, R, sp) in random_walk_episode(rng):
                        nxt = 0.0 if sp is None else Vr[sp]
                        Vr[s] += al * (R + nxt - Vr[s])
                    done += 1
                errs[mi].append(rms_error(Vr, WALK_TRUE))
        table[al] = [sum(e) / len(e) for e in errs]
    print("   RMS error, averaged over 120 runs:\n")
    print("        episodes" + "".join(f"{m:>12}" for m in MARKS))
    for al in ALPHAS:
        row = table[al]
        best = [i for i in range(len(MARKS))
                if row[i] == min(table[a][i] for a in ALPHAS)]
        cells = "".join(f"{v:>11.4f}" + ("*" if i in best else " ")
                        for i, v in enumerate(row))
        print(f"   alpha = {al:<5}" + cells)
    print("                                            (* = best at that column)")
    print("""
  THE STAR MARKS THE BEST ALPHA IN EACH COLUMN. FOLLOW IT ACROSS.

  At 5 episodes the LARGEST step size wins. At 100 it is the WORST of the
  three, and the smallest wins. The ranking does not just narrow -- it
  completely inverts.

  That is the step-size trade-off, and it is why "use a small alpha" is only
  half an answer. A large alpha reacts fast and then refuses to settle; a
  small one crawls and then lands. Which you want depends entirely on how
  much data you are going to get.
""")

head(4, "what TD converges to on a FIXED dataset")
print("""
  The certainty-equivalence example. State A always moves to B with reward 0.
  From B the terminal reward is sometimes 1 and sometimes 0. The data:

     1 episode   A -0-> B -0-> T
     6 episodes  B -1-> T
     1 episode   B -0-> T

  Both methods see the same 8 episodes. Sweep each to convergence, gamma = 1.
""")
bt = batch_td(CE_EPISODES, ['A', 'B'], 1.0)
bm = batch_mc(CE_EPISODES, ['A', 'B'], 1.0)
if bt:
    print(f"   batch TD :  V(A) = {bt['A']:.4f}   V(B) = {bt['B']:.4f}")
    check("batch TD V(B)", bt['B'], 0.75, 1e-4)
    check("batch TD V(A)", bt['A'], 0.75, 1e-4)
if bm:
    print(f"   batch MC :  V(A) = {bm['A']:.4f}   V(B) = {bm['B']:.4f}")
    check("batch MC V(B)", bm['B'], 0.75, 1e-9)
    check("batch MC V(A)", bm['A'], 0.0, 1e-9)
print("""
  They AGREE about B and DISAGREE about A, and both are right about their own
  question.

  MC answers: what returns did I observe from A? Exactly one, and it was 0.
  TD answers: what do the Markov relationships in this data imply? Every
  observed transition from A went to B with reward 0, and I have eight
  observations about B -- so V(A) = 0 + V(B) = 0.75.

  TD built the maximum-likelihood model and solved it. That is the
  certainty-equivalence estimate, and it is what batch TD(0) always finds.
""")

head(5, "three control methods, one difference")
print("""
  Next-state action values 5, 2, -4, with policy probabilities 0.7, 0.2, 0.1.
  Q(s,a) = 1, R = 0, gamma = 0.9, alpha = 0.4.

  The three targets differ ONLY in what follows R + gamma.
""")
row = [5.0, 2.0, -4.0]
probs = [0.7, 0.2, 0.1]
ts = sarsa_target(0, row[0], 0.9)
tq = qlearning_target(0, row, 0.9)
te = expected_sarsa_target(0, row, probs, 0.9)
if ts is not None:
    sts = [sarsa_target(0, q, 0.9) for q in row]
    print("   Sarsa -- a different target depending on which A' is drawn:")
    for i, (q, t, pr) in enumerate(zip(row, sts, probs)):
        print(f"       A' = a{i + 1}  (Q = {q:>5.1f}, drawn {pr:.0%} of the time)"
              f"   ->  target = {t:>7.3f}")
    mean_t = sum(p * t for p, t in zip(probs, sts))
    var_t = sum(p * (t - mean_t) ** 2 for p, t in zip(probs, sts))
    print(f"       mean of those targets = {mean_t:.3f},  "
          f"std dev = {var_t ** 0.5:.3f}")
    check("Sarsa target with A' = a1 (Q = 5)", ts, 4.5)
    check("Sarsa target with A' = a2 (Q = 2)", sts[1], 1.8)
    check("Sarsa target with A' = a3 (Q = -4)", sts[2], -3.6)
if tq is not None:
    print(f"   Q-learning (always the max)     :  {tq:.3f}")
    check("Q-learning target", tq, 4.5)
if te is not None:
    print(f"   Expected Sarsa (the average)    :  {te:.3f}")
    check("Expected Sarsa target  (= 0 + 0.9 x 3.5)", te, 3.15)
    check("Expected Sarsa update of Q = 1", 1 + 0.4 * (te - 1), 1.86)
print(f"""
  SARSA'S TARGET HAS A STANDARD DEVIATION OF {var_t ** 0.5:.3f}. EXPECTED SARSA'S
  IS ZERO -- it is {te:.3f} every single time.

  And the two have the SAME MEAN, {mean_t:.3f}, as the row above shows. So this is
  not a trade: Expected Sarsa removes variance and gives up nothing in
  exchange, except one sum per update.

  The randomness it removed was the agent's OWN action sampling -- the one
  source of noise the agent can compute away exactly, because it knows its
  own policy. Reward and next-state randomness are untouched.
""")
gp = eps_greedy_probs(row, 0.3)
if gp:
    print(f"   epsilon-greedy(0.3) over {row}: "
          f"{[round(p, 3) for p in gp]}")
    check("probability of the greedy action", gp[0], 0.3 / 3 + 0.7)
    check("probability of a non-greedy action", gp[1], 0.1)
    check("the probabilities sum to 1", sum(gp), 1.0)
gp0 = eps_greedy_probs(row, 0.0)
if gp0:
    te0 = expected_sarsa_target(0, row, gp0, 0.9)
    print(f"\n   Now set epsilon = 0, so the policy is DETERMINISTIC GREEDY:")
    print(f"   probabilities {[round(p, 3) for p in gp0]} -> "
          f"Expected Sarsa target = {te0:.3f}")
    check("...which equals the Q-learning target", te0, tq if tq else 4.5)
    print("""
  Expected Sarsa with a greedy target policy IS Q-learning. The expectation
  collapses onto the single action with probability 1, which is the max.
""")

head(6, "maximization bias, and the fix")
print("""
  Two actions. BOTH have true value 0. Their estimates are unbiased, so each
  one is right on average. Take the max of the two and average THAT.
""")
for n in (2, 5, 10):
    em = expected_max_of_noise(n, 1.0, 40000, seed=3)
    if em is not None:
        print(f"   {n:>2} actions, noise sd 1.0 :  E[max] = {em:+.4f}"
              f"   (the true max is 0)")
em2 = expected_max_of_noise(2, 1.0, 200000, seed=11)
if em2 is not None:
    check("E[max] for 2 actions, vs 1/sqrt(pi) = 0.5642", em2, 0.5642, 0.012)
print("""
  Every one of those is ABOVE ZERO, and more actions means more bias. For two
  independent standard normals the exact answer is 1/sqrt(pi) = 0.5642 -- more
  than half a standard deviation of pure over-estimation, every single time.

  The max is not picking the best action. It is picking whichever action's
  ERROR happened to be largest.

  Double Q-learning: Q1(s',a1)=5, Q1(s',a2)=3, Q2(s',a1)=1, Q2(s',a2)=4,
  updating Q1, with R = 0 and gamma = 1.
""")
dq = double_q_target(0, [5.0, 3.0], [1.0, 4.0], 1.0)
if dq is not None:
    tgt, astar = dq
    print(f"   Q1 SELECTS   : argmax of [5, 3] = a{astar + 1}")
    print(f"   Q2 EVALUATES : Q2(s', a{astar + 1}) = {tgt:.1f}")
    check("the selected action index", float(astar), 0.0)
    check("the Double Q-learning target", tgt, 1.0)
    print(f"\n   NOT 4 (that is Q2's own max) and NOT 5 (that is Q1's value).")
    check("ordinary Q-learning would have used",
          qlearning_target(0, [5.0, 3.0], 1.0), 5.0)
print("""
  Ordinary Q-learning uses 5 -- the value of the action chosen BY THE SAME
  NOISE that made it look good. Double Q-learning uses 1, because the table
  that priced the action is not the table that picked it.
""")

print(f"\n{'=' * 74}")
print(f"  {PASS} passed, {FAIL} failed")
if FAIL:
    print("  Fill in the remaining TODOs, or run with --solution to compare.")
else:
    print("  Everything reproduces the companion exactly.")
print('=' * 74)
