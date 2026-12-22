"""
ACI A5 -- Designing Heuristics
==============================

Fill in every TODO, then run:

    python3 lab.py          # check your work
    python3 lab.py --solution

Part 1  the two 8-puzzle heuristics
Part 2  dominance -- is one simply better?
Part 3  does the better heuristic really do less work?
Part 4  the effective branching factor b*
Part 5  designing heuristics for a NEW problem: n-queens
"""
import sys, heapq, itertools, random

SOLUTION = "--solution" in sys.argv

GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)     # 0 is the blank
START = (0, 7, 2, 8, 3, 4, 6, 1, 5)    # the slide's activity board

def show(s):
    return "\n".join("  " + " ".join("_" if v == 0 else str(v)
                                     for v in s[r*3:r*3+3]) for r in range(3))

# ---------------------------------------------------------------- part 1

def h1(s):
    """Number of MISPLACED TILES.

    Count tiles that are not on their goal square. DO NOT COUNT THE BLANK --
    the blank is not a tile, and counting it can make the heuristic
    inadmissible.

    TODO: implement it.
    """
    if SOLUTION:
        return sum(1 for i, v in enumerate(s) if v != 0 and v != GOAL[i])
    # TODO: your code here
    return None


def h2(s):
    """Sum of MANHATTAN DISTANCES of the tiles from their goal squares.

    For each tile (not the blank), add |row difference| + |col difference|
    between where it is and where it belongs. Index i is at
    row i // 3, column i % 3.

    TODO: implement it.
    """
    if SOLUTION:
        t = 0
        for i, v in enumerate(s):
            if v == 0:
                continue
            g = GOAL.index(v)
            t += abs(i // 3 - g // 3) + abs(i % 3 - g % 3)
        return t
    # TODO: your code here
    return None


# ---------------------------------------------------------------- part 2

def scramble(rnd, n):
    """n random legal moves back from the goal -- always solvable."""
    s = list(GOAL)
    for _ in range(n):
        b = s.index(0); r, c = divmod(b, 3)
        moves = [(r+dr, c+dc) for dr, dc in ((1,0),(-1,0),(0,1),(0,-1))
                 if 0 <= r+dr < 3 and 0 <= c+dc < 3]
        nr, nc = rnd.choice(moves); nb = nr*3 + nc
        s[b], s[nb] = s[nb], s[b]
    return tuple(s)


def dominates(ha, hb, states):
    """Does ha dominate hb? True when ha(n) >= hb(n) for EVERY state.

    Return (ok, counterexamples) -- the list of states where ha(n) < hb(n).

    TODO: implement it.
    """
    if SOLUTION:
        bad = [s for s in states if ha(s) < hb(s)]
        return (len(bad) == 0), bad
    # TODO: your code here
    return False, []


# ---------------------------------------------------------------- part 3

def astar(start, h):
    """A* on the 8-puzzle. Goal test on EXPANSION, as always.

    Moves: the BLANK swaps with an orthogonally adjacent square.
    Every move costs 1.

    Return (depth, expanded) -- the cost of the solution and the number of
    nodes popped. Push (f, g, tiebreak, state) so the heap never has to
    compare two states.

    TODO: implement it.
    """
    if SOLUTION:
        cnt = itertools.count()
        fr = [(h(start), 0, next(cnt), start)]
        best = {start: 0}; seen = set(); expanded = 0
        while fr:
            f, g, _, s = heapq.heappop(fr)
            if s in seen:
                continue
            seen.add(s); expanded += 1
            if s == GOAL:
                return g, expanded
            b = s.index(0); r, c = divmod(b, 3)
            for dr, dc in ((1,0),(-1,0),(0,1),(0,-1)):
                nr, nc = r+dr, c+dc
                if not (0 <= nr < 3 and 0 <= nc < 3):
                    continue
                nb = nr*3 + nc
                l = list(s); l[b], l[nb] = l[nb], l[b]; ns = tuple(l)
                if g + 1 < best.get(ns, 1 << 60):
                    best[ns] = g + 1
                    heapq.heappush(fr, (g + 1 + h(ns), g + 1, next(cnt), ns))
        return None, expanded
    # TODO: your code here
    return None, 0


HEADLINE = (2, 8, 3, 1, 5, 6, 0, 4, 7)   # optimal solution at depth 12


# ---------------------------------------------------------------- part 4

def bstar(N, d):
    """The EFFECTIVE BRANCHING FACTOR.

    Solve for b in   N + 1 = 1 + b + b^2 + ... + b^d

    The left side of that sum grows with b, so bisect on
    [1.0000001, 1000.0]. 200 iterations is plenty.

    TODO: implement it.
    """
    if SOLUTION:
        lo, hi = 1.0000001, 1000.0
        for _ in range(200):
            mid = (lo + hi) / 2
            if sum(mid**i for i in range(d+1)) - (N+1) < 0:
                lo = mid
            else:
                hi = mid
        return (lo + hi) / 2
    # TODO: your code here
    return None


# ---------------------------------------------------------------- part 5

def conflicts(q):
    """n-queens: q[i] is the COLUMN of the queen in row i.

    Count ATTACKING PAIRS. Two queens attack if they share a column or a
    diagonal (|col difference| == |row difference|). They can never share a
    row, because the representation gives each row one queen.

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


def safe_queens(q):
    """H3: how many queens are attacked by NO other queen.

    TODO: implement it.
    """
    if SOLUTION:
        n = len(q)
        return sum(1 for i in range(n)
                   if all(not (q[i] == q[j] or abs(q[i]-q[j]) == abs(i-j))
                          for j in range(n) if j != i))
    # TODO: your code here
    return None


# ---------------------------------------------------------------- report

def report():
    print("="*70)
    print("PART 1  the two 8-puzzle heuristics")
    print("="*70)
    print("  start:"); print(show(START))
    print("  goal:");  print(show(GOAL))
    print(f"\n  h1(S) = misplaced tiles = {h1(START)}      (the slide says 8)")
    terms = []
    for i, v in enumerate(START):
        if v == 0: continue
        g = GOAL.index(v)
        terms.append((v, abs(i//3 - g//3) + abs(i%3 - g%3)))
    terms.sort()
    print(f"  h2(S) = Manhattan, tile by tile:")
    print("        " + " + ".join(str(d) for _, d in terms)
          + f" = {h2(START)}      (the slide says 18)")
    print(f"\n  h1(S) <= h2(S)?   {h1(START)} <= {h2(START)}  ->"
          f"  {h1(START) <= h2(START)}")
    print()
    print("  WHERE THEY CAME FROM. The real rule is: a tile moves A -> B if")
    print("  (a) A is adjacent to B AND (b) B is blank.")
    print("      drop (a) and (b)  -> tiles teleport      -> h1")
    print("      drop (b) only     -> tiles pass through  -> h2")
    print("      drop nothing      -> the real puzzle     -> h*")
    print("  Each heuristic is the EXACT COST OF A RELAXED PROBLEM, so each")
    print("  is admissible with no checking: the relaxed game allows every")
    print("  move the real one does and more, so it can never cost more.")

    print()
    print("="*70)
    print("PART 2  dominance")
    print("="*70)
    rnd = random.Random(7)
    states = list({scramble(rnd, rnd.randint(1, 40)) for _ in range(4000)})
    ok, bad = dominates(h2, h1, states)
    print(f"  random states tested        {len(states)}")
    print(f"  states where h2(n) < h1(n)  {len(bad)}")
    print(f"  h2 dominates h1?            {ok}\n")
    print("  And the reason is structural, not luck: every misplaced tile")
    print("  adds exactly 1 to h1 and AT LEAST 1 to h2, since a tile off its")
    print("  square is at least one move from home.")
    print("\n  >>> AMONG ADMISSIBLE HEURISTICS, BIGGER IS BETTER. A larger")
    print("      value is closer to h*, so more informative, and")
    print("      admissibility guarantees it still cannot overshoot.")

    print()
    print("="*70)
    print("PART 3  does the better heuristic do less work?")
    print("="*70)
    print("  one puzzle, optimal solution at depth 12:")
    print(show(HEADLINE))
    print()
    print(f"  {'heuristic':<24}{'depth':>7}{'expanded':>11}{'b*':>9}")
    print("  " + "-"*51)
    res = {}
    for name, h in [("h = 0  (uniform-cost)", lambda s: 0),
                    ("h1 misplaced tiles", h1),
                    ("h2 Manhattan", h2)]:
        d, e = astar(HEADLINE, h)
        res[name] = (d, e)
        b = bstar(e, d) if (e and d) else None
        print(f"  {name:<24}{d:>7}{e:>11}{(f'{b:.4f}' if b else '-'):>9}")
    e0 = res["h = 0  (uniform-cost)"][1]
    e1 = res["h1 misplaced tiles"][1]
    e2 = res["h2 Manhattan"][1]
    print()
    print("  ALL THREE RETURN DEPTH 12 -- all three are admissible, so all")
    print("  three are optimal. Only the WORK differs:")
    print(f"      h2 expands {e0/e2:.1f}x fewer nodes than h = 0")
    print(f"      h2 expands {e1/e2:.1f}x fewer nodes than h1")

    print()
    print("="*70)
    print("PART 4  the effective branching factor b*")
    print("="*70)
    print("  N + 1 = 1 + b* + (b*)^2 + ... + (b*)^d\n")
    print(f"  {'N':>8}{'d':>5}{'b*':>10}   check: sum of b*^i")
    print("  " + "-"*48)
    for N, d in [(12, 3), (52, 5), (100, 3), (1000, 5)]:
        b = bstar(N, d)
        print(f"  {N:>8}{d:>5}{b:>10.4f}   "
              f"{sum(b**i for i in range(d+1)):.2f}  vs  N+1 = {N+1}")
    print()
    print("  Notice N = 100 at depth 3 gives a WORSE b* than N = 1000 at")
    print("  depth 5. Raw node counts are not comparable across depths.")
    print("  That is exactly why b* exists.")
    print("\n  A well-designed heuristic drives b* toward 1. At b* = 1 the")
    print("  search walked straight to the answer with no branching at all.")

    print()
    print("="*70)
    print("PART 5  designing heuristics for n-queens")
    print("="*70)
    n = 4; tp = n*(n-1)//2
    print(f"  state = the COLUMN of the queen in each row.")
    print(f"  on a {n}x{n} board there are C({n},2) = {tp} pairs.\n")
    print(f"  {'state':<16}{'H2 conflicting':>16}{'H1 non-conf':>14}"
          f"{'H3 safe':>10}")
    print("  " + "-"*56)
    for q in [(1,3,0,2), (2,0,3,1), (0,2,0,2), (0,1,2,3)]:
        print(f"  {str(q):<16}{conflicts(q):>16}{tp-conflicts(q):>14}"
              f"{safe_queens(q):>10}")
    print()
    print(f"  H1 = non-conflicting pairs  MAXIMISE, goal value {tp}")
    print(f"  H2 = conflicting pairs      MINIMISE, goal value 0")
    print(f"  H3 = number of safe queens  MAXIMISE, goal value {n}")
    print()
    print(f"  >>> H1 AND H2 ARE THE SAME HEURISTIC: H1 = {tp} - H2.")
    print("      Maximising one is identical to minimising the other.")
    print("      They are not two ideas; they are one idea written twice.")
    print()
    print("  >>> H3 IS GENUINELY DIFFERENT, AND WEAKER. Look at (0,2,0,2):")
    print(f"      {conflicts((0,2,0,2))} conflicting pairs but "
          f"{safe_queens((0,2,0,2))} safe queens, because every queen is")
    print("      attacked by someone. H3 collapses many distinct states onto")
    print("      the same value 0, where H2 still tells them apart. A")
    print("      heuristic that cannot distinguish bad states gives the")
    print("      search nothing to descend.")
    print()
    print("  how big is the space?")
    print(f"    {'n':>4}{'n!':>10}{'solutions':>12}")
    for nn in (4, 6, 8):
        f = 1
        for k in range(1, nn+1): f *= k
        sols = sum(1 for p in itertools.permutations(range(nn))
                   if conflicts(p) == 0)
        print(f"    {nn:>4}{f:>10}{sols:>12}")
    print("\n  Solutions get rarer as a fraction: 2/24 is one in 12,")
    print("  92/40320 is one in 438. Far too many states to enumerate, and")
    print("  the PATH is of no interest -- only the final board. That is")
    print("  exactly the shape of problem local search was invented for,")
    print("  which is where the next unit starts.")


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
    ok("h1 at the goal is 0", h1(GOAL), 0)
    ok("h2 at the goal is 0", h2(GOAL), 0)
    ok("h1(S) matches the slide", h1(START), 8)
    ok("h2(S) matches the slide", h2(START), 18)
    ok("h1 ignores the blank", h1((1,2,3,4,5,6,7,0,8)), 1)
    ok("h2 on a one-move board", h2((1,2,3,4,5,6,7,0,8)), 1)

    print("\nchecking part 2 ...")
    rnd = random.Random(7)
    sts = list({scramble(rnd, rnd.randint(1, 40)) for _ in range(2000)})
    okd, bad = dominates(h2, h1, sts)
    ok("h2 dominates h1", okd, True)
    ok("no counterexamples", len(bad) if bad is not None else None, 0)
    okd2, _ = dominates(h1, h2, sts)
    ok("h1 does NOT dominate h2", okd2, False)

    print("\nchecking part 3 ...")
    d, e = astar(GOAL, h2)
    ok("A* on the goal returns depth 0", d, 0)
    d0, e0 = astar(HEADLINE, lambda s: 0)
    d1, e1 = astar(HEADLINE, h1)
    d2, e2 = astar(HEADLINE, h2)
    ok("h=0 finds depth 12", d0, 12)
    ok("h1 finds depth 12", d1, 12)
    ok("h2 finds depth 12", d2, 12)
    ok("h=0 expanded", e0, 1814)
    ok("h1 expanded", e1, 90)
    ok("h2 expanded", e2, 36)
    ok("better heuristic, strictly less work",
       (e0 > e1 > e2) if (e0 and e1 and e2) else None, True)

    print("\nchecking part 4 ...")
    ok("b* for N=52, d=5", bstar(52, 5), 1.9167, 1e-3)
    ok("b* for N=12, d=3", bstar(12, 3), 1.8761, 1e-3)
    ok("b* for N=1000, d=5", bstar(1000, 5), 3.7421, 1e-3)
    b = bstar(52, 5)
    ok("and it satisfies the equation",
       sum(b**i for i in range(6)) if b is not None else None, 53.0, 1e-4)
    ok("b* of the h2 run", bstar(36, 12), 1.1608, 1e-3)
    ok("b* of the h=0 run", bstar(1814, 12), 1.7405, 1e-3)
    _b = [bstar(36,12), bstar(90,12), bstar(1814,12)]
    ok("better heuristic -> b* closer to 1",
       (_b[0] < _b[1] < _b[2]) if all(x is not None for x in _b) else None,
       True)

    print("\nchecking part 5 ...")
    ok("a solution has 0 conflicts", conflicts((1,3,0,2)), 0)
    ok("the other 4-solution", conflicts((2,0,3,1)), 0)
    ok("the main diagonal is all-conflicting", conflicts((0,1,2,3)), 6)
    ok("a column clash counts", conflicts((0,2,0,2)), 2)
    ok("safe queens at a solution", safe_queens((1,3,0,2)), 4)
    ok("safe queens on the diagonal", safe_queens((0,1,2,3)), 0)
    ok("H3 cannot tell (0,2,0,2) from the diagonal",
       safe_queens((0,2,0,2)), 0)
    _c = [conflicts(p) for p in itertools.permutations(range(4))]
    ok("H1 = 6 - H2 on every 4-board",
       all(c is not None and c + (6 - c) == 6 for c in _c) if _c else None,
       True)
    ok("4-queens has 2 solutions",
       sum(1 for c in _c if c == 0), 2)
    ok("8-queens has 92 solutions",
       sum(1 for p in itertools.permutations(range(8))
           if conflicts(p) == 0), 92)

    print(f"\n{passed} passed, {failed} failed")
    return failed


if __name__ == "__main__":
    if SOLUTION:
        report(); print()
    n = check()
    if not SOLUTION and n:
        print("\nFill in the TODOs above. Run with --solution to see the answers.")
