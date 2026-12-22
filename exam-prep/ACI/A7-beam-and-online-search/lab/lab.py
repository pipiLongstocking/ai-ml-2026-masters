"""
ACI A7 -- Beam Search and Online Search
=======================================

Fill in every TODO, then run:

    python3 lab.py
    python3 lab.py --solution

Part 1  local beam search from its four-step definition
Part 2  the slide's worked step, k = 2
Part 3  a beam of k vs k independent hill climbs
Part 4  stochastic beam search, and the knob nobody mentions
Part 5  the two slide exercises
Part 6  online search: what the missing map costs
"""
import sys, random
from collections import deque, Counter

SOLUTION = "--solution" in sys.argv
SLIDE = (3, 2, 1, 4, 3, 2, 1, 2)   # A4 B3 C2 D5 E4 F3 G2 H3, rows bottom-up


def conf(q):
    n = len(q); c = 0
    for i in range(n):
        for j in range(i+1, n):
            if q[i] == q[j] or abs(q[i]-q[j]) == abs(i-j):
                c += 1
    return c


def successors(q):
    out = []; n = len(q)
    for c in range(n):
        for r in range(n):
            if r == q[c]:
                continue
            t = list(q); t[c] = r
            out.append((tuple(t), c, r))
    return out


# ---------------------------------------------------------------- part 1

def beam_step(states, k):
    """ONE step of LOCAL BEAM SEARCH.

    Given the current list of `states`:
      - generate the successors of EVERY state
      - put them all in ONE pool
      - return the k best (lowest conflict count)

    THE WHOLE POINT: the pool is shared. Do NOT take the best successor of
    each state separately -- rank all k x b candidates together, so one
    good branch can take every slot.

    Return a list of k state tuples.

    TODO: implement it.
    """
    if SOLUTION:
        pool = []
        for s in states:
            for t, _, _ in successors(s):
                pool.append((conf(t), t))
        pool.sort(key=lambda z: z[0])
        return [t for _, t in pool[:k]]
    # TODO: your code here
    return []


def beam_search(k, rnd, maxiter=120):
    """Run local beam search from k random boards.

    Repeat up to maxiter times:
      - if ANY current state has 0 conflicts, you have solved it
      - otherwise take a beam_step

    Stop early if the beam stops changing (the same set of states twice in
    a row means it is stuck).

    Return (solved, iterations).

    TODO: implement it.
    """
    if SOLUTION:
        cur = [tuple(rnd.randrange(8) for _ in range(8)) for _ in range(k)]
        for it in range(maxiter):
            if any(conf(s) == 0 for s in cur):
                return True, it
            nxt = beam_step(cur, k)
            if set(nxt) == set(cur):
                return False, it
            cur = nxt
        return False, maxiter
    # TODO: your code here
    return False, 0


# ---------------------------------------------------------------- part 3

def hill_climb(q, rnd):
    """Plain steepest-descent hill climbing, for the comparison."""
    cur = list(q)
    while True:
        cv = conf(cur)
        if cv == 0:
            return True
        sc = [(conf(s), s) for s, _, _ in successors(cur)]
        bv = min(v for v, _ in sc)
        if bv >= cv:
            return False
        cur = list(rnd.choice([s for v, s in sc if v == bv]))


# ---------------------------------------------------------------- part 4

def sample_beam(states, k, rnd, power):
    """ONE step of STOCHASTIC BEAM SEARCH.

    Same pool as beam_step, but instead of taking the k best, DRAW k of
    them at random with probability proportional to

        (h_max - h + 1) ** power

    where h_max is the worst value in the pool. Note the shape: a LOW
    conflict count must get a HIGH weight, because we are minimising.

    `power` is the selection pressure. power = 1 is nearly uniform;
    large power concentrates nearly all the probability on the best few.

    Return a list of k state tuples.

    TODO: implement it.
    """
    if SOLUTION:
        pool = []
        for s in states:
            for t, _, _ in successors(s):
                pool.append((conf(t), t))
        mh = max(v for v, _ in pool)
        w = [(mh - v + 1) ** power for v, _ in pool]
        tot = sum(w)
        out = []
        for _ in range(k):
            x = rnd.random() * tot; acc = 0
            for (v, t), ww in zip(pool, w):
                acc += ww
                if acc >= x:
                    out.append(t); break
            else:
                out.append(pool[0][1])
        return out
    # TODO: your code here
    return []


def stochastic_beam_search(k, rnd, power, maxiter=120):
    if SOLUTION:
        cur = [tuple(rnd.randrange(8) for _ in range(8)) for _ in range(k)]
        for it in range(maxiter):
            if any(conf(s) == 0 for s in cur):
                return True, it
            nxt = sample_beam(cur, k, rnd, power)
            if set(nxt) == set(cur):
                return False, it
            cur = nxt
        return False, maxiter
    cur = [tuple(rnd.randrange(8) for _ in range(8)) for _ in range(k)]
    for it in range(maxiter):
        if any(conf(s) == 0 for s in cur):
            return True, it
        nxt = sample_beam(cur, k, rnd, power)
        if not nxt or set(nxt) == set(cur):
            return False, it
        cur = nxt
    return False, maxiter


# ---------------------------------------------------------------- part 5

def next_beam(successor_values, k, maximise):
    """Slide Exercise 1.

    `successor_values` is a dict {name: value}. Return the names of the k
    states that form the next beam, best first.

    TWO TRAPS:
      - the CURRENT states are not candidates; they are replaced
      - the answer flips completely if you maximise instead of minimise

    TODO: implement it.
    """
    if SOLUTION:
        items = sorted(successor_values.items(),
                       key=lambda z: -z[1] if maximise else z[1])
        return [n for n, _ in items[:k]]
    # TODO: your code here
    return []


def single_point_crossover(p1, p2, point):
    """Slide Exercise 2, part 1.

    Cut both parents after `point` positions and swap the tails.
    Return (child1, child2) as lists.

    TODO: implement it.
    """
    if SOLUTION:
        return p1[:point] + p2[point:], p2[:point] + p1[point:]
    # TODO: your code here
    return None, None


def roulette_shares(fitness):
    """Slide Exercise 2, part 2.

    Given {name: fitness}, return {name: share of the wheel as a fraction}.

    TODO: implement it.
    """
    if SOLUTION:
        tot = sum(fitness.values())
        return {k: v/tot for k, v in fitness.items()}
    # TODO: your code here
    return {}


# ---------------------------------------------------------------- part 6

GRID = ["S.#.......",
        ".#...##...",
        ".#.#....#.",
        "...#.##.#.",
        "##.#....#.",
        "...#.##...",
        ".#....#.#.",
        ".#.##.#.#.",
        "......#..G"]
HH = len(GRID); WW = len(GRID[0])


def neighbours(p):
    r, c = p
    for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        nr, nc = r+dr, c+dc
        if 0 <= nr < HH and 0 <= nc < WW and GRID[nr][nc] != '#':
            yield (nr, nc)


def offline_shortest():
    """OFFLINE search: the map is known, so BFS finds the shortest route.

    Return the number of MOVES in the shortest path from (0,0) to the
    bottom-right cell.

    This costs NO physical movement -- it all happens inside the agent.

    TODO: implement it.
    """
    if SOLUTION:
        start = (0, 0); goal = (HH-1, WW-1)
        d = {start: 0}; q = deque([start])
        while q:
            p = q.popleft()
            for n in neighbours(p):
                if n not in d:
                    d[n] = d[p] + 1; q.append(n)
        return d.get(goal)
    # TODO: your code here
    return None


def online_walk():
    """ONLINE search: the map is UNKNOWN.

    The agent explores depth-first, and when it reaches a cell with no
    unvisited neighbour it must PHYSICALLY WALK BACK one cell.

    Count every real move -- forward steps AND backtracks.

    Return the number of moves made before reaching the goal.

    TODO: implement it.
    """
    if SOLUTION:
        start = (0, 0); goal = (HH-1, WW-1)
        seen = {start}; parent = {start: None}
        cur = start; moves = 0
        while cur != goal:
            nxt = None
            for n in neighbours(cur):
                if n not in seen:
                    nxt = n; break
            if nxt is not None:
                seen.add(nxt); parent[nxt] = cur; cur = nxt
            else:
                cur = parent[cur]
                if cur is None:
                    return None
            moves += 1
        return moves
    # TODO: your code here
    return None


# ---------------------------------------------------------------- report

def report():
    print("="*70)
    print("PART 1-2  the slide's worked step, k = 2")
    print("="*70)
    print(f"  the board:  A4 B3 C2 D5 E4 F3 G2 H3     h = {conf(SLIDE)}"
          f"   (slide: 17)")
    S = successors(SLIDE)
    best = min(conf(s) for s, _, _ in S)
    ties = [(c, r) for s, c, r in S if conf(s) == best]
    print(f"  successors: {len(S)}   (slide: 56)")
    print(f"  best h:     {best}    (slide: 12)")
    print(f"  tied at it: {len(ties)}    (slide: 8)\n")
    print("  the slide lists the eight best as:")
    print("      Queen 2: Row 1 or Row 3     Queen 5: Row 2 or Row 8")
    print("      Queen 6: Row 1 or Row 3     Queen 7: Row 2 or Row 8\n")
    print("  computed, converting bottom-up row r to the slide's 8-r:")
    by = {}
    for c, r in ties:
        by.setdefault(c+1, []).append(8-r)
    for c in sorted(by):
        print(f"      Queen {c}: Row "
              + " or Row ".join(str(x) for x in sorted(by[c])))
    want = {2: [1, 3], 5: [2, 8], 6: [1, 3], 7: [2, 8]}
    print(f"\n  >>> MATCH: {({c: sorted(v) for c, v in by.items()} == want)}\n")

    A = list(SLIDE); A[1] = 7; A = tuple(A)
    B = list(SLIDE); B[4] = 6; B = tuple(B)
    print(f"  State A = column 2 to slide Row 1,  h = {conf(A)}")
    print(f"  State B = column 5 to slide Row 2,  h = {conf(B)}\n")
    pool = []
    for nm, st in (("A", A), ("B", B)):
        for t, c, r in successors(st):
            pool.append((conf(t), nm, c+1, 8-r))
    print(f"  combined pool: {len(pool)} candidates   (slide: 112)")
    pool.sort(key=lambda z: z[0])
    print("  the two best overall:")
    for h, nm, c, r in pool[:2]:
        print(f"      h = {h}  from State {nm},  column {c} -> slide Row {r}")
    src = set(t[1] for t in pool[:2])
    print(f"\n  both from the same parent? {len(src) == 1}   ({src})")
    print("  >>> SO STATE B IS DROPPED COMPLETELY and the beam concentrates")
    print("      on A's branch. That is the slide's own remark, and here it")
    print("      actually happens.\n")
    print("  NOTE the slide says the top two are 'e.g. h = 8 or h = 9'.")
    print(f"  The real value is h = {pool[0][0]}. 'e.g.' makes it an")
    print("  illustration, not an error -- but compute it if asked.")

    print()
    print("="*70)
    print("PART 3  a beam of k vs k independent hill climbs")
    print("="*70)
    N = 150
    print(f"  {N} trials each. A run counts as solved if ANY of the k")
    print("  searches reaches h = 0.\n")
    print(f"  {'k':>4}{'k independent':>17}{'local beam':>14}{'gain':>9}")
    print("  " + "-"*42)
    for k in (1, 2, 4, 8):
        R = random.Random(7)
        ind = sum(1 for _ in range(N)
                  if any(hill_climb([R.randrange(8) for _ in range(8)], R)
                         for _ in range(k)))
        R2 = random.Random(7)
        bm = sum(1 for _ in range(N) if beam_search(k, R2)[0])
        print(f"  {k:>4}{100*ind/N:>16.1f}%{100*bm/N:>13.1f}%"
              f"{100*(bm-ind)/N:>8.1f}")
    print("\n  >>> THE BEAM WINS AT EVERY k -- on the same states, the same")
    print("      heuristic, the same boards. The only difference is that it")
    print("      ranks all k x b successors in ONE POOL.")
    print("\n      A bad starting state is not merely useless in independent")
    print("      search -- it is a WASTED SLOT FOR THE WHOLE RUN. A beam")
    print("      reassigns the slot the moment another branch looks better.")

    print()
    print("="*70)
    print("PART 4  stochastic beam search, and the knob nobody mentions")
    print("="*70)
    print("  weights are (h_max - h + 1) ** power, so LOW conflicts get")
    print("  HIGH weight. 'power' is the selection pressure.\n")
    N2 = 120
    print(f"  k = 8, {N2} trials\n")
    print(f"  {'weighting':<16}{'solved':>10}{'mean iters':>13}")
    print("  " + "-"*39)
    for p in (1, 2, 3, 5, 8):
        R = random.Random(7); s = 0; its = []
        for _ in range(N2):
            ok, it = stochastic_beam_search(8, R, p)
            if ok:
                s += 1; its.append(it)
        print(f"  {'(.)^'+str(p):<16}{100*s/N2:>9.1f}%"
              f"{(sum(its)/max(len(its), 1)):>13.1f}")
    R = random.Random(7); s = 0; its = []
    for _ in range(N2):
        ok, it = beam_search(8, R)
        if ok:
            s += 1; its.append(it)
    print(f"  {'deterministic':<16}{100*s/N2:>9.1f}%"
          f"{(sum(its)/max(len(its), 1)):>13.1f}")
    print("\n  >>> STOCHASTIC BEAM SEARCH IS NOT BETTER THAN DETERMINISTIC.")
    print("      It is also not worse. IT HAS A PARAMETER, AND THE")
    print("      PARAMETER DECIDES.")
    print("\n      Flat weights are a random walk -- the heuristic may as")
    print("      well not exist. Sharp weights genuinely beat the")
    print("      deterministic beam, at roughly three times the iterations.")
    print("\n      Same trade as every repair in A6: reliability is")
    print("      something you BUY, not something the algorithm gives you.")

    print()
    print("="*70)
    print("PART 5  the two slide exercises")
    print("="*70)
    suc = {'A': 16, 'B': 11, 'C': 14, 'D': 18, 'E': 13, 'F': 17}
    print("  EXERCISE 1. k = 3; current states S1=12, S2=15, S3=10.")
    print(f"  successors: {suc}\n")
    print(f"  maximising -> next beam = {next_beam(suc, 3, True)}")
    print(f"  minimising -> next beam = {next_beam(suc, 3, False)}\n")
    print("  >>> TWO TRAPS.")
    print("      1. S2 = 15 beats E and C and STILL does not make the beam.")
    print("         The current states are replaced, not ranked.")
    print("      2. The identical table gives a COMPLETELY DIFFERENT answer")
    print("         if you minimise. Say which you are doing before sorting.")
    print()
    p1 = [1, 2, 3, 4, 5, 6, 7, 8]; p2 = [8, 7, 6, 5, 4, 3, 2, 1]
    c1, c2 = single_point_crossover(p1, p2, 4)
    print("  EXERCISE 2a. single-point crossover after position 4:")
    print(f"      parent 1 = {p1}")
    print(f"      parent 2 = {p2}")
    print(f"      child  1 = {c1}")
    print(f"      child  2 = {c2}")
    fit = {'A': 10, 'B': 30, 'C': 40, 'D': 20}
    sh = roulette_shares(fit)
    print("\n  EXERCISE 2b. roulette-wheel shares:")
    for k2 in sorted(sh):
        print(f"      {k2}  fitness {fit[k2]:>3}   "
              f"{100*sh[k2]:>5.1f}%  {'#'*int(40*sh[k2])}")
    print(f"\n  >>> highest chance: {max(fit, key=fit.get)}, because the"
          f" wheel is")
    print("      divided in PROPORTION to fitness. Note it is not")
    print("      guaranteed to win -- A still has a 10% slice.")
    print("      (Genetic algorithms get their own unit; this is a taste.)")

    print()
    print("="*70)
    print("PART 6  online search: what the missing map costs")
    print("="*70)
    for r in GRID:
        print("      " + " ".join(r))
    off = offline_shortest()
    on = online_walk()
    print()
    print(f"  OFFLINE (map known): BFS shortest route = {off} moves")
    print("      and finding it costs NO physical movement at all.")
    print(f"  ONLINE  (map unknown): the robot actually walks {on} moves")
    if off and on:
        print(f"      that is {on/off:.1f}x the optimum")
    print()
    print("  >>> THE EXTRA MOVES ARE THE COST OF NOT KNOWING THE MAP.")
    print("      The 21-move route was available the whole time. The agent")
    print("      simply could not see it.")
    print()
    print("      OFFLINE SEARCH PAYS IN COMPUTATION.")
    print("      ONLINE SEARCH PAYS IN ACTIONS.")
    print()
    print("      In offline DFS, backtracking is free -- you pop a stack.")
    print("      Here, backtracking means PHYSICALLY RETURNING, and the")
    print("      agent can only do it because these moves are reversible.")
    print("      If some were not -- a ledge it cannot climb back up, a")
    print("      resource spent -- then parts of the space become")
    print("      UNREACHABLE because of a step already taken.")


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
            failed += 1
            print(f"  [FAIL] {name}: got {got!r}, expected {want!r}")

    print("\nchecking parts 1-2 ...")
    A = list(SLIDE); A[1] = 7; A = tuple(A)
    B = list(SLIDE); B[4] = 6; B = tuple(B)
    ok("State A is h = 12", conf(A), 12)
    ok("State B is h = 12", conf(B), 12)
    st = beam_step([A, B], 2)
    ok("beam_step returns k states", len(st) if st is not None else None, 2)
    ok("both survivors are h = 7",
       sorted(conf(s) for s in st) if st else None, [7, 7])
    ok("the pool is 112 candidates",
       len(successors(A)) + len(successors(B)), 112)
    one = beam_step([SLIDE], 3)
    ok("a k=3 step from the slide board gives three 12s",
       sorted(conf(s) for s in one) if one else None, [12, 12, 12])
    ok("the pool is SHARED, not per-state",
       (len(set(st)) == 2 and all(conf(s) == 7 for s in st)) if st else None,
       True)

    print("\nchecking part 3 ...")
    R = random.Random(7)
    s = sum(1 for _ in range(60) if beam_search(4, R)[0])
    ok("a k=4 beam solves most boards", s/60 > 0.5, True)
    R = random.Random(7)
    s1 = sum(1 for _ in range(60) if beam_search(1, R)[0])
    R = random.Random(7)
    s8 = sum(1 for _ in range(60) if beam_search(8, R)[0])
    ok("bigger k solves more", s8 > s1, True)
    ok("a solved board is reported at once",
       beam_search(1, random.Random(1))[1] >= 0, True)

    print("\nchecking part 4 ...")
    R = random.Random(7)
    lo = sum(1 for _ in range(50) if stochastic_beam_search(8, R, 1)[0])
    R = random.Random(7)
    hi = sum(1 for _ in range(50) if stochastic_beam_search(8, R, 8)[0])
    ok("flat weights barely work", lo/50 < 0.25, True)
    ok("sharp weights almost always work", hi/50 > 0.90, True)
    ok("selection pressure matters enormously", hi - lo > 30, True)
    sb = sample_beam([SLIDE], 5, random.Random(3), 8)
    ok("sample_beam returns k states", len(sb) if sb is not None else None, 5)
    ok("and they are real successors",
       all(sum(1 for a, b in zip(SLIDE, s) if a != b) == 1 for s in sb)
       if sb else None, True)

    print("\nchecking part 5 ...")
    suc = {'A': 16, 'B': 11, 'C': 14, 'D': 18, 'E': 13, 'F': 17}
    ok("Exercise 1, maximising", next_beam(suc, 3, True), ['D', 'F', 'A'])
    ok("Exercise 1, minimising", next_beam(suc, 3, False), ['B', 'E', 'C'])
    ok("and k is respected", len(next_beam(suc, 2, True)), 2)
    c1, c2 = single_point_crossover([1, 2, 3, 4, 5, 6, 7, 8],
                                    [8, 7, 6, 5, 4, 3, 2, 1], 4)
    ok("crossover child 1", c1, [1, 2, 3, 4, 4, 3, 2, 1])
    ok("crossover child 2", c2, [8, 7, 6, 5, 5, 6, 7, 8])
    sh = roulette_shares({'A': 10, 'B': 30, 'C': 40, 'D': 20})
    ok("roulette share of C", sh.get('C'), 0.40, 1e-9)
    ok("roulette shares sum to 1", sum(sh.values()) if sh else None, 1.0, 1e-9)

    print("\nchecking part 6 ...")
    off = offline_shortest(); on = online_walk()
    ok("offline shortest path is 21 moves", off, 21)
    ok("the online walk is far longer", (on > 3*off) if (on and off) else None,
       True)
    ok("the online walk is 75 moves", on, 75)

    print(f"\n{passed} passed, {failed} failed")
    return failed


if __name__ == "__main__":
    if SOLUTION:
        report(); print()
    n = check()
    if not SOLUTION and n:
        print("\nFill in the TODOs above. Run with --solution to see the answers.")
