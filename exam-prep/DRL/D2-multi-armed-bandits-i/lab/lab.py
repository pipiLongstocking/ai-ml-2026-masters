#!/usr/bin/env python3
"""
DRL D2 - Multi-armed Bandits I
==============================
Five experiments. Fill in each TODO, then run:

    python3 lab/lab.py

Every experiment self-checks. Experiment 4 is the centrepiece: you build
Sutton & Barto's 10-armed testbed from nothing and watch greedy plateau.

Stuck? lab/solution.py has the worked version -- but try first.
"""
import math
import random

# =====================================================================
# EXPERIMENT 1 - sample averages, and the tie they hide
# =====================================================================

def sample_average(rewards):
    """Return Q(a): the mean of `rewards`. An action never tried -> 0.0.

    TODO: one line. Careful with the empty list.
    """
    # return ...
    raise NotImplementedError("sample_average")


def greedy_set(Q):
    """Return the INDICES of every action tied for the highest estimate.

    Returning a list, not a single index, is deliberate: early on everything
    is tied, and pretending otherwise hides where the randomness really is.

    TODO: find the max, then collect every index that attains it.
    """
    # mx = ...
    # return [...]
    raise NotImplementedError("greedy_set")


def exp1():
    print("=" * 66)
    print("EXPERIMENT 1 - sample averages")
    print("=" * 66)
    data = {"a1": [2, 4, 3], "a2": [5, 1], "a3": [0, 2, 1, 1]}
    Q = []
    for name, rs in data.items():
        q = sample_average(rs)
        Q.append(q)
        print(f"  Q({name}) = ({' + '.join(map(str, rs))}) / {len(rs)} = {q:.2f}"
              f"    [{len(rs)} reward{'s' if len(rs) > 1 else ''}]")
    g = greedy_set(Q)
    print(f"\n  greedy set: {[list(data)[i] for i in g]}")
    print("""
  a1 and a2 are TIED at 3.00 -- on three rewards and on two.

  The sample average cannot tell you that difference. Both arms report
  the same number and one of them is a far shakier claim. Unit D3 turns
  that missing count into an explicit exploration bonus; for now, just
  notice that the estimate throws the information away.""")
    chk = [abs(Q[0] - 3.0) < 1e-9, abs(Q[1] - 3.0) < 1e-9,
           abs(Q[2] - 1.0) < 1e-9, sorted(g) == [0, 1],
           sample_average([]) == 0.0]
    return chk, ["Q(a1)=3.00", "Q(a2)=3.00", "Q(a3)=1.00",
                 "greedy set is {a1,a2}", "empty -> 0.0"]


# =====================================================================
# EXPERIMENT 2 - where epsilon-greedy's probability actually goes
# =====================================================================

def eps_greedy_probs(Q, eps):
    """Selection probability of EVERY action under epsilon-greedy.

    Two sources of probability:
      - the greedy branch, 1-eps, split between tied greedy actions;
      - the random branch, eps/k to every action INCLUDING the greedy one.

    TODO: start every action at eps/k, then add the greedy share.
    """
    # k = len(Q); g = greedy_set(Q)
    # p = ...
    raise NotImplementedError("eps_greedy_probs")


def exp2():
    print("=" * 66)
    print("EXPERIMENT 2 - epsilon-greedy probabilities")
    print("=" * 66)
    Q = [1.5, 2.1, 1.2, 0.9]
    eps = 0.20
    p = eps_greedy_probs(Q, eps)
    print(f"  Q = {Q},  eps = {eps},  k = {len(Q)}\n")
    for i, (q, pi) in enumerate(zip(Q, p), 1):
        tag = "  <- greedy" if i - 1 in greedy_set(Q) else ""
        print(f"    a{i}:  Q = {q:.1f}   P(selected) = {pi:.4f}{tag}")
    print(f"\n    sum = {sum(p):.6f}")
    print(f"""
  The greedy arm gets {p[1]:.2f}, not {1 - eps:.2f}. It wins the greedy branch
  (0.80) AND eps/k = {eps / len(Q):.2f} of the random draws.

  So P(greedy) = (1-eps) + eps/k, and the chance of ending up on some
  OTHER arm is eps*(k-1)/k = {eps * (len(Q) - 1) / len(Q):.2f} -- not eps.""")
    tied = eps_greedy_probs([3.0, 3.0, 1.0], 0.2)
    print(f"\n  With a TIE (Q = [3.0, 3.0, 1.0], eps = 0.2):")
    print(f"    {[round(x, 4) for x in tied]}   <- the 0.8 splits in half")
    chk = [abs(p[1] - 0.85) < 1e-9, abs(p[0] - 0.05) < 1e-9,
           abs(sum(p) - 1.0) < 1e-9,
           abs(tied[0] - tied[1]) < 1e-12 and abs(sum(tied) - 1.0) < 1e-9,
           abs(eps_greedy_probs([1.0, 2.0], 0.5)[1] - 0.75) < 1e-9]
    return chk, ["P(greedy)=0.85", "P(other)=0.05", "sums to 1",
                 "tie splits evenly", "k=2,eps=0.5 -> 0.75"]


# =====================================================================
# EXPERIMENT 3 - how often is greedy ACTUALLY trapped?
# =====================================================================

def two_arm_trial(eps, seed, steps=200, qs=(0.2, 1.8)):
    """Run one two-armed bandit. Return (pulls, Q, ended_on_better_arm).

    Arm 2 is nine times better. Both estimates start at 0.

    TODO:
      - seed a random.Random
      - each step: with prob eps pick uniformly, else pick from greedy_set
      - draw r = rng.gauss(qs[a], 1), bump N[a], update Q[a] by (r-Q[a])/N[a]
      - return (N, Q, whether the better arm was pulled more)
    """
    raise NotImplementedError("two_arm_trial")


def trap_rate(eps, trials=500, steps=200, qs=(0.2, 1.8)):
    """Fraction of runs that end up mostly pulling the WORSE arm.

    TODO: average two_arm_trial over seeds 0..trials-1.

    Run it over MANY seeds. On one seed greedy may simply get lucky, and a
    claim built on a single seed is not a result -- it is an anecdote.
    """
    raise NotImplementedError("trap_rate")


def exp3():
    print("=" * 66)
    print("EXPERIMENT 3 - the greedy trap, measured")
    print("=" * 66)
    print("  Two arms: q* = 0.2 and q* = 1.8. The second is 9x better.")
    print("  200 pulls, 500 independent runs per setting.\n")
    rates = {}
    for eps in (0.0, 0.05, 0.10):
        r = trap_rate(eps)
        rates[eps] = r
        bar = "#" * int(round(r * 120))
        lbl = "greedy    " if eps == 0 else f"eps={eps:<5.2f}"
        print(f"    {lbl} trapped on the WORSE arm in {r * 100:5.1f}% of runs  {bar}")
    N, Q, won = two_arm_trial(0.0, 3)
    print(f"\n  One greedy run (seed 3): pulls = {N}, Q = "
          f"[{Q[0]:+.3f}, {Q[1]:+.3f}] -> {'found' if won else 'MISSED'} the better arm")
    print(f"""
  Read the first row carefully. Pure greedy is trapped {rates[0.0] * 100:.0f}% of the
  time -- which means it is FINE the other {100 - rates[0.0] * 100:.0f}%. The trap is a risk,
  not a certainty, and on any single seed greedy may look perfect.

  That is exactly why you ran 500 of them.

  Adding just 5% exploration cuts the failure rate to {rates[0.05] * 100:.1f}%, and
  10% removes it here entirely. The insurance is cheap.""")
    chk = [rates[0.0] > rates[0.05], rates[0.05] >= rates[0.10],
           0.05 < rates[0.0] < 0.35, rates[0.10] < 0.02,
           sum(two_arm_trial(0.1, 0)[0]) == 200]
    return chk, ["more exploration -> less trapping",
                 "0.05 no worse than 0.10", "greedy trap rate is 5-35%",
                 "eps=0.1 essentially never trapped", "200 pulls happened"]


# =====================================================================
# EXPERIMENT 4 - the 10-armed testbed  (the centrepiece)
# =====================================================================

def run_testbed(eps, runs=400, steps=1000, seed=1, k=10, q0=0.0, alpha=None):
    """Sutton & Barto's 10-armed testbed.

    For each of `runs` independent problems:
      - draw q*(a) ~ N(0,1) for each of k arms, ONCE
      - for `steps` steps: pick an arm (epsilon-greedy), draw
        r ~ N(q*(a), 1), update that arm's estimate
      - record the reward, and whether the arm chosen was the optimal one

    Return (avg_reward_per_step, pct_optimal_per_step), both length `steps`.

    TODO: this is the big one. Build it in this order:
      1. rng = random.Random(seed); R = [0.0]*steps; OPT = [0.0]*steps
      2. for each run: qs = [rng.gauss(0,1) for _ in range(k)]
                       best = qs.index(max(qs))
                       Q = [q0]*k ; N = [0]*k
      3. for each step: choose a (random with prob eps, else greedy_set)
                        r = rng.gauss(qs[a], 1)
                        N[a] += 1
                        step = alpha if alpha else 1/N[a]
                        Q[a] += step * (r - Q[a])
                        R[t] += r ; OPT[t] += 1.0 if a == best else 0.0
      4. divide R by runs, and OPT by runs then *100

    Two traps to avoid:
      - draw q* ONCE per problem, not once per step. The arm's true value
        does not change; only the reward around it is noisy.
      - break ties at random. Always taking the lowest index acts like a
        mild optimistic initialisation and flatters greedy.
    """
    raise NotImplementedError("run_testbed")


def exp4():
    print("=" * 66)
    print("EXPERIMENT 4 - the 10-armed testbed")
    print("=" * 66)
    print("  400 problems x 1000 steps per method. This takes a few seconds.\n")
    res = {}
    for eps in (0.0, 0.01, 0.1):
        res[eps] = run_testbed(eps)
    print("              avg reward            % optimal action")
    print("           step 100 / 500 / 1000   step 100 / 500 / 1000")
    print("  " + "-" * 60)
    for eps in (0.0, 0.01, 0.1):
        R, O = res[eps]
        lbl = "greedy   " if eps == 0 else f"eps={eps:<5}"
        print(f"  {lbl}  {R[99]:.3f} / {R[499]:.3f} / {R[-1]:.3f}"
              f"      {O[99]:4.1f} / {O[499]:4.1f} / {O[-1]:4.1f}")
    g, e01, e1 = res[0.0], res[0.01], res[0.1]
    print(f"""
  THREE THINGS TO SEE.

  1. Greedy rises fastest and then STOPS. By step 100 it is on
     {g[1][99]:.0f}% optimal; by step 1000 it is on {g[1][-1]:.0f}%. It has not
     improved in 900 steps. It has stopped learning entirely.

  2. eps=0.1 starts behind and ends far ahead: {e1[1][99]:.0f}% at step 100,
     {e1[1][-1]:.0f}% at step 1000. It spent 10% of its pulls on exploration
     and bought the best arm with them.

  3. eps=0.01 is STILL CLIMBING at step 1000 ({e01[1][-1]:.0f}%). It explores
     ten times less, so it learns ten times slower -- but it also
     wastes less once it knows, so given long enough it ends up
     ABOVE eps=0.1. Run it to 5000 steps and watch it overtake.

  So "which epsilon is best?" has no answer without a horizon. That is
  the real lesson, and it is why decaying epsilon exists (Unit D3).""")
    chk = [g[1][-1] - g[1][99] < 8,
           e1[1][-1] > 70, e1[1][-1] > g[1][-1] + 25,
           e01[1][-1] > e01[1][499], 0.9 < g[0][-1] < 1.25]
    return chk, ["greedy stops improving", "eps=0.1 exceeds 70% optimal",
                 "eps=0.1 beats greedy by 25+ points",
                 "eps=0.01 still climbing at step 1000",
                 "greedy plateaus near 1.05 reward"]


# =====================================================================
# EXPERIMENT 5 - reading a history backwards
# =====================================================================

def definitely_explored(history, k, Q0=0.0):
    """Which steps were DEFINITELY exploration?

    history: list of (action_1based, reward). Return (steps_1based, final_Q).

    A step was definitely exploration when the chosen arm was NOT in the
    greedy set at that moment. When it WAS greedy you can never tell --
    the random branch might have landed on it anyway.

    TODO: walk forwards, test membership of greedy_set BEFORE updating.
    """
    raise NotImplementedError("definitely_explored")


def exp5():
    print("=" * 66)
    print("EXPERIMENT 5 - reading a history backwards")
    print("=" * 66)
    hist = [(1, -1), (2, 1), (2, -2), (2, 2), (3, 0)]
    print("  4 arms, all estimates start at 0, sample averages.")
    print("  history:", "  ".join(f"A{t}={a},R{t}={r}"
                                  for t, (a, r) in enumerate(hist, 1)), "\n")
    Q = [Q0 := 0.0] * 4
    N = [0] * 4
    for t, (a, r) in enumerate(hist, 1):
        g = greedy_set(Q)
        verdict = ("could have been greedy" if (a - 1) in g
                   else "DEFINITELY EXPLORATION")
        print(f"    t={t}: Q = [{', '.join(f'{q:+.3f}' for q in Q)}]"
              f"  greedy={{{','.join('a%d' % (i + 1) for i in g)}}}"
              f"  chose a{a}  -> {verdict}")
        N[a - 1] += 1
        Q[a - 1] += (r - Q[a - 1]) / N[a - 1]
    steps, finalQ = definitely_explored(hist, 4)
    print(f"\n  definitely exploration: {steps}")
    print(f"  final Q = [{', '.join(f'{q:+.4f}' for q in finalQ)}]")
    print("""
  NOTE WHAT CANNOT BE ANSWERED. You can never prove a step was
  exploitation. When the chosen arm IS greedy, the eps branch might
  have picked it anyway -- that is the 0.05 from Experiment 2.

  So the question only ever runs one way: which steps were definitely
  EXPLORATION? Those are exactly the steps on which a non-greedy arm
  was taken. If an exam asks "which were exploitation", say that it
  cannot be determined, and say why.""")
    chk = [steps == [4, 5],
           abs(finalQ[0] + 1.0) < 1e-9,
           abs(finalQ[1] - 1 / 3) < 1e-9,
           definitely_explored([(1, 5)], 3)[0] == [],
           definitely_explored([(1, 5), (2, 0)], 3)[0] == [2]]
    return chk, ["steps 4 and 5", "Q(a1) = -1", "Q(a2) = 1/3",
                 "first step is always a tie", "step 2 leaves the greedy arm"]


# =====================================================================
def main():
    random.seed(0)
    passed = failed = 0
    for fn in (exp1, exp2, exp3, exp4, exp5):
        try:
            checks, labels = fn()
        except NotImplementedError as e:
            print(f"\n  [TODO] {e} is not implemented yet -- fill it in.\n")
            continue
        print("\n  self-check:")
        for ok, lbl in zip(checks, labels):
            print(f"    [{'PASS' if ok else 'FAIL'}] {lbl}")
            passed += ok
            failed += (not ok)
        print()
    print("=" * 66)
    print(f"  {passed} PASS, {failed} FAIL")
    print("=" * 66)


if __name__ == "__main__":
    main()
