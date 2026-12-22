"""
ACI A4 -- Informed Search, Heuristics and A*
============================================

Four parts. Fill in every TODO, then run:

    python3 lab.py          # check your work
    python3 lab.py --solution

Part 1  greedy and A* are the same function with one term changed
Part 2  admissibility
Part 3  consistency -- including the arc the lecture slide gets wrong
Part 4  what a heuristic actually buys you
"""
import sys, heapq, itertools

SOLUTION = "--solution" in sys.argv

# ---------------------------------------------------------------- part 1

# The five-node graph from the slides. Start 1, goal 5.
G5 = {1:[(3,100),(4,100),(2,70)], 2:[(5,245)], 3:[(5,125)], 4:[(5,50)], 5:[]}
H_GREEDY = {1:60, 2:120, 3:30, 4:40, 5:0}
H_ASTAR  = {1:60, 2:120, 3:70, 4:40, 5:0}


def best_first(graph, h, start, goal, use_g):
    """One function, two algorithms.

        use_g = False  ->  f(n) = h(n)         greedy best-first
        use_g = True   ->  f(n) = g(n) + h(n)  A*

    Use a priority queue ordered by f. Apply the goal test when a node is
    POPPED, not when it is generated. Skip a node you have already expanded.

    To keep the heap from comparing paths when two nodes tie on f, push
    tuples of (f, g, tiebreak, state, path) with `tiebreak` from
    itertools.count().

    Return (path, cost, expanded, generated, max_queue) where `expanded` is
    the list of states popped, in order.

    TODO: implement it. The ONLY line that differs between the two
    algorithms is how you compute nf.
    """
    if SOLUTION:
        cnt = itertools.count()
        frontier = [(h[start], 0, next(cnt), start, [start])]
        expanded, generated, maxq, seen = [], 1, 1, set()
        while frontier:
            maxq = max(maxq, len(frontier))
            f, g, _, s, path = heapq.heappop(frontier)
            if s in seen:
                continue
            seen.add(s)
            expanded.append(s)
            if s == goal:
                return path, g, expanded, generated, maxq
            for nxt, c in graph[s]:
                generated += 1
                ng = g + c
                nf = (ng + h[nxt]) if use_g else h[nxt]
                heapq.heappush(frontier, (nf, ng, next(cnt), nxt, path + [nxt]))
        return None, None, expanded, generated, maxq
    # TODO: your code here
    return None, None, [], 0, 0


# ---------------------------------------------------------------- part 2

HSTAR_SLIDE = {1:120, 2:50, 3:0, 4:245, 5:195}
H_SLIDE     = {1:80,  2:60, 3:0, 4:200, 5:190}


def is_admissible(h, hstar):
    """A heuristic is admissible if 0 <= h(n) <= h*(n) for EVERY node.

    Return (ok, offenders) where offenders is the sorted list of nodes that
    overestimate.

    TODO: implement it.
    """
    if SOLUTION:
        bad = sorted(n for n in h if not (0 <= h[n] <= hstar[n]))
        return (len(bad) == 0), bad
    # TODO: your code here
    return False, []


# The inadmissibility demonstration.
#   S -A- G costs 1 + 1 = 2  (optimal)      S -G costs 3
G_ADM = {'S':[('A',1),('G',3)], 'A':[('G',1)], 'G':[]}
HSTAR_ADM = {'S':2, 'A':1, 'G':0}


# ---------------------------------------------------------------- part 3

# arcs (i, j, cost), goal is node 3
ARCS = [(1,2,70),(1,4,300),(2,4,275),(2,5,315),(4,5,240),(5,1,155)]


def is_consistent(h, arcs):
    """Consistent iff  h(i) <= c(i,j) + h(j)  for EVERY arc (i,j).

    Return (ok, offenders) where offenders is the list of (i, j) arcs that
    break the inequality.

    Write the + h(j) term out. Dropping it is exactly how the lecture
    slide got this wrong.

    TODO: implement it.
    """
    if SOLUTION:
        bad = [(i, j) for i, j, c in arcs if not (h[i] <= c + h[j])]
        return (len(bad) == 0), bad
    # TODO: your code here
    return False, []


# Admissible everywhere, inconsistent on S -> A.
H_INCONSISTENT = {'S':2, 'A':0, 'G':0}
ARCS_SMALL = [('S','A',1), ('A','G',1)]


# ---------------------------------------------------------------- part 4

ROMANIA = {
 'Arad':[('Zerind',75),('Sibiu',140),('Timisoara',118)],
 'Zerind':[('Arad',75),('Oradea',71)],
 'Oradea':[('Zerind',71),('Sibiu',151)],
 'Sibiu':[('Arad',140),('Oradea',151),('Fagaras',99),('Rimnicu Vilcea',80)],
 'Timisoara':[('Arad',118),('Lugoj',111)],
 'Lugoj':[('Timisoara',111),('Mehadia',70)],
 'Mehadia':[('Lugoj',70),('Drobeta',75)],
 'Drobeta':[('Mehadia',75),('Craiova',120)],
 'Craiova':[('Drobeta',120),('Rimnicu Vilcea',146),('Pitesti',138)],
 'Rimnicu Vilcea':[('Sibiu',80),('Craiova',146),('Pitesti',97)],
 'Fagaras':[('Sibiu',99),('Bucharest',211)],
 'Pitesti':[('Rimnicu Vilcea',97),('Craiova',138),('Bucharest',101)],
 'Bucharest':[('Fagaras',211),('Pitesti',101),('Giurgiu',90)],
 'Giurgiu':[('Bucharest',90)]}

SLD = {'Arad':366,'Bucharest':0,'Craiova':160,'Drobeta':242,'Fagaras':176,
 'Giurgiu':77,'Lugoj':244,'Mehadia':241,'Oradea':380,'Pitesti':100,
 'Rimnicu Vilcea':193,'Sibiu':253,'Timisoara':329,'Zerind':374}
ZERO = {k: 0 for k in SLD}


def true_costs_to(graph, goal):
    """h*(n) for every n: the real cheapest cost from n to `goal`.

    Run Dijkstra BACKWARDS from the goal. (This graph's edges are
    symmetric, so you can just run it forwards from the goal.)

    Return a dict.

    TODO: implement it.
    """
    if SOLUTION:
        dist = {goal: 0}
        fr = [(0, goal)]
        while fr:
            d, s = heapq.heappop(fr)
            if d > dist.get(s, float('inf')):
                continue
            for n, c in graph[s]:
                if d + c < dist.get(n, float('inf')):
                    dist[n] = d + c
                    heapq.heappush(fr, (d + c, n))
        return dist
    # TODO: your code here
    return {}


# ---------------------------------------------------------------- report

def report():
    print("="*70)
    print("PART 1  greedy and A*, same function, one term changed")
    print("="*70)
    print("  graph: 1-3 100, 3-5 125, 1-4 100, 4-5 50, 1-2 70, 2-5 245\n")
    for name, h, use_g in [("GREEDY  f = h    ", H_GREEDY, False),
                           ("A*      f = g + h", H_ASTAR,  True)]:
        p, c, ex, gen, mq = best_first(G5, h, 1, 5, use_g)
        print(f"  {name}  h = {h}")
        print(f"      path {p}   cost {c}   "
              f"expanded {len(ex)-1}   max queue {mq}\n")
    print("  Greedy chased h(3) = 30, the smallest heuristic, and never")
    print("  noticed that leaving node 3 costs 125.")
    print("  A* compared 100+40 = 140,  100+70 = 170,  70+120 = 190.")
    print("  Same graph, same number of expansions, answers 75 apart.")

    print()
    print("="*70)
    print("PART 2  admissibility")
    print("="*70)
    ok, bad = is_admissible(H_SLIDE, HSTAR_SLIDE)
    print(f"  {'n':>3}{'h(n)':>8}{'h*(n)':>8}   admissible?")
    for n in sorted(H_SLIDE):
        good = H_SLIDE[n] <= HSTAR_SLIDE[n]
        print(f"  {n:>3}{H_SLIDE[n]:>8}{HSTAR_SLIDE[n]:>8}   "
              f"{'yes' if good else 'NO  <-- overestimates'}")
    print(f"\n  admissible overall: {ok}   offenders: {bad}")
    print("  One overestimate anywhere is enough to lose the guarantee.\n")
    print("  what it costs you:\n")
    print("  graph:  S-A 1, A-G 1  (optimal total 2)   |   S-G 3")
    for label, h in [("admissible    h(A)=1  ", {'S':0,'A':1,'G':0}),
                     ("INADMISSIBLE  h(A)=100", {'S':0,'A':100,'G':0})]:
        p, c, ex, gen, mq = best_first(G_ADM, h, 'S', 'G', True)
        adm, _ = is_admissible(h, HSTAR_ADM)
        print(f"    {label}  admissible {str(adm):<5}  path {' '.join(p):<7}"
              f"  cost {c}   expanded {len(ex)}"
              f"   {'OPTIMAL' if c == 2 else 'NOT OPTIMAL'}")
    print("\n  The bad heuristic expanded FEWER nodes and returned a WORSE")
    print("  path. That is the trade, exactly.")

    print()
    print("="*70)
    print("PART 3  consistency")
    print("="*70)
    print("  h(i) <= c(i,j) + h(j)   for every arc, goal = node 3\n")
    print(f"  {'arc':>8}{'h(i)':>7}{'c(i,j)':>9}{'h(j)':>7}{'c+h(j)':>9}   ok?")
    for i, j, c in ARCS:
        good = H_SLIDE[i] <= c + H_SLIDE[j]
        print(f"  {str(i)+'->'+str(j):>8}{H_SLIDE[i]:>7}{c:>9}"
              f"{H_SLIDE[j]:>7}{c+H_SLIDE[j]:>9}   {'yes' if good else 'NO'}")
    ok, bad = is_consistent(H_SLIDE, ARCS)
    print(f"\n  consistent overall: {ok}   offending arcs: {bad}")
    print()
    print("  >>> A CORRECTION TO THE LECTURE SLIDE.")
    print("      The slide marks arc 5->1 inconsistent, writing the check")
    print("      as '190 <= 155'. That drops the h(j) term. The rule the")
    print("      slide states one line below is h(i) <= c(i,j) + h(j):")
    print(f"          h(5) = {H_SLIDE[5]} <= 155 + h(1) = 155 + {H_SLIDE[1]}"
          f" = {155+H_SLIDE[1]}")
    print(f"          {H_SLIDE[5]} <= {155+H_SLIDE[1]}  ->  "
          f"{H_SLIDE[5] <= 155+H_SLIDE[1]}")
    print("      By the slide's own formula the arc is CONSISTENT.")
    print("      Always write the + h(j) out. Dropping it is how the slip")
    print("      happened.")
    print()
    print("  admissible does NOT imply consistent:")
    adm, _ = is_admissible(H_INCONSISTENT, {'S':2,'A':1,'G':0})
    con, cbad = is_consistent(H_INCONSISTENT, ARCS_SMALL)
    print(f"    h = {H_INCONSISTENT}  against  h* = {{'S':2,'A':1,'G':0}}")
    print(f"    admissible {adm}    consistent {con}   offending arcs {cbad}")
    print("    h drops by 2 across an arc costing 1. Consistency is the")
    print("    TRIANGLE INEQUALITY: the estimate may not fall faster than")
    print("    the step that caused it.")

    print()
    print("="*70)
    print("PART 4  what the heuristic buys you")
    print("="*70)
    hstar = true_costs_to(ROMANIA, 'Bucharest')
    ok, bad = is_admissible(SLD, hstar)
    print(f"  is straight-line distance admissible on this map?")
    print(f"    cities checked   {len(SLD)}")
    print(f"    violations       {len(bad)}   {bad if bad else '-- none'}\n")
    tight = min((k for k in SLD if k != 'Bucharest'),
                key=lambda k: hstar[k] - SLD[k])
    print(f"    tightest city    {tight}: h = {SLD[tight]}, "
          f"h* = {hstar[tight]}, slack {hstar[tight]-SLD[tight]}\n")
    print("  Straight-line distance can never exceed road distance, so it")
    print("  is admissible BY CONSTRUCTION -- roads cannot be shorter than")
    print("  the straight line.\n")
    for label, h in [("h = 0  (uniform-cost)     ", ZERO),
                     ("h = straight-line distance", SLD)]:
        p, c, ex, gen, mq = best_first(ROMANIA, h, 'Arad', 'Bucharest', True)
        print(f"    {label}  cost {c}   expanded {len(ex):>2}   "
              f"{' -> '.join(x[:4] for x in p)}")
    print("\n  SAME ANSWER, 418 km, both times. The heuristic changed HOW")
    print("  MUCH WORK was done, not WHICH PATH came back -- which is")
    print("  exactly what admissibility guarantees.")


# ---------------------------------------------------------------- checks

def check():
    passed = failed = 0
    def ok(name, got, want, tol=0.0):
        nonlocal passed, failed
        try:
            good = (abs(got-want) <= tol) if isinstance(want,(int,float)) \
                   and not isinstance(want,bool) else (got == want)
        except TypeError:
            good = False
        if good:
            passed += 1; print(f"  [PASS] {name}")
        else:
            failed += 1; print(f"  [FAIL] {name}: got {got!r}, expected {want!r}")

    print("\nchecking part 1 ...")
    p, c, ex, gen, mq = best_first(G5, H_GREEDY, 1, 5, False)
    ok("greedy path", p, [1,3,5])
    ok("greedy cost", c, 225)
    ok("greedy expanded before the goal", len(ex)-1 if ex else None, 2)
    ok("greedy max queue", mq, 3)
    p, c, ex, gen, mq = best_first(G5, H_ASTAR, 1, 5, True)
    ok("A* path", p, [1,4,5])
    ok("A* cost", c, 150)
    ok("A* expanded before the goal", len(ex)-1 if ex else None, 2)
    ok("A* beats greedy by", (225-150), 75)

    print("\nchecking part 2 ...")
    adm, bad = is_admissible(H_SLIDE, HSTAR_SLIDE)
    ok("slide heuristic is not admissible", adm, False)
    ok("the offender is node 2", bad, [2])
    adm, bad = is_admissible({1:0,2:0,3:0,4:0,5:0}, HSTAR_SLIDE)
    ok("h = 0 is admissible", adm, True)
    ok("h = 0 has no offenders", bad, [])
    p, c, _, _, _ = best_first(G_ADM, {'S':0,'A':1,'G':0}, 'S','G', True)
    ok("admissible h finds the optimum", (p, c), (['S','A','G'], 2))
    p, c, _, _, _ = best_first(G_ADM, {'S':0,'A':100,'G':0}, 'S','G', True)
    ok("inadmissible h returns a worse path", (p, c), (['S','G'], 3))

    print("\nchecking part 3 ...")
    con, bad = is_consistent(H_SLIDE, ARCS)
    ok("the slide's arcs are ALL consistent", con, True)
    ok("no offending arcs", bad, [])
    ok("arc 5->1 checks out", H_SLIDE[5] <= 155 + H_SLIDE[1], True)
    ok("155 + h(1)", 155 + H_SLIDE[1], 235)
    adm, _ = is_admissible(H_INCONSISTENT, {'S':2,'A':1,'G':0})
    con, cbad = is_consistent(H_INCONSISTENT, ARCS_SMALL)
    ok("H_INCONSISTENT is admissible", adm, True)
    ok("H_INCONSISTENT is NOT consistent", con, False)
    ok("the offending arc is S->A", cbad, [('S','A')])

    print("\nchecking part 4 ...")
    hstar = true_costs_to(ROMANIA, 'Bucharest')
    ok("h*(Arad)", hstar.get('Arad'), 418)
    ok("h*(Bucharest)", hstar.get('Bucharest'), 0)
    ok("h*(Pitesti)", hstar.get('Pitesti'), 101)
    ok("h*(Fagaras)", hstar.get('Fagaras'), 211)
    adm, bad = is_admissible(SLD, hstar)
    ok("straight-line distance is admissible", adm, True)
    ok("zero violations", bad, [])
    p0, c0, ex0, _, _ = best_first(ROMANIA, ZERO, 'Arad','Bucharest', True)
    ps, cs, exs, _, _ = best_first(ROMANIA, SLD,  'Arad','Bucharest', True)
    ok("h=0 cost", c0, 418)
    ok("SLD cost", cs, 418)
    ok("both return the same path", p0, ps)
    ok("h=0 expanded", len(ex0) if ex0 else None, 13)
    ok("SLD expanded", len(exs) if exs else None, 6)
    ok("the heuristic saved expansions",
       (len(ex0) > len(exs)) if (ex0 and exs) else None, True)

    print(f"\n{passed} passed, {failed} failed")
    return failed


if __name__ == "__main__":
    if SOLUTION:
        report(); print()
    n = check()
    if not SOLUTION and n:
        print("\nFill in the TODOs above. Run with --solution to see the answers.")
