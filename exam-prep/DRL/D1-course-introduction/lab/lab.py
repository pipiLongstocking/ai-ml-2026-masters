#!/usr/bin/env python3
"""
DRL D1 - Introduction to the Course
===================================
Five experiments. Fill in each TODO, then run:

    python3 lab/lab.py

Every experiment self-checks. Experiment 3 is the centrepiece: you answer
the slide's three step-size questions by MEASURING them rather than
reasoning about them, and discover that the usual summary of question 1
is only half true.

Stuck? lab/solution.py has the worked version -- but try first.
"""
import random


# =====================================================================
# EXPERIMENT 1 - the course total
# =====================================================================

def course_total(q1, q2, a1, a2, mid, comp):
    """Return the course total out of 100.

    Arguments are RAW marks:
      q1, q2   out of 10 each  -- only the BETTER one counts, scaled to 5
      a1       out of 10       -- already on the 10% scale
      a2       out of 15       -- already on the 15% scale
      mid      out of 30       -- already on the 30% scale
      comp     out of 40       -- already on the 40% scale

    The quizzes are the only part that needs rescaling, and the only part
    where one of the two marks is thrown away.

    TODO: take the better quiz as a FRACTION of 10, multiply by 5, add
    the rest unchanged.
    """
    # best = ...
    raise NotImplementedError("course_total")


def exp1():
    print("=" * 66)
    print("EXPERIMENT 1 - turning raw marks into a course total")
    print("=" * 66)
    t = course_total(7, 9, 8, 12, 24, 32)
    print(f"""
  Quiz 1  7/10      Quiz 2  9/10     -> best is 9/10 = 0.9 -> 0.9 x 5 = 4.5
  Assign 1  8/10    Assign 2  12/15  -> 8 + 12 = 20 of 25
  Mid-term 24/30    Comp 32/40       -> 24 + 32 = 56 of 70

  TOTAL = 4.5 + 20 + 56 = {t}""")
    # what one dropped quiz is actually worth
    both_bad = course_total(7, 7, 8, 12, 24, 32)
    one_good = course_total(7, 10, 8, 12, 24, 32)
    print(f"""
  NOW PRICE THE PARTS, because the weights are not where attention
  usually goes.

    both quizzes 7/10 instead of 7 and 9   {both_bad}   ({t - both_bad:+.2f})
    a perfect second quiz                  {one_good}   ({one_good - t:+.2f})

  The entire quiz component is worth 5 marks. Going from a bad quiz to a
  perfect one moves your total by less than one mark, because only the
  better of the two counts and it is then squeezed into 5%.

  Meanwhile the comprehensive alone is worth 40 -- more than both
  assignments and both quizzes combined (25 + 5 = 30).

  >>> THE ONE OPERATIONAL CONSEQUENCE: there is NO MAKEUP for a quiz,
      for any reason. So the only thing that can actually cost you here
      is attending NEITHER quiz. Attend one, and the component is
      nearly impossible to ruin.""")
    chk = [abs(t - 80.5) < 1e-9,
           abs(course_total(0, 10, 10, 15, 30, 40) - 100.0) < 1e-9,
           abs(course_total(10, 0, 10, 15, 30, 40) - 100.0) < 1e-9,
           abs(course_total(0, 0, 0, 0, 0, 0) - 0.0) < 1e-9,
           abs(course_total(9, 7, 8, 12, 24, 32) - 80.5) < 1e-9]
    return chk, ["the worked example gives 80.5",
                 "full marks with quiz 2 only = 100",
                 "full marks with quiz 1 only = 100",
                 "all zeros = 0",
                 "quiz order does not matter"]


# =====================================================================
# EXPERIMENT 2 - one TD update, and how news travels backward
# =====================================================================

def td_update(v_now, v_next, alpha):
    """Return the updated V(S_t) under the slide's rule:

        V(S_t) <- V(S_t) + alpha * [ V(S_{t+1}) - V(S_t) ]

    TODO: one line, straight from the formula.
    """
    # return ...
    raise NotImplementedError("td_update")


def chain_after_games(n_states, games, alpha, start=0.5, terminal=1.0):
    """A chain of `n_states` states, all starting at `start`, ending in a
    terminal state worth `terminal`.

    Play `games` games. In each game EVERY state is updated once, toward
    the value its successor held AT THE START OF THAT GAME (so all the
    updates in one game see the same old table -- that is what makes the
    news travel exactly one state per game).

    Return the value table as a list of length `n_states`.

    TODO:
      - start with V = [start] * n_states
      - repeat `games` times:
          - build the list of successor values: V[1:] + [terminal]
          - build a NEW table by td_update-ing each state toward its
            successor's OLD value
          - replace V with the new table
    """
    # V = ...
    raise NotImplementedError("chain_after_games")


def exp2():
    print("=" * 66)
    print("EXPERIMENT 2 - one update, and how value flows backward")
    print("=" * 66)
    a = td_update(0.5, 1.0, 0.1)
    b = td_update(0.5, a, 0.1)
    c = td_update(0.5, 1.0, 0.5)
    print(f"""
  alpha = 0.1, our board at 0.5, greedy move into a WIN (1.0):

      gap     = 1.0 - 0.5 = 0.5
      scaled  = 0.1 x 0.5 = 0.05
      V(S_t) <- 0.5 + 0.05 = {a}

  Next game, one board EARLIER (also 0.5), moving into that board:

      V(E) <- 0.5 + 0.1 x ({a} - 0.5) = {b}

  Same first update with a bigger step, alpha = 0.5:

      V(S_t) <- 0.5 + 0.5 x 0.5 = {c}""")
    print("""
  NOW WATCH THE NEWS TRAVEL. Six boards, all at 0.5, a win at the end.
  One row per game, alpha = 0.1:
""")
    for g in (1, 2, 3, 4, 7, 20):
        V = chain_after_games(6, g, 0.1)
        print(f"    after game {g:<3} " + "  ".join(f"{x:.4f}" for x in V))
    print("""
  >>> READ THE FIRST THREE ROWS AGAIN.

      After game 1 only the LAST board has moved. After game 2 the
      second-to-last. After game 3 the third-to-last.

      The news of the win travels backward EXACTLY ONE BOARD PER GAME,
      shrunk by alpha each time. Nothing is wrong with the early rows
      -- a board four moves from the end simply has not heard yet.

      This is the single most important property of TD learning and the
      reason Unit D8 spends a whole session on it: an estimate is
      updated toward another ESTIMATE, not toward the final outcome, so
      information propagates one step per pass.""")
    V3 = chain_after_games(6, 3, 0.1)
    V1 = chain_after_games(6, 1, 0.1)
    chk = [abs(a - 0.55) < 1e-12,
           abs(b - 0.505) < 1e-12,
           abs(c - 0.75) < 1e-12,
           abs(td_update(0.5, 1.0, 0.0) - 0.5) < 1e-12,
           abs(td_update(0.5, 1.0, 1.0) - 1.0) < 1e-12,
           all(abs(x - 0.5) < 1e-12 for x in V1[:5]),
           abs(V1[5] - 0.55) < 1e-12,
           abs(V3[3] - 0.5005) < 1e-9,
           all(abs(x - 0.5) < 1e-12 for x in V3[:3])]
    return chk, ["one update gives 0.55",
                 "one board earlier gives 0.505",
                 "alpha 0.5 gives 0.75",
                 "alpha 0 changes nothing",
                 "alpha 1 jumps all the way",
                 "after one game only the last board moved",
                 "and it moved to 0.55",
                 "after three games board 4 is 0.5005",
                 "after three games boards 1-3 have not heard"]


# =====================================================================
# EXPERIMENT 3 - the slide's three step-size questions, measured
# =====================================================================

def run_games(outcomes, alpha_fn, start=0.5):
    """Play the games in `outcomes` (each 1 for a win, 0 for a loss) and
    return the list of values AFTER each game.

    `alpha_fn(n)` gives the step size for game n, counting from 1.

    TODO: walk the outcomes, call alpha_fn(n), apply td_update, and
    collect V after each game.
    """
    # V = start; out = []
    raise NotImplementedError("run_games")


def track_opponent(games, alpha_fn, p_before, p_after, switch, seed=0):
    """Play `games` games against an opponent we beat with probability
    `p_before` up to game `switch`, and `p_after` from then on.

    Return (values, truths): the value after each game, and the true win
    probability in force for each game.

    TODO: draw each outcome with random.random() < p, update V, and
    record both V and p.
    """
    # rnd = random.Random(seed)
    raise NotImplementedError("track_opponent")


def exp3():
    print("=" * 66)
    print("EXPERIMENT 3 - the three step-size questions")
    print("=" * 66)
    outcomes = [1, 1, 0]
    const = run_games(outcomes, lambda n: 0.1)
    shrink = run_games(outcomes, lambda n: 1.0 / (n + 1))
    zero = run_games(outcomes, lambda n: 0.0)
    print(f"""
  Three games -- win, win, loss -- starting from V = 0.5:

    constant alpha = 0.1     {'  '.join(f'{v:.4f}' for v in const)}
    shrinking 1/(n+1)        {'  '.join(f'{v:.4f}' for v in shrink)}
    alpha = 0                {'  '.join(f'{v:.4f}' for v in zero)}

  The shrinking row has an exact identity worth knowing: alpha_n =
  1/(n+1) makes V the PLAIN AVERAGE of the starting guess and every
  outcome so far.

      (0.5 + 1 + 1 + 0) / 4 = {(0.5 + 1 + 1 + 0) / 4}

  which is the third shrinking value exactly. So "shrinking step size"
  and "running average" are the same thing, not two ideas.""")
    print("""
  NOW THE PART THE SLIDE ASKS ABOUT AND DOES NOT ANSWER. We measure it
  instead. The opponent gives us a 0.7 win chance for 200 games, then
  changes to 0.3. Mean |V - truth| over the LAST 100 games:
""")
    rows = []
    for name, fn in (("alpha = 0 (frozen)", lambda n: 0.0),
                     ("constant 0.1", lambda n: 0.1),
                     ("constant 0.01", lambda n: 0.01),
                     ("1/(n+1), never 0", lambda n: 1.0 / (n + 1))):
        errs = []
        for seed in range(40):
            vals, truth = track_opponent(400, fn, 0.7, 0.3, 200, seed)
            errs.append(sum(abs(v - t) for v, t in
                            zip(vals[-100:], truth[-100:])) / 100)
        rows.append((name, sum(errs) / len(errs)))
    for name, e in rows:
        print(f"    {name:<22} {e:.4f}")
    # and before the switch, for contrast
    print("\n  And over games 100-200, BEFORE the opponent changes:\n")
    rows2 = []
    for name, fn in (("alpha = 0 (frozen)", lambda n: 0.0),
                     ("constant 0.1", lambda n: 0.1),
                     ("constant 0.01", lambda n: 0.01),
                     ("1/(n+1), never 0", lambda n: 1.0 / (n + 1))):
        errs = []
        for seed in range(40):
            vals, truth = track_opponent(400, fn, 0.7, 0.3, 200, seed)
            errs.append(sum(abs(v - t) for v, t in
                            zip(vals[100:200], truth[100:200])) / 100)
        rows2.append((name, sum(errs) / len(errs)))
    for name, e in rows2:
        print(f"    {name:<22} {e:.4f}")
    print("""
  >>> THE TWO TABLES DISAGREE, AND THAT IS THE WHOLE ANSWER.

      Before the change, 1/(n+1) is the BEST of the four -- it is
      averaging away the noise of a fixed opponent, which is exactly
      what an average is for.

      After the change, 1/(n+1) is among the WORST -- by game 200 its
      step size is about 1/201, so it can barely move, and it spends
      the remaining 200 games crawling away from an answer that is no
      longer true.

      So "reduce alpha to zero" is not simply right or wrong. It is
      right for a STATIONARY opponent and wrong for a CHANGING one, and
      the slide's three questions are really one question: IS THE THING
      YOU ARE ESTIMATING STILL THE SAME THING?

      Note too that constant 0.01 beats constant 0.1 before the change
      and loses to it after: the step size is a bet on how fast the
      world moves.""")
    chk = [abs(const[0] - 0.55) < 1e-12,
           abs(const[1] - 0.595) < 1e-12,
           abs(const[2] - 0.5355) < 1e-12,
           abs(shrink[0] - 0.75) < 1e-12,
           abs(shrink[2] - 0.625) < 1e-12,
           abs(shrink[2] - (0.5 + 1 + 1 + 0) / 4) < 1e-12,
           all(abs(v - 0.5) < 1e-12 for v in zero),
           dict(rows)["1/(n+1), never 0"] > dict(rows)["constant 0.1"],
           dict(rows2)["1/(n+1), never 0"] < dict(rows2)["constant 0.1"]]
    return chk, ["constant 0.1 game 1 = 0.55",
                 "constant 0.1 game 2 = 0.595",
                 "constant 0.1 game 3 = 0.5355",
                 "shrinking game 1 = 0.75",
                 "shrinking game 3 = 0.625",
                 "shrinking = the plain average",
                 "alpha 0 never moves",
                 "after the change, shrinking is WORSE than constant",
                 "before the change, shrinking is BETTER than constant"]


# =====================================================================
# EXPERIMENT 4 - greedy, exploring, and what exploration buys
# =====================================================================

def pick_move(values, eps, rnd):
    """Pick an index into `values`.

    With probability `eps` return a UNIFORMLY RANDOM index (an
    exploratory move). Otherwise return the index of the highest value,
    breaking ties by the lowest index.

    Return (index, explored) where `explored` is True only when the
    random branch was taken.

    TODO: draw rnd.random() once to choose the branch.
    """
    # if rnd.random() < eps: ...
    raise NotImplementedError("pick_move")


def learn_ttt(games, eps, alpha, truths, seed=0, update_on_explore=False,
              start=0.5):
    """A one-move stand-in for the tic-tac-toe player.

    There are len(truths) moves available. Move i wins with true
    probability truths[i]. We keep a value V[i] per move, all starting
    at `start`, choose with pick_move, play, and then -- following the
    slide -- update ONLY after a greedy move, unless
    `update_on_explore` is True.

    Return (V, n_explored, wins).

    TODO: loop over games; pick, draw the outcome with rnd.random(),
    and apply td_update to V[i] toward the outcome when allowed.
    """
    # rnd = random.Random(seed)
    raise NotImplementedError("learn_ttt")


TRUTHS = [0.3, 0.55, 0.8, 0.45]


def sweep(eps, update_on_explore, start, seeds=200, games=2000):
    """Mean wins and the fraction of seeds that end up rating move 3
    highest. Averaging over seeds is the point: one seed tells you
    nothing about a method that is this noisy.
    """
    tot = found = 0
    for sd in range(seeds):
        V, _, w = learn_ttt(games, eps, 0.1, TRUTHS, seed=sd,
                            update_on_explore=update_on_explore,
                            start=start)
        tot += w
        found += (V.index(max(V)) == 2)
    return tot / seeds, 100.0 * found / seeds


def exp4():
    print("=" * 66)
    print("EXPERIMENT 4 - exploit most of the time, explore the rest")
    print("=" * 66)
    print(f"""
  Four moves, true win chances {TRUTHS}.
  Move 3 (0.8) is best. Every value starts at 0.5, exactly as the slide
  initialises every non-terminal board.

  The textbook story is that a purely greedy player gets stuck. Let us
  check it, over 200 seeds rather than one.
""")
    g_w, g_f = sweep(0.0, False, 0.5)
    e_w, e_f = sweep(0.1, False, 0.5)
    print(f"  {'eps':<8}{'mean wins/2000':<18}finds the best move")
    for eps in (0.0, 0.01, 0.05, 0.1, 0.3):
        w, f = sweep(eps, False, 0.5)
        print(f"  {eps:<8}{w:<18.1f}{f:.1f}% of seeds")
    print("""
  >>> THE PURELY GREEDY PLAYER WINS THE MOST AND FINDS THE BEST MOVE
      ALMOST ALWAYS. Exploration only costs it wins.

      That is the opposite of the usual lesson, and it is not a bug.
      Look at where the values START.

      Every value starts at 0.5, and the true values are 0.30, 0.55,
      0.80, 0.45. So 0.5 is ABOVE the truth for moves 1 and 4. A greedy
      player tries move 1, is disappointed, watches its value fall
      below 0.5 -- and then every move it has NOT tried looks better
      than the one it has.

      THE 0.5 IS DOING THE EXPLORING. Disappointment alone sweeps the
      whole menu. This is Sutton and Barto's OPTIMISTIC INITIAL VALUES,
      and the slide's tic-tac-toe setup has it built in without saying
      so: 0.5 for every unseen board is optimistic about a losing move.
""")
    print("  So change the starting value and watch the story invert:\n")
    print(f"  {'start':<8}{'eps':<7}{'update on explore':<20}"
          f"{'wins':<9}finds best")
    rows = {}
    for st in (0.0, 0.5):
        for eps, upd in ((0.0, False), (0.1, False), (0.1, True)):
            w, f = sweep(eps, upd, st)
            rows[(st, eps, upd)] = (w, f)
            tag = "-" if eps == 0.0 else ("yes" if upd else "no  (the slide)")
            print(f"  {st:<8}{eps:<7}{tag:<20}{w:<9.1f}{f:.1f}%")
        print()
    print("""  >>> READ THE TOP TWO ROWS. With a pessimistic start of 0.0, the
      greedy player locks onto move 1 and stays -- and SO DOES THE
      EXPLORING PLAYER. Neither ever finds move 3.

      Why does exploring fail too? Because the slide's other rule says
      exploratory moves cause NO UPDATE. The player duly plays move 3,
      duly wins -- and throws the result away. It is paying the cost of
      exploring and collecting none of the information.

      The third row fixes only that: update on every move, and the
      exploring player finds the best move 98% of the time.

  >>> SO THE SLIDE'S TWO RULES ARE COUPLED, AND IT PRESENTS THEM AS
      SEPARATE BULLETS.

        "initialise every board to 0.5"  and
        "exploratory moves cause no update"

      The second is safe ONLY BECAUSE the first is optimistic. Keep the
      skip-rule and make the initialisation pessimistic, and the player
      cannot learn at all.

      The skip-rule is still not an error. It is what makes the player
      estimate the value of its OWN greedy policy rather than of a
      policy that sometimes plays at random -- the on-policy versus
      off-policy distinction that Unit D7 is entirely about. D1 just
      plants it, and pairs it with an initialisation that hides the
      cost.""")
    rnd = random.Random(7)
    i_g, e_g = pick_move([0.1, 0.9, 0.2], 0.0, rnd)
    i_t, e_t = pick_move([0.5, 0.5, 0.5], 0.0, rnd)
    _, nx3, _ = learn_ttt(2000, 0.3, 0.1, TRUTHS, seed=1)
    chk = [i_g == 1 and not e_g,
           i_t == 0 and not e_t,
           abs(nx3 / 2000 - 0.3) < 0.03,
           rows[(0.5, 0.0, False)][0] > rows[(0.5, 0.1, False)][0],
           rows[(0.5, 0.0, False)][1] > 95.0,
           rows[(0.0, 0.0, False)][1] < 1.0,
           rows[(0.0, 0.1, False)][1] < 1.0,
           rows[(0.0, 0.1, True)][1] > 95.0]
    return chk, ["greedy picks the highest value",
                 "ties break to the lowest index",
                 "eps = 0.3 explores about 30% of the time",
                 "with start 0.5, greedy OUT-WINS eps = 0.1",
                 "with start 0.5, greedy finds the best move anyway",
                 "with start 0.0, greedy never finds it",
                 "with start 0.0 and the skip-rule, nor does exploring",
                 "updating on every move rescues it"]


# =====================================================================
# EXPERIMENT 5 - which problems are RL problems?
# =====================================================================

def needs_rl(has_model, has_simulator, must_interact, labelled_data):
    """Return True if the problem calls for RL, by the slide's own test.

    The slide gives three situations in large environments:
      1. a model is known but no analytic solution is available;
      2. only a simulation of the environment is available;
      3. the only way to collect information is to interact.

    And the decisive counter-case: if the correct answers already exist
    as labelled data and no interaction is needed, it is supervised
    learning.

    TODO: return False when labelled_data is True and must_interact is
    False; otherwise True if any of the three situations holds.
    """
    # if labelled_data and not must_interact: return False
    raise NotImplementedError("needs_rl")


def exp5():
    print("=" * 66)
    print("EXPERIMENT 5 - does this problem call for RL?")
    print("=" * 66)
    cases = [
        ("chess", True, False, False, False, True),
        ("robot arm with a physics simulator", False, True, False, False, True),
        ("tuning an unmodelled chemical process", False, False, True, False, True),
        ("predicting house prices from past sales", False, False, False, True, False),
        ("recommending films, learning from clicks", False, False, True, True, True),
    ]
    print(f"\n  {'problem':<42}{'model':<8}{'sim':<6}{'interact':<10}"
          f"{'labels':<8}RL?")
    print("  " + "-" * 78)
    got = []
    for name, m, s, i, l, _ in cases:
        r = needs_rl(m, s, i, l)
        got.append(r)
        print(f"  {name:<42}{str(m):<8}{str(s):<6}{str(i):<10}{str(l):<8}"
              f"{'YES' if r else 'no'}")
    print("""
  >>> THE LAST ROW IS THE INTERESTING ONE, and it is not in the slides.

      A film recommender HAS labelled data -- every past click -- and
      yet it is an RL problem, because what you recommend now changes
      what you get to observe next. The labels only tell you about
      films you already showed.

      So "labelled data exists" is not the test. The test is the one
      from the worked example:

          DO I LEARN FROM INTERACTION AND REWARD, AND DOES WHAT I DO
          NOW CHANGE WHAT I SEE NEXT?

      House prices fail the second half: predicting a price changes
      nothing about the next house.

  AND ONE PHRASE TO NEVER WRITE: "RL versus neural networks". A neural
  network is a function-fitting tool; RL is a way of deciding what to
  learn from. "Deep RL" means using the one inside the other.""")
    chk = [got == [c[5] for c in cases],
           needs_rl(False, False, False, False) is True,
           needs_rl(False, False, False, True) is False,
           needs_rl(True, False, False, True) is False]
    return chk, ["all five problems classified correctly",
                 "no labels and no model: still RL (you must interact)",
                 "labels and no interaction: supervised, not RL",
                 "a model does not override having labels"]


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
