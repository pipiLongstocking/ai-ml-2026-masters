"""
ACI Unit 1 -- What AI Is, and What It Is For
============================================

You will build the vacuum world from the lecture, write two agents,
and then MEASURE the thing the session keeps insisting on: that
"rational" is meaningless until you name a performance measure.

Along the way you will count how big a lookup-table agent would be,
and watch bounded rationality beat perfect rationality on the clock.

    python3 lab.py              # your version
    python3 lab.py --solution   # the worked answers

With nothing filled in you should see 0 passed and every check FAILing.
"""
import sys, math, itertools

SOLUTION = "--solution" in sys.argv


# ===================================================================
#  PART 1 -- how big is the world?
# ===================================================================

def vacuum_states(n):
    """Number of distinct states of an n-square vacuum world.

    The agent stands in one of n squares, and each square is
    independently clean or dirty.
    Return an int.
    """
    if SOLUTION:
        return n * (2 ** n)
    # TODO: positions times dirt configurations.
    pass


def table_rows(n_percepts, T):
    """Rows a lookup table needs to cover every percept history
    of length 1, 2, ..., T.

    Return an int.
    """
    if SOLUTION:
        return sum(n_percepts ** t for t in range(1, T + 1))
    # TODO: sum a geometric series.
    pass


def agent_function_digits(n_percepts, n_actions, T):
    """How many DISTINCT agent functions exist, expressed as the
    number of digits in that count (i.e. log10 of it).

    Each row of the table may hold any one of n_actions actions,
    so the count is n_actions ** rows. That number is far too large
    to build, so return its log10 as a float.
    """
    if SOLUTION:
        return table_rows(n_percepts, T) * math.log10(n_actions)
    # TODO: log10(a ** r) = r * log10(a).
    pass


# ===================================================================
#  PART 2 -- the vacuum world itself
# ===================================================================

def step(pos, dirt, action):
    """Apply one action to the world.

    pos    : 0 for square A, 1 for square B
    dirt   : a list [dirtA, dirtB] of 0/1  -- MODIFY IT IN PLACE
    action : 'Left', 'Right', 'Suck' or 'NoOp'

    Rules:
      Suck  cleans the CURRENT square (no effect if already clean)
      Left  moves to A   (no effect if already at A)
      Right moves to B   (no effect if already at B)
      NoOp  does nothing

    Return (new_pos, moved) where moved is 1 if the agent actually
    changed square and 0 otherwise. Bumping into the wall is NOT a
    move -- the agent did not go anywhere.
    """
    if SOLUTION:
        if action == 'Suck':
            dirt[pos] = 0
            return pos, 0
        if action == 'Left':
            return (0, 1) if pos == 1 else (0, 0)
        if action == 'Right':
            return (1, 1) if pos == 0 else (1, 0)
        return pos, 0
    # TODO: four cases. Watch the wall-bump rule.
    pass


def percept(pos, dirt):
    """Return the agent's percept: a tuple (location, status) where
    location is 'A' or 'B' and status is 'Dirty' or 'Clean'.
    """
    if SOLUTION:
        return ('A' if pos == 0 else 'B',
                'Dirty' if dirt[pos] else 'Clean')
    # TODO: read the CURRENT square only -- the agent cannot see the other one.
    pass


def patroller(p):
    """Suck if the current square is dirty, otherwise move to the
    other square. p is a percept from percept(). Return an action.
    """
    if SOLUTION:
        loc, st = p
        if st == 'Dirty':
            return 'Suck'
        return 'Right' if loc == 'A' else 'Left'
    # TODO: two lines.
    pass


def stopper(p):
    """Suck if the current square is dirty, otherwise NoOp."""
    if SOLUTION:
        return 'Suck' if p[1] == 'Dirty' else 'NoOp'
    # TODO: one line.
    pass


def run(policy, dirt0, steps=12, move_cost=0.0):
    """Run a policy for `steps` steps starting at square A.

    Score = (squares left clean at the end) - move_cost * (moves made)

    Return the score as a float.
    """
    if SOLUTION:
        pos, dirt, moves = 0, list(dirt0), 0
        for _ in range(steps):
            a = policy(percept(pos, dirt))
            pos, m = step(pos, dirt, a)
            moves += m
        return sum(1 for d in dirt if d == 0) - move_cost * moves
    # TODO: loop; call percept, policy, step; count moves; score at the end.
    pass


# ===================================================================
#  PART 3 -- bounded rationality
# ===================================================================

def deliberation_value(t):
    """Value delivered by deliberating for time t.

    quality(t) = 1 - exp(-t/3)        improves, with diminishing returns
    worth(t)   = exp(-t/8)            the opportunity decays
    value      = quality * worth

    Return the value as a float.
    """
    if SOLUTION:
        return (1 - math.exp(-t / 3.0)) * math.exp(-t / 8.0)
    # TODO: one line, the product of the two.
    pass


def best_think_time(grid):
    """Given a list of candidate think-times, return the one with the
    highest deliberation_value.
    """
    if SOLUTION:
        return max(grid, key=deliberation_value)
    # TODO: argmax over the grid.
    pass


# ===================================================================
#  PART 4 -- rationality is not omniscience
# ===================================================================

def expected_value(p_good, v_good, v_bad):
    """Expected value of an action that succeeds with probability
    p_good, paying v_good, and otherwise pays v_bad.
    """
    if SOLUTION:
        return p_good * v_good + (1 - p_good) * v_bad
    # TODO: one line.
    pass


# ===================================================================
#  CHECKS
# ===================================================================
_p = _f = 0
def check(label, cond, got=None):
    global _p, _f
    if cond:
        _p += 1; print(f"  [PASS] {label}")
    else:
        _f += 1
        print(f"  [FAIL] {label}" + (f"   got: {got}" if got is not None else ""))

def safe(fn, *a, **k):
    try:
        return fn(*a, **k)
    except Exception as e:
        return f"<error: {e}>"


print("=" * 66)
print("PART 1 -- how big is the world?")
print("=" * 66)
v2 = safe(vacuum_states, 2)
check("a 2-square vacuum world has 8 states", v2 == 8, v2)
v10 = safe(vacuum_states, 10)
check("a 10-square world has 10,240 states", v10 == 10240, v10)
if isinstance(v2, int):
    print("\n  squares  states")
    for n in (2, 3, 4, 5, 8, 10):
        print(f"  {n:7d}  {vacuum_states(n):,}")

r4 = safe(table_rows, 4, 4)
check("a table covering histories up to T=4 needs 340 rows", r4 == 340, r4)
r20 = safe(table_rows, 4, 20)
check("at T=20 it needs 1,466,015,503,700 rows",
      r20 == 1466015503700, r20)

d4 = safe(agent_function_digits, 4, 4, 4)
check("at T=4 there are about 10^205 agent functions",
      isinstance(d4, float) and abs(d4 - 204.7) < 1.0, d4)
if isinstance(d4, float):
    print(f"\n  atoms in the observable universe:   about 10^80")
    print(f"  agent functions at T=4:             about 10^{d4:.0f}")
    d8 = agent_function_digits(4, 4, 8)
    print(f"  agent functions at T=8:             about 10^{d8:,.0f}")
    check("by T=4 the count already exceeds 10^80", d4 > 80, d4)

print()
print("=" * 66)
print("PART 2 -- the vacuum world")
print("=" * 66)
pc = safe(percept, 0, [1, 0])
check("at A with A dirty, the percept is ('A', 'Dirty')",
      pc == ('A', 'Dirty'), pc)
pc2 = safe(percept, 1, [1, 0])
check("at B with B clean, the percept is ('B', 'Clean')  "
      "-- the agent CANNOT see A's dirt",
      pc2 == ('B', 'Clean'), pc2)

d = [1, 1]
st = safe(step, 0, d, 'Suck')
check("Suck at A cleans A and is not a move",
      st == (0, 0) and d == [0, 1], (st, d))
d = [1, 1]
st = safe(step, 0, d, 'Left')
check("Left at A bumps the wall: position unchanged, NOT counted as a move",
      st == (0, 0), st)
d = [1, 1]
st = safe(step, 0, d, 'Right')
check("Right at A moves to B and counts as one move", st == (1, 1), st)

check("patroller sucks dirt", safe(patroller, ('A', 'Dirty')) == 'Suck')
check("patroller leaves a clean A to the right",
      safe(patroller, ('A', 'Clean')) == 'Right')
check("stopper idles on a clean square",
      safe(stopper, ('B', 'Clean')) == 'NoOp')

worlds = [(1, 1), (1, 0), (0, 1), (0, 0)]
rp = [safe(run, patroller, w) for w in worlds]
rs = [safe(run, stopper, w) for w in worlds]
ok = all(isinstance(x, float) or isinstance(x, int) for x in rp + rs)
check("under measure A the patroller scores 2.0 in every world",
      ok and all(abs(x - 2.0) < 1e-9 for x in rp), rp)
check("under measure A the stopper scores [1,2,1,2]",
      ok and [round(x, 2) for x in rs] == [1.0, 2.0, 1.0, 2.0], rs)

if ok:
    cp = [run(patroller, w, move_cost=0.1) for w in worlds]
    cs = [run(stopper, w, move_cost=0.1) for w in worlds]
    mA_p, mA_s = sum(rp) / 4, sum(rs) / 4
    mB_p, mB_s = sum(cp) / 4, sum(cs) / 4
    print()
    print("                     measure A            measure B")
    print("                 (movement free)   (0.1 charged per move)")
    print(f"  {'world':>10} {'patrol':>8} {'stop':>7}   {'patrol':>8} {'stop':>7}")
    for w, a, b, c, e in zip(worlds, rp, rs, cp, cs):
        print(f"  {str(w):>10} {a:>8.2f} {b:>7.2f}   {c:>8.2f} {e:>7.2f}")
    print(f"  {'MEAN':>10} {mA_p:>8.3f} {mA_s:>7.3f}   {mB_p:>8.3f} {mB_s:>7.3f}")
    check("under measure A the patroller wins on average", mA_p > mA_s,
          (mA_p, mA_s))
    check("under measure B the ranking REVERSES and the stopper wins",
          mB_s > mB_p, (mB_p, mB_s))
    print()
    print("  Neither agent changed. Neither world changed.")
    print("  RATIONALITY IS A PROPERTY OF (AGENT, MEASURE), NOT OF THE AGENT.")

print()
print("=" * 66)
print("PART 3 -- bounded rationality")
print("=" * 66)
v4 = safe(deliberation_value, 4)
check("value of deliberating for t=4 is about 0.4467",
      isinstance(v4, float) and abs(v4 - 0.44670) < 1e-4, v4)
v16 = safe(deliberation_value, 16)
check("value at t=16 is about 0.1347 -- a far better answer, worth far less",
      isinstance(v16, float) and abs(v16 - 0.13469) < 1e-4, v16)
grid = list(range(0, 19))
bt = safe(best_think_time, grid)
check("the best whole-number think time is 4", bt == 4, bt)
if isinstance(v4, float):
    print()
    print(f"  {'t':>4} {'quality':>10} {'still worth':>13} {'VALUE':>10}")
    for t in (0, 1, 2, 3, 4, 5, 8, 12, 16):
        q = 1 - math.exp(-t / 3.0); w = math.exp(-t / 8.0)
        mark = "  <-- best" if t == 4 else ""
        print(f"  {t:>4} {q:>10.4f} {w:>13.4f} {q*w:>10.4f}{mark}")
    check("thinking four times longer than the optimum SCORES WORSE",
          deliberation_value(16) < deliberation_value(4))

print()
print("=" * 66)
print("PART 4 -- rationality is not omniscience")
print("=" * 66)
look = safe(expected_value, 0.9999, 1.0, -1000.0)
dont = safe(expected_value, 0.95, 1.0, -1000.0)
check("looking both ways has expected value 0.8999",
      isinstance(look, float) and abs(look - 0.8999) < 1e-9, look)
check("not looking has expected value -49.050",
      isinstance(dont, float) and abs(dont + 49.050) < 1e-6, dont)
if isinstance(look, float) and isinstance(dont, float):
    check("looking is the rational choice, by 49.9499",
          abs((look - dont) - 49.9499) < 1e-9, look - dont)
    print()
    print("  If a cargo door falls on you anyway, the DECISION was still")
    print("  rational. Rationality is judged on what was knowable BEFORE")
    print("  acting -- which is the only moment a decision can be made.")

print()
print("=" * 66)
print(f"  {_p} passed / {_f} failed")
print("=" * 66)
if _f == 0 and _p > 0:
    print("""
  All green. The one sentence to carry out of this lab:

      An agent is not rational or irrational. A PAIR -- an agent
      together with a performance measure -- is.

  You proved it: the same two agents swapped places in the ranking
  when the only change was charging 0.1 for a move.
""")
