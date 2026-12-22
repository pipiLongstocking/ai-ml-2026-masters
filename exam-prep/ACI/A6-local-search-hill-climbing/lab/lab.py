"""
ACI A6 -- Local Search and Hill Climbing
========================================

Fill in every TODO, then run:

    python3 lab.py          # check your work
    python3 lab.py --solution

Part 1  the fitness function
Part 2  the neighbourhood
Part 3  hill climbing, and how often it fails
Part 4  the two repairs: sideways moves and random restart
Part 5  where it gets stuck
"""
import sys, random, itertools
from collections import Counter

SOLUTION = "--solution" in sys.argv
COLS = "ABCDEFGH"

# the slide's board: A4 B3 C2 D5 E4 F3 G2 H3, stored 0-indexed by column
SLIDE = (3, 2, 1, 4, 3, 2, 1, 2)


def show(q):
    out = []
    for r in range(len(q)-1, -1, -1):
        out.append(f"  {r+1} " + " ".join("Q" if q[c] == r else "."
                                          for c in range(len(q))))
    out.append("    " + " ".join(COLS[:len(q)]))
    return "\n".join(out)


# ---------------------------------------------------------------- part 1

def conflicts(q):
    """FITNESS: the number of CONFLICTING PAIRS of queens.

    q[i] is the ROW of the queen in column i. Two queens conflict if they
    share a row, or a diagonal (|row difference| == |column difference|).
    They can never share a column -- the representation gives each column
    exactly one queen.

    COUNT EACH PAIR ONCE. The usual mistake is to count i-j and j-i
    separately and get double the right answer.

    TODO: implement it.
    """
    if SOLUTION:
        n = len(q); c = 0
        for i in range(n):
            for j in range(i+1, n):
                if q[i] == q[j] or abs(q[i]-q[j]) == abs(i-j):
                    c += 1
        return c
    # TODO: your code here
    return None


def conflicts_per_queen(q):
    """The same count, broken down the way the slide lists it: for each
    queen, the pairs it makes with queens to its RIGHT.

    Return a list of (column index, count, [names of the partners]).
    Summing the counts must give conflicts(q).

    TODO: implement it.
    """
    if SOLUTION:
        n = len(q); out = []
        for i in range(n):
            ps = [f"{COLS[j]}{q[j]+1}" for j in range(i+1, n)
                  if q[i] == q[j] or abs(q[i]-q[j]) == abs(i-j)]
            out.append((i, len(ps), ps))
        return out
    # TODO: your code here
    return []


# ---------------------------------------------------------------- part 2

def successors(q):
    """The 1NN neighbourhood: move ONE queen within its OWN column.

    For an n-board that is n columns x (n-1) other rows = n(n-1) states.

    Return a list of (new_state_tuple, column_moved, new_row).

    TODO: implement it.
    """
    if SOLUTION:
        out = []
        n = len(q)
        for c in range(n):
            for r in range(n):
                if r == q[c]:
                    continue
                t = list(q); t[c] = r
                out.append((tuple(t), c, r))
        return out
    # TODO: your code here
    return []


# ---------------------------------------------------------------- part 3

def hill_climb(q, rnd, sideways=0):
    """STEEPEST-DESCENT hill climbing on the conflict count.

    Repeat:
      - score every successor
      - if the best is WORSE than where you are, stop
      - if the best EQUALS where you are, that is a sideways move: take it
        only while you have fewer than `sideways` consecutive ones
      - otherwise move to a best successor (break ties at random, with
        rnd.choice) and reset the sideways counter

    Return (final_state, steps_taken, solved) where solved means the final
    state has 0 conflicts.

    TODO: implement it.
    """
    if SOLUTION:
        cur = list(q); steps = 0; side = 0
        while True:
            cv = conflicts(cur)
            if cv == 0:
                return tuple(cur), steps, True
            scored = [(conflicts(list(s)), s) for s, _, _ in successors(cur)]
            bv = min(v for v, _ in scored)
            if bv > cv:
                return tuple(cur), steps, False
            if bv == cv:
                if side >= sideways:
                    return tuple(cur), steps, False
                side += 1
            else:
                side = 0
            cur = list(rnd.choice([s for v, s in scored if v == bv]))
            steps += 1
    # TODO: your code here
    return tuple(q), 0, False


def random_board(rnd, n=8):
    return tuple(rnd.randrange(n) for _ in range(n))


# ---------------------------------------------------------------- part 4

def p_at_least_one(p, k):
    """Probability that at least one of k independent runs succeeds,
    when each succeeds with probability p.

    TODO: implement it.
    """
    if SOLUTION:
        return 1 - (1 - p)**k
    # TODO: your code here
    return None


def expected_runs(p):
    """Expected number of runs until the FIRST success.

    TODO: implement it.
    """
    if SOLUTION:
        return 1 / p
    # TODO: your code here
    return None


# ---------------------------------------------------------------- report

def report():
    print("="*70)
    print("PART 1  the fitness function")
    print("="*70)
    print("  the slide's board:  " +
          "  ".join(f"{COLS[i]}{SLIDE[i]+1}" for i in range(8)))
    print()
    print(show(SLIDE))
    print(f"\n  h = conflicting pairs = {conflicts(SLIDE)}"
          f"      (the slide says 17)\n")
    print("  broken down the way the slide lists it, each pair counted once")
    print("  from its LEFT-hand queen:\n")
    print(f"  {'queen':<8}{'pairs':>6}   with")
    tot = 0
    for i, n, ps in conflicts_per_queen(SLIDE):
        tot += n
        if ps:
            print(f"  {COLS[i]+str(SLIDE[i]+1):<8}{n:>6}   {', '.join(ps)}")
    print(f"  {'':<8}{'-'*5:>6}")
    print(f"  {'TOTAL':<8}{tot:>6}")
    print("\n  Counting each pair once is the whole trick. Count i-j AND")
    print("  j-i and you get 34, which is the commonest exam slip here.")

    print()
    print("="*70)
    print("PART 2  the neighbourhood, and the 56 successors")
    print("="*70)
    sucs = successors(SLIDE)
    print(f"  1NN: move ONE queen within its own column")
    print(f"      8 columns x 7 other rows = {len(sucs)} successors\n")
    vals = [conflicts(list(s)) for s, _, _ in sucs]
    cnt = Counter(vals); best = min(vals)
    print(f"  {'h':>4}{'successors':>13}")
    for v in sorted(cnt):
        print(f"  {v:>4}{cnt[v]:>13}   {'#'*cnt[v]}")
    print(f"\n  best successor value   h = {best}      (the slide says 12)")
    print(f"  how many tie at it     {cnt[best]}           (the slide says 8)")
    print(f"\n  the {cnt[best]} best moves:")
    for s, c, r in sucs:
        if conflicts(list(s)) == best:
            print(f"      column {COLS[c]}: row {SLIDE[c]+1} -> row {r+1}")
    print(f"\n  Hill climbing picks ONE OF THESE ARBITRARILY and the board")
    print(f"  goes from {conflicts(SLIDE)} to {best}.")
    print()
    print("  a bigger neighbourhood, for comparison -- 2NN on a 4-board:")
    print("      move TWO queens: C(4,2) = 6 pairs x 3 x 3 = 54 neighbours")
    print("      against 1NN's 4 x 3 = 12")
    print("  A larger neighbourhood sees further and gets stuck less often,")
    print("  and every step costs more to evaluate. No universal answer.")

    print()
    print("="*70)
    print("PART 3  how often does plain hill climbing work?")
    print("="*70)
    rnd = random.Random(2026)
    TRIALS = 1000
    solved = stuck = 0; ssteps = bsteps = 0
    for _ in range(TRIALS):
        f, st, ok = hill_climb(random_board(rnd), rnd, 0)
        if ok: solved += 1; ssteps += st
        else:  stuck += 1;  bsteps += st
    p_meas = solved / TRIALS
    print(f"  {TRIALS} random starting boards, plain steepest descent:\n")
    print(f"      solved        {solved:>5}   ({100*p_meas:.1f}%)")
    print(f"      got stuck     {stuck:>5}   ({100*stuck/TRIALS:.1f}%)")
    print(f"      mean steps when it succeeded   {ssteps/max(solved,1):.1f}")
    print(f"      mean steps when it got stuck   {bsteps/max(stuck,1):.1f}")
    print(f"\n  >>> IT FAILS ABOUT SIX TIMES OUT OF SEVEN. And when it works,")
    print(f"      it works in about four moves -- from ~20 conflicts to 0.")
    print(f"      Very fast, and usually wrong. That is the whole character")
    print(f"      of hill climbing.")

    print()
    print("="*70)
    print("PART 4  the two repairs")
    print("="*70)
    rnd = random.Random(2026)
    solved2 = 0; s2 = 0
    for _ in range(TRIALS):
        f, st, ok = hill_climb(random_board(rnd), rnd, 100)
        if ok: solved2 += 1; s2 += st
    print(f"  (a) SIDEWAYS MOVES -- accept an EQUAL move, up to 100 of them\n")
    print(f"      {'':<22}{'solved':>10}{'mean steps':>13}")
    print(f"      {'plain':<22}{100*p_meas:>9.1f}%{ssteps/max(solved,1):>13.1f}")
    print(f"      {'with sideways moves':<22}{100*solved2/TRIALS:>9.1f}%"
          f"{s2/max(solved2,1):>13.1f}")
    print(f"\n      >>> From {100*p_meas:.1f}% to {100*solved2/TRIALS:.1f}% by "
          f"changing ONE COMPARISON from < to <=.")
    print(f"          The cost is about five times as many steps.")
    print(f"\n          Why so large an effect? The landscape is full of")
    print(f"          PLATEAUX, not sharp peaks. A board at h = 1 usually has")
    print(f"          neighbours also at h = 1, and from one of THOSE a")
    print(f"          downhill move exists. Plain hill climbing stops at the")
    print(f"          edge of a flat field; this walks across it.")
    print()
    print(f"  (b) RANDOM RESTART -- when stuck, start again somewhere else\n")
    print(f"      P(at least one success in k runs) = 1 - (1-p)^k")
    print(f"      expected runs until the first success = 1/p\n")
    print(f"      with the measured p = {p_meas:.3f}:\n")
    print(f"      {'k':>6}{'P(success)':>14}")
    for k in (1, 3, 5, 10, 20, 50):
        print(f"      {k:>6}{p_at_least_one(p_meas, k):>14.4f}")
    rnd2 = random.Random(99)
    TR2 = 300; tot_r = 0
    for _ in range(TR2):
        k = 0
        while k < 500:
            k += 1
            f, st, ok = hill_climb(random_board(rnd2), rnd2, 0)
            if ok: break
        tot_r += k
    print(f"\n      MEASURED over {TR2} full random-restart runs:")
    print(f"          mean restarts until the first solution  {tot_r/TR2:.2f}")
    print(f"          predicted by 1/p                        "
          f"{expected_runs(p_meas):.2f}")
    print(f"\n      >>> AN ALGORITHM THAT FAILS MOST OF THE TIME IS STILL")
    print(f"          USEFUL IF FAILURE IS CHEAP AND DETECTABLE. A failed")
    print(f"          run costs about three moves, and you KNOW it failed")
    print(f"          because h > 0. Seven tries at four moves each is")
    print(f"          thirty moves on a space of 8^8 = {8**8:,} boards.")

    print()
    print("="*70)
    print("PART 5  where does it get stuck?")
    print("="*70)
    rnd3 = random.Random(5)
    stuck_at = []
    for _ in range(600):
        f, st, ok = hill_climb(random_board(rnd3), rnd3, 0)
        if not ok: stuck_at.append(conflicts(list(f)))
    c = Counter(stuck_at)
    print(f"  over 600 runs of plain hill climbing, {len(stuck_at)} got stuck.")
    print(f"  at what fitness did they stop?\n")
    print(f"  {'h':>4}{'times':>8}")
    for v in sorted(c):
        print(f"  {v:>4}{c[v]:>8}   {'#'*min(c[v]//8, 44)}")
    print(f"\n  >>> MORE THAN HALF OF ALL FAILURES STOP AT h = 1 -- a single")
    print(f"      conflicting pair, with no move of any ONE queen that")
    print(f"      removes it.")
    print(f"\n      That is the slide's remark about a local optimum sitting")
    print(f"      'just 5 steps away' from a solution. Near in state space,")
    print(f"      and unreachable by descent.")
    print(f"\n  The three ways a landscape defeats a hill climber:")
    print(f"      LOCAL OPTIMUM  every neighbour is worse; it stops, and has")
    print(f"                     no way to know it stopped early")
    print(f"      PLATEAU        no neighbour is better OR worse; no direction")
    print(f"      RIDGE          every single move goes downhill even though a")
    print(f"                     combination would go up -- the neighbourhood")
    print(f"                     cannot express the move that would help")


# ---------------------------------------------------------------- checks

def check():
    passed = failed = 0
    def ok(name, got, want, tol=0.0):
        nonlocal passed, failed
        try:
            good = (abs(got-want) <= tol) if isinstance(want, (int, float)) \
                   and not isinstance(want, bool) else (got == want)
        except TypeError:
            good = False
        if good:
            passed += 1; print(f"  [PASS] {name}")
        else:
            failed += 1; print(f"  [FAIL] {name}: got {got!r}, expected {want!r}")

    print("\nchecking part 1 ...")
    ok("the slide's board scores 17", conflicts(SLIDE), 17)
    ok("a solved 4-board scores 0", conflicts((1,3,0,2)), 0)
    ok("the 4-diagonal scores 6", conflicts((0,1,2,3)), 6)
    ok("a column clash", conflicts((0,2,0,2)), 2)
    ok("pairs counted ONCE, not twice", conflicts((0,0)), 1)
    cpq = conflicts_per_queen(SLIDE)
    ok("per-queen counts sum to 17",
       sum(n for _, n, _ in cpq) if cpq else None, 17)
    ok("the per-queen counts match the slide",
       [n for _, n, _ in cpq][:7] if cpq else None, [3,4,2,3,2,2,1])

    print("\nchecking part 2 ...")
    s = successors(SLIDE)
    ok("56 successors on an 8-board", len(s), 56)
    ok("12 successors on a 4-board", len(successors((0,1,2,3))), 12)
    ok("each successor differs in one column",
       all(sum(1 for a, b in zip(SLIDE, t) if a != b) == 1 for t, _, _ in s)
       if s else None, True)
    vals = [conflicts(list(t)) for t, _, _ in s] if s else []
    ok("the best successor is 12", min(vals) if vals else None, 12)
    ok("eight of them tie at 12",
       sum(1 for v in vals if v == 12) if vals else None, 8)

    print("\nchecking part 3 ...")
    rnd = random.Random(2026)
    f, st, done = hill_climb((1,3,0,2), rnd, 0)
    ok("a solved board needs no steps", (st, done), (0, True))
    solved = 0
    rnd = random.Random(2026)
    for _ in range(300):
        _, _, o = hill_climb(random_board(rnd), rnd, 0)
        if o: solved += 1
    ok("plain hill climbing solves roughly 15%", solved/300, 0.15, 0.06)
    ok("so it fails more often than it succeeds", (solved/300) < 0.5, True)

    print("\nchecking part 4 ...")
    rnd = random.Random(2026)
    solved2 = 0
    for _ in range(300):
        _, _, o = hill_climb(random_board(rnd), rnd, 100)
        if o: solved2 += 1
    ok("sideways moves lift it above 90%", solved2/300 > 0.90, True)
    ok("and that is a big jump", (solved2 - solved) > 180, True)
    ok("P(success) with k=1 is p", p_at_least_one(0.146, 1), 0.146, 1e-9)
    ok("P(success) with k=10", p_at_least_one(0.146, 10), 0.7943, 1e-3)
    ok("P(success) with k=20", p_at_least_one(0.146, 20), 0.9577, 1e-3)
    _p5, _p6 = p_at_least_one(0.146, 5), p_at_least_one(0.146, 6)
    ok("P rises with k",
       (_p5 < _p6) if (_p5 is not None and _p6 is not None) else None, True)
    ok("expected runs is 1/p", expected_runs(0.146), 6.8493, 1e-3)
    ok("expected runs for p=0.5", expected_runs(0.5), 2.0, 1e-9)

    print("\nchecking part 5 ...")
    rnd = random.Random(5)
    stuck_at = []
    for _ in range(300):
        f, _, o = hill_climb(random_board(rnd), rnd, 0)
        if not o: stuck_at.append(conflicts(list(f)))
    ok("some runs do get stuck", len(stuck_at) > 0, True)
    _sa = [v for v in stuck_at if v is not None]
    ok("most failures stop at h = 1 or 2",
       (sum(1 for v in _sa if v <= 2)/len(_sa) > 0.85) if _sa else None, True)
    ok("none gets stuck at h = 0 (that would be solved)",
       any(v == 0 for v in _sa) if _sa else None, False)

    print(f"\n{passed} passed, {failed} failed")
    return failed


if __name__ == "__main__":
    if SOLUTION:
        report(); print()
    n = check()
    if not SOLUTION and n:
        print("\nFill in the TODOs above. Run with --solution to see the answers.")
