"""
ACI A2 -- Intelligent Agents and Environments
=============================================

Four parts. Fill in every TODO, then run:

    python3 lab.py

With no arguments it checks your work. With --solution it runs the
reference answers, so you can see what the numbers should be.

Part 1  a simple reflex agent that gets stuck in an infinite loop
Part 2  two escapes from the loop, measured against each other
Part 3  goals are binary, utilities are not
Part 4  why a learning agent needs a problem generator
"""
import sys, random

SOLUTION = "--solution" in sys.argv

# ---------------------------------------------------------------- part 1
# The two-square vacuum world, with the LOCATION SENSOR BROKEN.
# A percept is just 'Dirty' or 'Clean' -- the agent cannot tell A from B.
#
# dirt is a list of two ints: 1 = dirty, 0 = clean.  pos is 0 (A) or 1 (B).

def reflex_rule(percept):
    """A simple reflex agent: condition -> action, on the current percept only.

    TODO: return 'Suck' if the percept is 'Dirty', otherwise 'Right'.
    """
    if SOLUTION:
        return 'Suck' if percept == 'Dirty' else 'Right'
    # TODO: your code here
    return None


def step(pos, dirt, action):
    """Apply one action. Returns the new (pos, dirt).

    'Suck'  cleans the current square.
    'Left'  moves to square 0, unless already there (then nothing happens).
    'Right' moves to square 1, unless already there (then nothing happens).
    'NoOp'  does nothing.

    TODO: implement it. `dirt` is a list -- return a NEW list, don't mutate
    the one you were given.
    """
    if SOLUTION:
        d = list(dirt)
        if action == 'Suck':
            d[pos] = 0
        elif action == 'Left':
            pos = 0
        elif action == 'Right':
            pos = 1
        return pos, d
    # TODO: your code here
    return pos, list(dirt)


def run_reflex(dirt0, start, steps=200):
    """Run the simple reflex agent. Return the number of CLEAN squares at
    the end.

    TODO: loop `steps` times. Each time: work out the percept from the
    current square, call reflex_rule, call step. At the end count the
    squares whose dirt value is 0.
    """
    if SOLUTION:
        pos, dirt = start, list(dirt0)
        for _ in range(steps):
            percept = 'Dirty' if dirt[pos] else 'Clean'
            pos, dirt = step(pos, dirt, reflex_rule(percept))
        return sum(1 for d in dirt if d == 0)
    # TODO: your code here
    return 0


# ---------------------------------------------------------------- part 2

def run_random(dirt0, start, seed, steps=200):
    """Escape one: when the square is clean, move to a RANDOMLY chosen square.

    Use `rnd = random.Random(seed)` and `rnd.choice([0, 1])` so the result
    is reproducible.

    TODO: implement it, and return the number of clean squares.
    """
    if SOLUTION:
        rnd = random.Random(seed)
        pos, dirt = start, list(dirt0)
        for _ in range(steps):
            if dirt[pos]:
                dirt[pos] = 0
            else:
                pos = rnd.choice([0, 1])
        return sum(1 for d in dirt if d == 0)
    # TODO: your code here
    return 0


def run_model(dirt0, start, steps=200):
    """Escape two: a MODEL-BASED agent. Keep a belief list of length 2 where
    each entry is 0 (believed clean) or None (unknown).

    Each step:
      - look at the current square, and record what you saw in `belief`
      - if it is dirty, suck (and the belief becomes 0)
      - if it is clean, move to the other square only if you do NOT already
        believe that square is clean; otherwise stay put

    TODO: implement it, and return the number of clean squares.
    """
    if SOLUTION:
        pos, dirt = start, list(dirt0)
        belief = [None, None]
        for _ in range(steps):
            if dirt[pos]:
                dirt[pos] = 0
                belief[pos] = 0
            else:
                belief[pos] = 0
                other = 1 - pos
                if belief[other] != 0:
                    pos = other
        return sum(1 for d in dirt if d == 0)
    # TODO: your code here
    return 0


WORLDS = [((1,1),0),((1,1),1),((1,0),0),((1,0),1),
          ((0,1),0),((0,1),1),((0,0),0),((0,0),1)]


# ---------------------------------------------------------------- part 3

ROUTES = [("motorway",    42, 0.02, 0.9),
          ("A-road",      55, 0.01, 0.7),
          ("town centre", 48, 0.11, 0.4),
          ("scenic lane", 95, 0.00, 1.0)]


def utility(minutes, p_crash, comfort, w_crash=50.0):
    """U = -(hours) - w_crash * P(crash) + 2 * comfort

    Note that `minutes` must be converted to HOURS first.

    TODO: implement it.
    """
    if SOLUTION:
        return -minutes/60.0 - w_crash*p_crash + 2.0*comfort
    # TODO: your code here
    return 0.0


def best_route(w_crash=50.0):
    """Return the NAME of the route with the highest utility.

    TODO: implement it using `utility` and ROUTES.
    """
    if SOLUTION:
        return max(ROUTES, key=lambda r: utility(r[1], r[2], r[3], w_crash))[0]
    # TODO: your code here
    return ""


# ---------------------------------------------------------------- part 4

TRUE_RATES = [0.30, 0.55, 0.50]


def bandit_run(trials, seed, epsilon):
    """One run of a learning agent over three actions.

    Start by trying each of the three actions ONCE (that is 3 trials), with
    `r = 1 if rnd.random() < TRUE_RATES[a] else 0`.  Record est[a] = r and
    n[a] = 1.

    For each of the remaining `trials - 3` steps:
      - with probability `epsilon` pick a RANDOM action (rnd.randrange(3)) --
        this is the problem generator
      - otherwise pick the action with the highest current estimate
      - pull it, then update: n[a] += 1 ; est[a] += (r - est[a]) / n[a]

    Return the total number of successes.

    IMPORTANT: draw the random numbers in exactly this order, so your result
    matches the reference -- rnd.random() for epsilon FIRST, then
    rnd.randrange(3) if exploring, then rnd.random() for the reward.

    TODO: implement it.
    """
    if SOLUTION:
        rnd = random.Random(seed)
        est = [0.0]*3; n = [0]*3; total = 0
        for a in range(3):
            r = 1 if rnd.random() < TRUE_RATES[a] else 0
            est[a] = r; n[a] = 1; total += r
        for _ in range(trials - 3):
            if rnd.random() < epsilon:
                a = rnd.randrange(3)
            else:
                a = max(range(3), key=lambda i: est[i])
            r = 1 if rnd.random() < TRUE_RATES[a] else 0
            n[a] += 1
            est[a] += (r - est[a]) / n[a]
            total += r
        return total
    # TODO: your code here
    return 0


# ---------------------------------------------------------------- report

def report():
    print("="*68)
    print("PART 1  a simple reflex agent with no location sensor")
    print("="*68)
    print("  rule:  Dirty -> Suck     Clean -> Right\n")
    for d0, start, label in [((1,1),0,"both dirty, start A"),
                             ((1,0),1,"A dirty, start B"),
                             ((0,1),0,"B dirty, start A")]:
        c = run_reflex(d0, start)
        note = "INFINITE LOOP" if c < 2 else "finishes"
        print(f"  {label:<22}  {c}/2 clean   {note}")
    print("\n  The second row is the whole lesson. The agent sees Clean,")
    print("  moves Right, hits the wall, sees Clean -- for ever.")

    print()
    print("="*68)
    print("PART 2  two escapes, measured")
    print("="*68)
    rf = sum(run_reflex(w, s) for w, s in WORLDS) / len(WORLDS)
    rr = sum(run_random(w, s, 1234+i) for i, (w, s) in enumerate(WORLDS)) / len(WORLDS)
    rm = sum(run_model(w, s) for w, s in WORLDS) / len(WORLDS)
    print("  averaged over all 8 (world, start) pairs, 200 steps:\n")
    print(f"    simple reflex, no location sensor   {rf:.3f}")
    print(f"    randomised reflex                   {rr:.3f}")
    print(f"    model-based (keeps internal state)  {rm:.3f}")
    print("\n  Randomising escapes by luck. Remembering escapes on purpose.")

    print()
    print("="*68)
    print("PART 3  goals are binary, utilities are not")
    print("="*68)
    print("  All four routes reach the goal, so a GOAL-BASED agent is")
    print("  indifferent between them.\n")
    print(f"  {'route':<14}{'minutes':>9}{'P(crash)':>11}{'comfort':>9}{'utility':>10}")
    for name, m, p, c in ROUTES:
        print(f"  {name:<14}{m:>9}{p:>11.2f}{c:>9.1f}{utility(m,p,c):>10.3f}")
    print(f"\n  utility-based agent picks:  {best_route()}")
    print(f"  with the crash weight cut from 50 to 5:  {best_route(5.0)}")
    print("\n  The weight is a DESIGN DECISION, not a fact about driving.")

    print()
    print("="*68)
    print("PART 4  why a learning agent needs a problem generator")
    print("="*68)
    T, R = 500, 400
    g = sum(bandit_run(T, s, 0.0) for s in range(R)) / R
    e = sum(bandit_run(T, s, 0.1) for s in range(R)) / R
    print(f"  three actions, true success rates {TRUE_RATES}")
    print(f"  {T} trials, averaged over {R} runs\n")
    print(f"    performance element alone (greedy)        {g:.2f}")
    print(f"    with a problem generator (10% explore)    {e:.2f}")
    print(f"    difference                                {e-g:+.2f}")
    print(f"    best possible                             {T*max(TRUE_RATES):.2f}")
    print("\n  Exploring throws away 1 trial in 10 and still comes out ahead.")


# ---------------------------------------------------------------- checks

def check():
    passed = failed = 0
    def ok(name, got, want, tol=0.0):
        nonlocal passed, failed
        good = (abs(got-want) <= tol) if isinstance(want,(int,float)) and not isinstance(want,bool) \
               else (got == want)
        if good:
            passed += 1; print(f"  [PASS] {name}")
        else:
            failed += 1; print(f"  [FAIL] {name}: got {got!r}, expected {want!r}")

    print("\nchecking part 1 ...")
    ok("reflex_rule Dirty", reflex_rule('Dirty'), 'Suck')
    ok("reflex_rule Clean", reflex_rule('Clean'), 'Right')
    ok("step Suck at A", step(0,[1,1],'Suck'), (0,[0,1]))
    ok("step Right from A", step(0,[1,1],'Right'), (1,[1,1]))
    ok("step Right at the wall", step(1,[1,1],'Right'), (1,[1,1]))
    ok("step Left at the wall", step(0,[1,1],'Left'), (0,[1,1]))
    ok("step NoOp", step(1,[0,1],'NoOp'), (1,[0,1]))
    ok("both dirty, start A", run_reflex((1,1),0), 2)
    ok("A dirty, start B -> LOOPS", run_reflex((1,0),1), 1)
    ok("B dirty, start A", run_reflex((0,1),0), 2)

    print("\nchecking part 2 ...")
    rf = sum(run_reflex(w,s) for w,s in WORLDS)/len(WORLDS)
    rr = sum(run_random(w,s,1234+i) for i,(w,s) in enumerate(WORLDS))/len(WORLDS)
    rm = sum(run_model(w,s) for w,s in WORLDS)/len(WORLDS)
    ok("mean, simple reflex", rf, 1.750, 1e-9)
    ok("mean, randomised", rr, 2.000, 1e-9)
    ok("mean, model-based", rm, 2.000, 1e-9)
    ok("model-based beats plain reflex", rm > rf, True)

    print("\nchecking part 3 ...")
    ok("utility, motorway", utility(42,0.02,0.9), 0.100, 1e-9)
    ok("utility, A-road", utility(55,0.01,0.7), -0.0166666667, 1e-8)
    ok("utility, town centre", utility(48,0.11,0.4), -5.500, 1e-9)
    ok("utility, scenic lane", utility(95,0.00,1.0), 0.4166666667, 1e-8)
    ok("best route, crash weight 50", best_route(), "scenic lane")
    ok("best route, crash weight 5", best_route(5.0), "motorway")

    print("\nchecking part 4 ...")
    T, R = 500, 400
    g = sum(bandit_run(T,s,0.0) for s in range(R))/R
    e = sum(bandit_run(T,s,0.1) for s in range(R))/R
    ok("greedy mean", g, 235.5325, 1e-6)
    ok("exploring mean", e, 259.18, 1e-6)
    ok("exploring wins", e > g, True)
    ok("both below the ceiling", e < T*max(TRUE_RATES), True)

    print(f"\n{passed} passed, {failed} failed")
    return failed


if __name__ == "__main__":
    if SOLUTION:
        report(); print(); 
    n = check()
    if not SOLUTION and n:
        print("\nFill in the TODOs above. Run with --solution to see the answers.")
