#!/usr/bin/env python3
"""
DRL D3 - Multi-armed Bandits II
===============================
Six experiments. Fill in each TODO, then run:

    python3 lab/lab.py

Every experiment self-checks against the companion's worked values.
lab/solution.py has the worked version -- try first.
"""
import math
import random

# =====================================================================
# EXPERIMENT 1 - the incremental update
# =====================================================================

def incremental(Q, n, R):
    """One sample-average update. `n` counts THIS reward, 1-based.

        Q_{n+1} = Q_n + (1/n)[R_n - Q_n]

    TODO: one line.
    """
    raise NotImplementedError("incremental")


def exp1():
    print("=" * 66)
    print("EXPERIMENT 1 - the incremental update")
    print("=" * 66)
    rewards = [2.0, 6.0, 1.0, 7.0, 7.0, 7.0]
    print("  rewards:", rewards, "\n")
    print("     n   R      stored-average   incremental    difference")
    print("  " + "-" * 56)
    Q = 0.0
    ok_all = True
    for n, R in enumerate(rewards, 1):
        Q = incremental(Q, n, R)
        direct = sum(rewards[:n]) / n
        d = abs(Q - direct)
        ok_all &= d < 1e-12
        print(f"    {n:2d}  {R:4.1f}      {direct:10.6f}     {Q:10.6f}    {d:.2e}")
    print("""
  The two columns agree to machine precision at every step -- which is
  what "the same quantity, computed differently" means.

  THE POINT IS WHAT IS NOT IN MEMORY. The left column needed all six
  rewards. The right column needed two numbers: Q and n. Run this for
  a million steps and the right-hand method still needs two numbers.""")
    # the companion's worked example
    q = 3.0
    seq = []
    for n in (4, 5, 6):
        q = incremental(q, n, 7.0)
        seq.append(round(q, 6))
    print(f"\n  The companion's example: Q4 = 3.0, then R = 7.0 three times")
    print(f"    step sizes 1/4, 1/5, 1/6  ->  {seq}")
    print(f"    corrections: +1.000, +0.600, +0.400  -- each one smaller")
    # review question 4
    q = 4.0
    rq4 = []
    for n in (3, 4, 5):
        q = incremental(q, n, 8.0)
        rq4.append(round(q, 4))
    print(f"\n  Review Q4: Q3 = 4.0, rewards 8, 8, 8 at 1/3, 1/4, 1/5")
    print(f"    -> {rq4}   corrections +1.3333, +0.6667, +0.4000")
    chk = [ok_all, seq == [4.0, 4.6, 5.0], rq4 == [5.3333, 6.0, 6.4],
           abs(incremental(5.0, 4, 9.0) - 6.0) < 1e-12,
           abs(incremental(0.0, 1, 5.0) - 5.0) < 1e-12]
    return chk, ["matches the stored average at every step",
                 "Q5,Q6,Q7 = 4.0, 4.6, 5.0", "review Q4 sequence",
                 "review Q3(a): 5.0 -> 6.0", "first reward sets the estimate"]


# =====================================================================
# EXPERIMENT 2 - step sizes and recency weighting
# =====================================================================

def constant_step(Q, alpha, R):
    """One constant-step-size update: Q + alpha(R - Q).

    TODO: one line.
    """
    raise NotImplementedError("constant_step")


def recency_weights(alpha, n):
    """Return (weight_on_Q1, [weights on R_1 .. R_n]).

    Unrolling Q_{n+1} = Q_n + a[R_n - Q_n] all the way down gives

        Q_{n+1} = (1-a)^n Q1 + sum_{i=1..n} a(1-a)^(n-i) R_i

    So R_n (the newest) carries weight a, and each step further back
    carries another factor of (1-a).

    TODO: return the initial weight and the list.
    """
    raise NotImplementedError("recency_weights")


def exp2():
    print("=" * 66)
    print("EXPERIMENT 2 - step sizes and recency weighting")
    print("=" * 66)
    print("  Q = 5.0, R = 9.0.  Review Q3 asks for two step sizes:\n")
    a = incremental(5.0, 4, 9.0)
    b = constant_step(5.0, 0.25, 9.0)
    print(f"    (a) sample-average, n = 4   ->  {a}")
    print(f"    (b) constant, alpha = 0.25  ->  {b}")
    print(f"""
  THEY ARE THE SAME, because 1/4 = 0.25. The question uses that
  pairing deliberately, and it proves nothing about the methods.

  The difference is in the TRAJECTORY. At the next reward the
  sample-average step becomes 1/5 = 0.2 while alpha stays at 0.25,
  and they never agree again.""")
    n = 8
    print(f"\n  Recency weights, n = {n}:\n")
    print("    alpha   weight on Q1   newest R   oldest R   newest/oldest   total")
    print("  " + "-" * 68)
    rows = []
    for al in (0.1, 0.2, 0.4):
        w0, ws = recency_weights(al, n)
        tot = w0 + sum(ws)
        rows.append((al, w0, ws, tot))
        print(f"    {al:4.1f}    {w0:10.5f}   {ws[-1]:8.4f}   {ws[0]:8.5f}"
              f"      {ws[-1] / ws[0]:8.2f}x   {tot:.10f}")
    w0_sa = 0.0
    print(f"""
  EVERY ROW TOTALS EXACTLY 1. That is what makes a constant step size
  a weighted AVERAGE and not just a drift: the weights are a genuine
  probability distribution over the initial guess and the rewards.

  Two things to read off the table.

  1. The newest reward always carries exactly alpha, and each step
     further back another factor of (1-alpha). The decay is
     exponential, which is why it is called an EXPONENTIAL
     RECENCY-WEIGHTED AVERAGE.

  2. Look at the "weight on Q1" column. At alpha = 0.1 there is still
     43% of the weight sitting on the INITIAL GUESS after 8 rewards.
     A constant step size never fully forgets where it started --
     it only decays that memory geometrically. With 1/n, the weight
     on Q1 is exactly zero from the very first reward.""")
    w0_1, ws_1 = recency_weights(0.1, n)
    chk = [abs(a - b) < 1e-12,
           all(abs(r[3] - 1.0) < 1e-12 for r in rows),
           abs(ws_1[-1] - 0.1) < 1e-12,
           abs(recency_weights(0.2, 8)[0] - 0.8 ** 8) < 1e-12,
           abs(constant_step(10.8, 0.2, 16) - 11.84) < 1e-12]
    return chk, ["1/4 and alpha=0.25 give the same step",
                 "weights sum to exactly 1 for every alpha",
                 "newest reward carries exactly alpha",
                 "weight on Q1 is (1-alpha)^n",
                 "tracking example: 10.8 -> 11.84"]


# =====================================================================
# EXPERIMENT 3 - tracking a moving target
# =====================================================================

def track(rewards, alpha):
    """Return (constant_alpha_trace, sample_average_trace), both starting at 0.

    TODO: walk the rewards, applying both updates to separate estimates.
    """
    raise NotImplementedError("track")


def exp3():
    print("=" * 66)
    print("EXPERIMENT 3 - tracking a moving target")
    print("=" * 66)
    rng = random.Random(4)
    q = [1.0] * 140 + [-0.5] * 130 + [1.8] * 130
    rewards = [rng.gauss(x, 0.55) for x in q]
    A, N = track(rewards, 0.15)
    print("  An arm whose true value JUMPS at step 140 and step 270.\n")
    print("     step   true q*   alpha=0.15   1/n      alpha err   1/n err")
    print("  " + "-" * 62)
    for t in (100, 139, 200, 269, 300, 400):
        i = t - 1
        print(f"    {t:4d}     {q[i]:+5.2f}      {A[i]:+7.3f}   {N[i]:+7.3f}"
              f"     {abs(A[i] - q[i]):7.3f}   {abs(N[i] - q[i]):7.3f}")
    ea, en = abs(A[-1] - q[-1]), abs(N[-1] - q[-1])
    print(f"""
  FINAL ERROR: alpha = {ea:.3f},  1/n = {en:.3f}   ({en / ea:.1f}x worse)

  Follow the 1/n column. By step 139 it has settled near the first
  true value and is doing well. Then the arm moves -- and 1/n has
  140 rewards of history arguing that it has not. By step 400 it is
  averaging three different regimes together and sits near the mean
  of all three, which describes nothing that ever existed.

  The constant step size has no such memory. It is always within a
  few tenths of wherever the arm actually is.

  AND NOTE THE PRICE. Look at step 100, before any jump: the 1/n
  estimate is CLOSER there. A constant alpha keeps responding to
  noise for ever, so on a genuinely stationary arm it is the worse
  choice. You are trading accuracy for responsiveness, and which
  you want depends entirely on whether the arm moves.""")
    chk = [en > ea * 2, abs(A[-1] - q[-1]) < 0.5,
           abs(N[138] - q[138]) < abs(A[138] - q[138]) + 0.2,
           len(A) == len(rewards), abs(N[0] - rewards[0]) < 1e-12]
    return chk, ["sample average ends much further off",
                 "constant alpha tracks the final level",
                 "1/n is competitive before the first jump",
                 "trace length matches", "1/n first step jumps to R1"]


# =====================================================================
# EXPERIMENT 4 - optimistic initial values
# =====================================================================

def optimistic_trace(q0, qs, steps=30, alpha=0.1, seed=3):
    """PURE GREEDY (no epsilon) from initial estimates q0. Return (picks, Q).

    TODO:
      - Q = [q0]*k, rng = random.Random(seed)
      - each step: a = random choice among the arms tied for max Q
                   r = rng.gauss(qs[a], 1)
                   Q[a] += alpha * (r - Q[a])
      - collect the picks
    """
    raise NotImplementedError("optimistic_trace")


def exp4():
    print("=" * 66)
    print("EXPERIMENT 4 - optimistic initial values")
    print("=" * 66)
    qs = [0.4, 1.5, -0.3, 0.8, 0.1]
    best = qs.index(max(qs))
    print(f"  Five arms, q* = {qs}.  Arm {best + 1} is best.")
    print("  PURE GREEDY -- no epsilon, no randomness in the selection rule.\n")
    from collections import Counter
    for q0, tag in ((0.0, "realistic"), (5.0, "optimistic")):
        picks, Q = optimistic_trace(q0, qs, steps=30)
        first5 = len(set(picks[:5]))
        cnt = Counter(picks)
        print(f"    Q1 = {q0}  ({tag}),  30 steps")
        print(f"      first 10 picks: {[p + 1 for p in picks[:10]]}")
        print(f"      distinct arms in the first 5 steps: {first5} of 5")
        print(f"      pull counts: {[cnt.get(i, 0) for i in range(5)]}")
        print(f"      estimates:   {[round(x, 2) for x in Q]}\n")
    print("""  With Q1 = 5 a GREEDY rule tries every arm in the first five steps.
  There is no epsilon anywhere. The mechanism is pure disappointment:
  whatever arm you pull returns far less than 5, so its estimate drops
  below the untried arms, which are all still sitting at 5.

  "If you are going to act greedily, at least be optimistic."

  BUT LOOK AT THE PULL COUNTS AT 30 STEPS. They are roughly EQUAL --
  the optimistic learner has spread its pulls almost uniformly and is
  still cycling. Its estimates are all near 2.9, far above the true
  values, so no arm has yet been disqualified. It has not started
  exploiting at all.

  HOW LONG DOES THE OPTIMISM TAKE TO BURN OFF? Measured over 200
  seeds, the fraction of runs whose highest estimate is the genuinely
  best arm:
""")
    for steps in (30, 100, 400, 800):
        hit = sum(1 for sd in range(200)
                  if (lambda Q: Q.index(max(Q)) == best)(
                      optimistic_trace(5.0, qs, steps=steps, seed=sd)[1]))
        print(f"      after {steps:4d} steps:  {hit / 2:5.1f}% of runs")
    picks4, Q4 = optimistic_trace(5.0, qs, steps=400)
    c4 = Counter(picks4)
    print(f"""
      at 400 steps the pull counts are {[c4.get(i, 0) for i in range(5)]} --
      NOW it is exploiting, and almost all pulls go to arm {best + 1}.

  So "optimism makes greedy explore" is true, and incomplete. The
  exploration is a BURN-OFF PERIOD whose length depends on how far
  above the truth you set Q1 and on the step size. Set Q1 far too
  high and that period is very long. The course notes say exactly
  this: the agent "will take many episodes to bring the estimates
  near the actual values".
""")
    # the price, measured on the testbed
    print("  THE PRICE, on the 10-armed testbed (250 problems):\n")
    res = {}
    for lbl, kw in (("eps=0.1, Q1=0 ", dict(eps=0.1, q0=0.0, alpha=0.1)),
                    ("Q1=5, greedy  ", dict(eps=0.0, q0=5.0, alpha=0.1))):
        res[lbl] = testbed("eps", runs=250, **kw)
        _, O = res[lbl]
        print(f"    {lbl}  step 20: {O[19]:5.1f}%   step 100: {O[99]:5.1f}%"
              f"   step 500: {O[499]:5.1f}%   step 1000: {O[-1]:5.1f}%")
    oe = res["eps=0.1, Q1=0 "][1]
    oo = res["Q1=5, greedy  "][1]
    print(f"""
  OPTIMISM IS WORSE EARLY AND BETTER LATE. At step 20 it is on
  {oo[19]:.0f}% against {oe[19]:.0f}% -- it is methodically working through all ten
  arms and most of those pulls are on bad ones. By step 500 it is on
  {oo[499]:.0f}% against {oe[499]:.0f}%.

  WHY IT WINS LATER: once the estimates are corrected it stops
  exploring entirely, so it pays no ongoing tax. eps-greedy keeps
  spending 10% of every pull on exploration for ever.

  WHY THAT IS ALSO ITS WEAKNESS: it stops exploring entirely. The
  pressure is a pure initial-condition effect. If an arm became good
  at step 600, optimism would never find out -- so this is not an
  exploration method for a nonstationary problem. It is a trick for
  getting a greedy learner through its first few hundred steps.""")
    po, Qo30 = optimistic_trace(5.0, qs, steps=30)
    pr, Qr = optimistic_trace(0.0, qs, steps=30)
    _, Qo800 = optimistic_trace(5.0, qs, steps=800)
    spread = max(Counter(po).values()) - min(Counter(po).values())
    chk = [len(set(po[:5])) == 5, len(set(pr[:5])) < 5,
           spread <= 6, oo[19] < oe[19], oo[499] > oe[499],
           Qo800.index(max(Qo800)) == best]
    return chk, ["optimism tries all 5 arms in 5 steps",
                 "realistic greedy does not",
                 "at 30 steps the pulls are still nearly uniform",
                 "optimism is worse at step 20",
                 "optimism is better at step 500",
                 "optimism does find the best arm, by step 800"]


# =====================================================================
# EXPERIMENT 5 - UCB
# =====================================================================

def ucb_scores(Q, N, t, c):
    """UCB score per arm:  Q(a) + c*sqrt(ln t / N(a)).

    An arm with N = 0 must be treated as a maximising candidate --
    return float('inf') for it rather than dividing by zero.

    TODO: a list comprehension. Note ln is math.log, the NATURAL log.
    """
    raise NotImplementedError("ucb_scores")


def testbed(method, runs=400, steps=1000, seed=7, k=10,
            eps=0.0, q0=0.0, alpha=None, c=None):
    """10-armed testbed; method is 'eps' or 'ucb'.

    Return (avg_reward_per_step, pct_optimal_per_step).

    TODO: the D2 testbed, plus a UCB branch. For UCB:
      - pull any arm with N == 0 first
      - otherwise take the argmax of ucb_scores(Q, N, t+1, c),
        breaking ties at random
    Use t+1 for the time index so that ln(t) is never ln(0).
    """
    raise NotImplementedError("testbed")


def exp5():
    print("=" * 66)
    print("EXPERIMENT 5 - upper confidence bounds")
    print("=" * 66)
    print("  The companion's two worked examples:\n")
    s1 = ucb_scores([1.0, 0.8], [10, 2], 20, 2)
    print(f"    t=20, c=2, (Q,N) = (1.0,10) and (0.8,2)")
    print(f"      scores {[round(x, 3) for x in s1]}  -> selects "
          f"a{s1.index(max(s1)) + 1}")
    print(f"      a2 has the LOWER estimate and wins on uncertainty.\n")
    s2 = ucb_scores([1.10, 1.20, 0.70, 0.90], [25, 20, 4, 1], 50, 1)
    print(f"    t=50, c=1, four actions")
    print(f"      scores {[round(x, 2) for x in s2]}  -> selects "
          f"a{s2.index(max(s2)) + 1}")
    print(f"      note a3 (1.69) also edges past a2 (1.64), despite a much")
    print(f"      worse estimate. The score order is nothing like the Q order.\n")
    s3 = ucb_scores([1.2, 1.0, 0.8], [20, 5, 1], 40, 2)
    print(f"    Review Q7: t=40, c=2 -> {[round(x, 3) for x in s3]}"
          f"  selects a{s3.index(max(s3)) + 1}")
    inf = ucb_scores([9.0, 0.0], [5, 0], 10, 2)
    print(f"\n    an unpulled arm: {inf}  -> always selected first,")
    print(f"      even against an arm with a far better estimate")
    print("""
  THE TWO DYNAMICS, both visible in the formula:

    N(a) is in the DENOMINATOR -- pulling an arm shrinks its own
    bonus. Confidence grows with evidence.

    t is in the NUMERATOR -- every turn spent elsewhere raises every
    OTHER arm's bonus. An arm neglected long enough becomes
    competitive again, all by itself.

  The ln makes that growth slow and the sqrt makes the decay gentle,
  so neglected arms do come back -- but less and less often.
""")
    print("  On the testbed (250 problems):\n")
    out = {}
    for lbl, kw in (("eps=0.1   ", dict(method="eps", eps=0.1, alpha=0.1)),
                    ("Q1=5      ", dict(method="eps", eps=0.0, q0=5.0, alpha=0.1)),
                    ("UCB c=2   ", dict(method="ucb", c=2.0))):
        out[lbl] = testbed(runs=250, **kw)
        _, O = out[lbl]
        print(f"    {lbl}  step 20: {O[19]:5.1f}%   step 100: {O[99]:5.1f}%"
              f"   step 500: {O[499]:5.1f}%   step 1000: {O[-1]:5.1f}%")
    u = out["UCB c=2   "][1]
    o = out["Q1=5      "][1]
    e = out["eps=0.1   "][1]
    print(f"""
  UCB IS STRONG EARLY AND LATE. {u[99]:.0f}% at step 100 against {o[99]:.0f}% for
  optimism and {e[99]:.0f}% for eps-greedy; {u[-1]:.0f}% at step 1000.

  It is the only one of the three that is never badly wrong:
    - optimism pays a heavy early price working through every arm;
    - eps-greedy pays a permanent 10% tax;
    - UCB directs its exploration at whichever arm it is currently
      least sure about, so it wastes very little.

  ONE CAVEAT WORTH KNOWING. UCB is awkward to extend beyond bandits.
  It needs a count N(a) for every action, and once states are
  continuous or function approximation is involved there is no
  sensible count to keep. That is why eps-greedy, the crudest method
  here, is the one you will still see in deep RL in Unit 11.""")
    chk = [s1.index(max(s1)) == 1,
           [round(x, 2) for x in s2] == [1.5, 1.64, 1.69, 2.88],
           s3.index(max(s3)) == 2,
           inf[1] == float("inf"),
           u[99] > e[99] and u[-1] > e[-1]]
    return chk, ["t=20 example selects a2",
                 "t=50 scores are 1.50/1.64/1.69/2.88",
                 "review Q7 selects a3",
                 "unpulled arm scores infinity",
                 "UCB beats eps-greedy early and late"]


# =====================================================================
# EXPERIMENT 6 - gradient bandit
# =====================================================================

def softmax(H):
    """Softmax over preferences. Subtract max(H) first for stability.

    TODO: exponentiate the shifted preferences and normalise.
    """
    raise NotImplementedError("softmax")


def gradient_update(H, pi, A, R, Rbar, alpha):
    """Return the list of preference CHANGES (deltas), not the new H.

        selected:  +alpha (R - Rbar) (1 - pi(A))
        others:    -alpha (R - Rbar) pi(a)

    TODO: one comprehension with a conditional.
    """
    raise NotImplementedError("gradient_update")


def exp6():
    print("=" * 66)
    print("EXPERIMENT 6 - gradient bandit preferences")
    print("=" * 66)
    print(f"  softmax([0, 0, 0]) = {[round(x, 4) for x in softmax([0, 0, 0])]}"
          f"   -- equal preferences, equal probabilities\n")
    cases = [("above baseline", [0, 0, 0], [1 / 3] * 3, 1, 2.0, 1.0, 0.1),
             ("below baseline", [0, 0, 0], [0.5, 0.3, 0.2], 0, 0.4, 1.0, 0.1),
             ("review Q11   ", [0, 0], [0.7, 0.3], 0, 0.5, 1.0, 0.1)]
    sums = []
    for name, H, pi, A, R, Rbar, al in cases:
        d = gradient_update(H, pi, A, R, Rbar, al)
        sums.append(sum(d))
        print(f"  {name}:  A = a{A + 1},  R = {R},  Rbar = {Rbar},"
              f"  R-Rbar = {R - Rbar:+.1f}")
        print(f"    pi      = {[round(x, 3) for x in pi]}")
        print(f"    deltas  = {[round(x, 4) for x in d]}")
        print(f"    sum     = {sum(d):+.1e}\n")
    print("""  EVERY ROW SUMS TO ZERO. That is not a coincidence and it is not an
  approximation. Softmax is unchanged by adding a constant to every
  preference, so only the DIFFERENCES between preferences mean
  anything. The update can therefore only ever move preference from
  one action to another -- never create it.

  THE SIGN COMES FROM R - Rbar, NOT FROM R. In the second case the
  reward was 0.4, a perfectly positive number, and the selected
  action's preference went DOWN, because the baseline was 1.0.
  Without a baseline the method would reward any action that returned
  a positive number, however poor.

  AND NOTICE WHAT IS NOT HERE. No Q(a) anywhere. H(a) is not an
  estimate of anything -- it is a knob that sets a probability. That
  is the whole idea of a POLICY-GRADIENT method, and you will meet it
  properly in Units 12-13. This bandit version is the seed.""")
    d1 = gradient_update([0, 0, 0], [1 / 3] * 3, 1, 2.0, 1.0, 0.1)
    d2 = gradient_update([0, 0, 0], [0.5, 0.3, 0.2], 0, 0.4, 1.0, 0.1)
    chk = [all(abs(s) < 1e-12 for s in sums),
           abs(d1[1] - 0.0667) < 1e-3 and abs(d1[0] + 0.0333) < 1e-3,
           abs(d2[0] + 0.03) < 1e-12 and abs(d2[1] - 0.018) < 1e-12,
           abs(softmax([0, 0, 0])[0] - 1 / 3) < 1e-12,
           abs(softmax([1, 0])[0] - math.e / (math.e + 1)) < 1e-12]
    return chk, ["every update sums to zero",
                 "case 1: +0.0667 / -0.0333",
                 "case 2: -0.03 / +0.018 / +0.012",
                 "softmax of equal preferences is uniform",
                 "softmax([1,0]) = e/(e+1)"]


# =====================================================================
def main():
    passed = failed = 0
    for fn in (exp1, exp2, exp3, exp4, exp5, exp6):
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
