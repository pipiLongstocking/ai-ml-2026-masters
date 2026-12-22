"""
ACI A3 -- Problem Formulation and Uninformed Search
===================================================

Four parts. Fill in every TODO, then run:

    python3 lab.py

With no arguments it checks your work. With --solution it runs the
reference answers.

Part 1  one search function, three algorithms -- the queue is the difference
Part 2  the Sibiu -> Bucharest trace, and where the goal test must go
Part 3  what depth-first gives up
Part 4  iterative deepening, and why repeating work is nearly free
"""
import sys, heapq
from collections import deque

SOLUTION = "--solution" in sys.argv

# The Romania road map (distances in km), as used in the slides.
ROMANIA = {
 'Arad':      [('Zerind',75),('Sibiu',140),('Timisoara',118)],
 'Zerind':    [('Arad',75),('Oradea',71)],
 'Oradea':    [('Zerind',71),('Sibiu',151)],
 'Sibiu':     [('Arad',140),('Oradea',151),('Fagaras',99),('Rimnicu Vilcea',80)],
 'Timisoara': [('Arad',118),('Lugoj',111)],
 'Lugoj':     [('Timisoara',111),('Mehadia',70)],
 'Mehadia':   [('Lugoj',70),('Drobeta',75)],
 'Drobeta':   [('Mehadia',75),('Craiova',120)],
 'Craiova':   [('Drobeta',120),('Rimnicu Vilcea',146),('Pitesti',138)],
 'Rimnicu Vilcea':[('Sibiu',80),('Craiova',146),('Pitesti',97)],
 'Fagaras':   [('Sibiu',99),('Bucharest',211)],
 'Pitesti':   [('Rimnicu Vilcea',97),('Craiova',138),('Bucharest',101)],
 'Bucharest': [('Fagaras',211),('Pitesti',101),('Giurgiu',90)],
 'Giurgiu':   [('Bucharest',90)],
}


# ---------------------------------------------------------------- part 1
# ONE graph-search function. The `strategy` argument decides which end of
# the frontier you take from -- and THAT is the only difference between
# breadth-first, depth-first and uniform-cost search.

def search(graph, start, goal, strategy):
    """strategy is 'bfs', 'dfs' or 'ucs'.

    Return (path, cost, expanded) where
        path     is a list of states from start to goal, or None
        cost     is the total path cost, or None
        expanded is how many nodes you took off the frontier

    For 'bfs' use a FIFO queue   -- pop from the LEFT  (deque.popleft)
    For 'dfs' use a LIFO stack   -- pop from the RIGHT (list.pop)
    For 'ucs' use a priority queue ordered by g -- heapq

    Keep a `reached` set/dict so you do not revisit states. For 'ucs' a
    state should be re-opened if you find a strictly cheaper path to it.
    Apply the goal test when you POP a node, not when you generate it.

    TODO: implement all three branches.
    """
    if SOLUTION:
        if strategy == 'ucs':
            frontier = [(0, start, [start])]
            best = {start: 0}
            expanded = 0
            while frontier:
                g, s, path = heapq.heappop(frontier)
                if g > best.get(s, float('inf')):
                    continue
                expanded += 1
                if s == goal:
                    return path, g, expanded
                for nxt, c in graph[s]:
                    ng = g + c
                    if ng < best.get(nxt, float('inf')):
                        best[nxt] = ng
                        heapq.heappush(frontier, (ng, nxt, path + [nxt]))
            return None, None, expanded
        frontier = deque([(start, [start], 0)])
        reached = {start}
        expanded = 0
        while frontier:
            s, path, c = frontier.popleft() if strategy == 'bfs' else frontier.pop()
            expanded += 1
            if s == goal:
                return path, c, expanded
            for nxt, w in graph[s]:
                if nxt not in reached:
                    reached.add(nxt)
                    frontier.append((nxt, path + [nxt], c + w))
        return None, None, expanded
    # TODO: your code here
    return None, None, 0


# A small graph where the cheapest path is NOT the shortest one.
UNEQUAL = {'S':[('A',1),('B',10)], 'A':[('C',1)], 'B':[('G',1)],
           'C':[('G',1)], 'G':[]}


# ---------------------------------------------------------------- part 2

def ucs_expansion_order(graph, start, goal):
    """Run uniform-cost search and return the list of (state, g) pairs in
    the order the states were EXPANDED (popped), including the goal.

    TODO: implement it. Same algorithm as search(..., 'ucs'), but record
    each pop instead of only returning the path.
    """
    if SOLUTION:
        frontier = [(0, start, [start])]
        best = {start: 0}
        order = []
        while frontier:
            g, s, path = heapq.heappop(frontier)
            if g > best.get(s, float('inf')):
                continue
            order.append((s, g))
            if s == goal:
                return order
            for nxt, c in graph[s]:
                ng = g + c
                if ng < best.get(nxt, float('inf')):
                    best[nxt] = ng
                    heapq.heappush(frontier, (ng, nxt, path + [nxt]))
        return order
    # TODO: your code here
    return []


def ucs_goal_test_at_generation(graph, start, goal):
    """The WRONG version: stop the moment the goal is GENERATED, instead of
    waiting until it is expanded. Return (path, cost).

    This is the single most instructive bug in the whole topic, so write it
    deliberately and see what it costs you.

    TODO: implement it. Identical to the correct version except that you
    check `if nxt == goal` inside the expansion loop and return at once.
    """
    if SOLUTION:
        frontier = [(0, start, [start])]
        best = {start: 0}
        while frontier:
            g, s, path = heapq.heappop(frontier)
            if g > best.get(s, float('inf')):
                continue
            for nxt, c in graph[s]:
                ng = g + c
                if nxt == goal:
                    return path + [nxt], ng
                if ng < best.get(nxt, float('inf')):
                    best[nxt] = ng
                    heapq.heappush(frontier, (ng, nxt, path + [nxt]))
        return None, None
    # TODO: your code here
    return None, None


# ---------------------------------------------------------------- part 3

# The goal is ONE step from the start, but there is an A <-> B cycle, and
# depth-first tries A first because it is listed first.
CYCLE = {'S':[('A',1),('G',1)], 'A':[('B',1)], 'B':[('A',1)], 'G':[]}


def dfs_tree(graph, start, goal, limit, cap=200000):
    """Depth-first TREE search: no visited set at all (the textbook version).

    Stop descending below `limit`. Give up after `cap` expansions and
    return (None, expanded, 'GAVE UP').

    Push children in REVERSED order so that the FIRST child listed in the
    graph is the first one explored.

    Return (path, expanded, status) where status is 'found', 'exhausted'
    or 'GAVE UP'.

    TODO: implement it.
    """
    if SOLUTION:
        stack = [(start, [start], 0)]
        expanded = 0
        while stack:
            if expanded >= cap:
                return None, expanded, 'GAVE UP'
            s, path, depth = stack.pop()
            expanded += 1
            if s == goal:
                return path, expanded, 'found'
            if depth >= limit:
                continue
            for nxt, _ in reversed(graph[s]):
                stack.append((nxt, path + [nxt], depth + 1))
        return None, expanded, 'exhausted'
    # TODO: your code here
    return None, 0, 'exhausted'


# ---------------------------------------------------------------- part 4

def bfs_nodes(b, d):
    """Nodes generated by breadth-first search to depth d: 1 + b + ... + b^d.

    TODO: implement it.
    """
    if SOLUTION:
        return sum(b**i for i in range(d + 1))
    # TODO: your code here
    return 0


def ids_nodes(b, d):
    """Nodes generated by iterative deepening to depth d.

    Level 0 is generated d+1 times, level 1 is generated d times, ...,
    level d is generated once:

        (d+1)*b^0 + d*b^1 + (d-1)*b^2 + ... + 1*b^d

    TODO: implement it.
    """
    if SOLUTION:
        return sum((d - i + 1) * b**i for i in range(d + 1))
    # TODO: your code here
    return 0


# ---------------------------------------------------------------- report

def report():
    print("="*70)
    print("PART 1  one function, three algorithms")
    print("="*70)
    print("  graph:  S-A 1, A-C 1, C-G 1   |   S-B 10, B-G 1\n")
    for st in ('bfs', 'dfs', 'ucs'):
        p, c, e = search(UNEQUAL, 'S', 'G', st)
        print(f"    {st.upper()}  ->  {' '.join(p):<10} "
              f"steps {len(p)-1}   cost {c:>3}   expanded {e}")
    print("\n  BFS optimises the number of STEPS. UCS optimises the COST.")
    print("  They agree only when every step costs the same.")

    print()
    print("="*70)
    print("PART 2  the Sibiu -> Bucharest trace")
    print("="*70)
    order = ucs_expansion_order(ROMANIA, 'Sibiu', 'Bucharest')
    print("  expansion order:\n")
    for s, g in order:
        print(f"      {s:<18} g = {g}")
    p, c, _ = search(ROMANIA, 'Sibiu', 'Bucharest', 'ucs')
    print(f"\n  solution : {' -> '.join(p)}")
    print(f"  cost     : {c}")
    wp, wc = ucs_goal_test_at_generation(ROMANIA, 'Sibiu', 'Bucharest')
    print(f"\n  goal test at EXPANSION  (correct) : {c}   {' -> '.join(p)}")
    print(f"  goal test at GENERATION (wrong)   : {wc}   {' -> '.join(wp)}")
    print(f"\n  Bucharest via Fagaras = 99 + 211 = {99+211}")
    print(f"  Bucharest via Pitesti = 80 + 97 + 101 = {80+97+101}")
    print(f"\n  Moving the goal test costs you {wc - c} km on this one map.")
    print("  Bucharest is GENERATED at 310 before Pitesti is even expanded.")

    print()
    print("="*70)
    print("PART 3  what depth-first gives up")
    print("="*70)
    print("  (a) the goal is ONE step away, and there is an A<->B cycle\n")
    for lim in (6, 20, 200):
        p, e, st = dfs_tree(CYCLE, 'S', 'G', lim)
        print(f"      depth limit {lim:>4}:  {st:<8} {p}   after {e:>6} expansions")
    p, e, st = dfs_tree(CYCLE, 'S', 'G', 10**9)
    print(f"      NO depth limit  :  {st:<8} {p}   after {e:,} expansions")
    print("\n      With a limit it backtracks and finds the goal -- after")
    print("      spending 202 expansions on a ONE-STEP solution.")
    print("      With no limit it never returns. DFS IS NOT COMPLETE.")

    print()
    print("="*70)
    print("PART 4  iterative deepening")
    print("="*70)
    print(f"  {'b':>4}{'d':>4}{'BFS nodes':>18}{'IDS nodes':>18}"
          f"{'overhead':>12}{'b/(b-1)':>10}")
    for b, d in ((2,5),(2,10),(10,3),(10,5),(10,8),(25,5),(100,4)):
        nb, ni = bfs_nodes(b, d), ids_nodes(b, d)
        ov = (ni/nb) if nb else float('nan')
        print(f"  {b:>4}{d:>4}{nb:>18,}{ni:>18,}{ov:>12.4f}{b/(b-1):>10.4f}")
    print("\n  The overhead converges to b/(b-1). At b=10 that is 1.11:")
    print("  ELEVEN PER CENT for redoing every level from scratch.")
    print("  The bottom level has b^d nodes and dominates everything above,")
    print("  so repeating the small upper levels is nearly free.")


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
    pb, cb, _ = search(UNEQUAL, 'S', 'G', 'bfs')
    pu, cu, _ = search(UNEQUAL, 'S', 'G', 'ucs')
    ok("BFS path", pb, ['S','B','G'])
    ok("BFS cost", cb, 11)
    ok("BFS takes fewer steps", (len(pb)-1) if pb else None, 2)
    ok("UCS path", pu, ['S','A','C','G'])
    ok("UCS cost", cu, 3)
    ok("UCS is cheaper than BFS",
       (cu < cb) if (cu is not None and cb is not None) else None, True)
    pr, cr, _ = search(ROMANIA, 'Arad', 'Bucharest', 'ucs')
    ok("UCS Arad -> Bucharest cost", cr, 418)
    ok("UCS Arad -> Bucharest path", pr,
       ['Arad','Sibiu','Rimnicu Vilcea','Pitesti','Bucharest'])

    print("\nchecking part 2 ...")
    order = ucs_expansion_order(ROMANIA, 'Sibiu', 'Bucharest')
    d = dict(order)
    ok("Rimnicu Vilcea expanded at g", d.get('Rimnicu Vilcea'), 80)
    ok("Fagaras expanded at g", d.get('Fagaras'), 99)
    ok("Pitesti expanded at g", d.get('Pitesti'), 177)
    ok("Bucharest expanded at g", d.get('Bucharest'), 278)
    names = [s for s,_ in order]
    ok("RV expanded before Fagaras",
       (names.index('Rimnicu Vilcea') < names.index('Fagaras'))
       if ('Rimnicu Vilcea' in names and 'Fagaras' in names) else None, True)
    wp, wc = ucs_goal_test_at_generation(ROMANIA, 'Sibiu', 'Bucharest')
    ok("goal test at generation returns", wc, 310)
    ok("goal test at generation path", wp, ['Sibiu','Fagaras','Bucharest'])
    ok("the bug costs you", (wc - 278) if wc is not None else None, 32)

    print("\nchecking part 3 ...")
    for lim, exp in ((6,8),(20,22),(200,202)):
        p, e, st = dfs_tree(CYCLE, 'S', 'G', lim)
        ok(f"DFS limit {lim} finds the goal", (p, st), (['S','G'],'found'))
        ok(f"DFS limit {lim} expansions", e, exp)
    p, e, st = dfs_tree(CYCLE, 'S', 'G', 10**9)
    ok("DFS with no limit gives up", st, 'GAVE UP')
    ok("DFS with no limit found nothing", p, None)

    print("\nchecking part 4 ...")
    ok("bfs_nodes(10,5)", bfs_nodes(10,5), 111111)
    ok("ids_nodes(10,5)", ids_nodes(10,5), 123456)
    ok("bfs_nodes(2,5)", bfs_nodes(2,5), 63)
    ok("ids_nodes(2,5)", ids_nodes(2,5), 120)
    ok("bfs_nodes(10,8)", bfs_nodes(10,8), 111111111)
    ok("ids_nodes(10,8)", ids_nodes(10,8), 123456789)
    def ratio(b,d):
        nb = bfs_nodes(b,d)
        return (ids_nodes(b,d)/nb) if nb else None
    ok("overhead at b=10 approaches 10/9", ratio(10,8), 10/9, 1e-7)
    ok("overhead at b=100 is near 1.01", ratio(100,4), 100/99, 1e-4)

    print(f"\n{passed} passed, {failed} failed")
    return failed


if __name__ == "__main__":
    if SOLUTION:
        report(); print()
    n = check()
    if not SOLUTION and n:
        print("\nFill in the TODOs above. Run with --solution to see the answers.")
