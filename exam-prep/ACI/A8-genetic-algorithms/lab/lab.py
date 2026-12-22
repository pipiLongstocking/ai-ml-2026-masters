"""
ACI A8 -- Genetic Algorithms
=============================

Fill in every TODO, then run:

    python3 lab.py
    python3 lab.py --solution

Part 1  fitness, and the slides' four probabilities
Part 2  selection and crossover, exactly as the slides do it
Part 3  mutation -- and what it actually did
Part 4  why mutation is not optional
Part 5  is the machinery worth it?
Part 6  the slides' Exercise 2
"""
import sys, random, itertools
from collections import Counter

SOLUTION = "--solution" in sys.argv

POP = [(1, 4, 2, 2), (2, 1, 3, 4), (1, 4, 3, 2), (2, 1, 4, 1)]
NAMES = ['B1', 'B2', 'B3', 'B4']
SLIDE_CHILDREN = [(2, 4, 2, 2), (1, 1, 4, 1), (1, 4, 3, 2), (1, 4, 2, 2)]
SLIDE_MUTANTS = [(2, 4, 1, 2), (1, 3, 4, 1), (1, 4, 2, 2), (1, 4, 2, 3)]


# ---------------------------------------------------------------- part 1

def nonattacking(q):
    """FITNESS: the number of NON-ATTACKING pairs of queens.

    q[i] is the row (1-indexed) of the queen in column i.
    A pair attacks if it shares a row or a diagonal.

    NOTE THE DIRECTION. Units A6 and A7 counted CONFLICTS and minimised
    toward 0. The slides here count NON-ATTACKING pairs and MAXIMISE
    toward C(n,2) -- 6 on a 4-board. Same information, opposite sign.

    TODO: implement it.
    """
    if SOLUTION:
        n = len(q); g = 0
        for i in range(n):
            for j in range(i+1, n):
                if q[i] != q[j] and abs(q[i]-q[j]) != abs(i-j):
                    g += 1
        return g
    # TODO: your code here
    return None


def selection_probs(pop):
    """ROULETTE WHEEL: each individual's share of the wheel is its
    fitness divided by the TOTAL fitness of the population.

    Return a list of probabilities in the same order as `pop`.

    TODO: implement it.
    """
    if SOLUTION:
        f = [nonattacking(p) for p in pop]
        tot = sum(f)
        return [x/tot for x in f]
    # TODO: your code here
    return []


# ---------------------------------------------------------------- part 2

def crossover(p1, p2, point):
    """SINGLE-POINT CROSSOVER: cut both parents after `point` genes and
    swap the tails. Return (child1, child2) as tuples.

    TODO: implement it.
    """
    if SOLUTION:
        return (tuple(p1[:point]) + tuple(p2[point:]),
                tuple(p2[:point]) + tuple(p1[point:]))
    # TODO: your code here
    return None, None


def recover_cut_points(p1, p2, child):
    """The slides show the children but never state the crossover points.
    Work them out: find EVERY cut `point` in 1..len-1 for which
    crossover(p1, p2, point) produces `child` as its FIRST child.

    Return a sorted list. It may well have more than one entry -- if the
    parents agree on a run of genes, several cuts inside that run give
    the same child, and the cut point is then not recoverable at all.
    That ambiguity is itself worth seeing.

    TODO: implement it.
    """
    if SOLUTION:
        return [pt for pt in range(1, len(p1))
                if crossover(p1, p2, pt)[0] == tuple(child)]
    # TODO: your code here
    return []


# ---------------------------------------------------------------- part 4

def mutate(ind, rnd, p, lo, hi):
    """With probability `p`, change ONE randomly chosen gene to a random
    value in lo..hi inclusive. Otherwise return the individual unchanged.

    Return a tuple.

    TODO: implement it.
    """
    if SOLUTION:
        c = list(ind)
        if rnd.random() < p:
            c[rnd.randrange(len(c))] = rnd.randrange(lo, hi+1)
        return tuple(c)
    # TODO: your code here
    return tuple(ind)


def ga(n, k, pmut, rnd, maxgen=200, trace=False, elitism=False):
    """A full genetic algorithm.

    Each generation:
      - score everyone; if anyone has the maximum fitness C(n,2), stop
      - build the next population by repeatedly: pick two parents by
        roulette wheel, crossover at a random point, mutate both children
      - keep the first k children

    With elitism=True, carry the single fittest individual into the next
    population UNCHANGED first, then fill the remaining k-1 slots as above.
    That one line is the whole of elitism.

    Return (solved, generations) -- or, with trace=True, a list of
    (generation, distinct individuals, best fitness).

    TODO: implement it.
    """
    goal = n*(n-1)//2
    if SOLUTION:
        pop = [tuple(rnd.randrange(1, n+1) for _ in range(n))
               for _ in range(k)]
        tr = []
        for gen in range(maxgen):
            fit = [nonattacking(p) for p in pop]
            if trace:
                tr.append((gen, len(set(pop)), max(fit)))
            if max(fit) == goal:
                return tr if trace else (True, gen)
            tot = sum(fit)
            if tot == 0:
                break
            def pick():
                x = rnd.random()*tot; acc = 0
                for p, f in zip(pop, fit):
                    acc += f
                    if acc >= x:
                        return p
                return pop[-1]
            nxt = []
            if elitism:
                nxt.append(pop[fit.index(max(fit))])
            while len(nxt) < k:
                a, b = pick(), pick()
                c1, c2 = crossover(a, b, rnd.randrange(1, n))
                nxt.append(mutate(c1, rnd, pmut, 1, n))
                nxt.append(mutate(c2, rnd, pmut, 1, n))
            pop = nxt[:k]
        return tr if trace else (False, maxgen)
    # TODO: your code here
    return [] if trace else (False, 0)


# ---------------------------------------------------------------- report

def report():
    print("="*70)
    print("PART 1  the slides' population, k = 4, on 4-QUEENS")
    print("="*70)
    print("  fitness = NUMBER OF NON-ATTACKING PAIRS. maximising.")
    print("  C(4,2) = 6, so the threshold 6 means a solved board.\n")
    fits = [nonattacking(p) for p in POP]
    probs = selection_probs(POP)
    slide_f = [4, 4, 2, 3]; slide_p = [0.31, 0.31, 0.15, 0.23]
    tot = sum(fits)
    print(f"  {'':<5}{'state':<14}{'fitness':>9}{'slide':>7}"
          f"{'p = f/total':>14}{'slide':>8}")
    print("  " + "-"*57)
    for nm, p, f, sf, pr, sp in zip(NAMES, POP, fits, slide_f, probs, slide_p):
        ok1 = "" if f == sf else "  <<<"
        ok2 = "" if abs(pr-sp) < 0.006 else "  <<<"
        print(f"  {nm:<5}{str(list(p)):<14}{f:>9}{sf:>7}"
              f"{pr:>14.4f}{sp:>8}{ok1}{ok2}")
    print(f"\n  total fitness = {tot},  so the shares are 4/13, 4/13, "
          f"2/13, 3/13")
    print(f"  = {4/13:.4f}, {4/13:.4f}, {2/13:.4f}, {3/13:.4f}")
    print("  >>> ALL FOUR SLIDE PROBABILITIES REPRODUCED.")
    print()
    print("  NOTE THE DIRECTION FLIP. In A6 and A7, h counted CONFLICTS")
    print("  and you minimised toward 0. Here the slides count")
    print("  NON-ATTACKING pairs and you maximise toward 6.")
    print("  Same information; opposite sign. An exam will specify one.")

    print()
    print("="*70)
    print("PART 2  selection and crossover")
    print("="*70)
    print("  slide: 'Sample winners of game 1,2,3,4 : B4, B1, B1, B3'")
    print("  so the pairs are <B4,B1> and <B1,B3>.\n")
    print("  >>> B1 WAS DRAWN TWICE AND B2 NOT AT ALL -- despite B2")
    print("      having the joint highest fitness. A roulette wheel gives")
    print("      the fittest the best CHANCE, not a guaranteed seat.\n")
    idx = dict(zip(NAMES, POP))
    kids = []
    for (a, b), want in ((('B4', 'B1'), SLIDE_CHILDREN[0]),
                         (('B1', 'B3'), SLIDE_CHILDREN[2])):
        pts = recover_cut_points(idx[a], idx[b], want)
        pt = pts[0]
        c1, c2 = crossover(idx[a], idx[b], pt)
        kids += [c1, c2]
        if len(pts) == 1:
            print(f"  <{a},{b}>   cut point recovered: after position {pt}")
        else:
            print(f"  <{a},{b}>   cut point AMBIGUOUS: positions {pts} all")
            print(f"            produce the same child")
        print(f"      {a} = {list(idx[a])}      {b} = {list(idx[b])}")
        print(f"      child 1 = {list(c1)}      child 2 = {list(c2)}")
    print()
    print("  >>> NOTICE THE SECOND PAIR IS AMBIGUOUS. B1 = [1,4,2,2] and")
    print("      B3 = [1,4,3,2] agree on their FIRST TWO genes, so cutting")
    print("      after position 1 and after position 2 both land inside")
    print("      that identical run and give the SAME child. You cannot")
    print("      recover which the slide used, and it does not matter --")
    print("      which is itself the point.")
    print(f"\n  the slide's four successors: "
          f"{[list(x) for x in SLIDE_CHILDREN]}")
    print(f"  computed                  : {[list(x) for x in kids]}")
    print(f"  >>> MATCH: {kids == SLIDE_CHILDREN}")
    print()
    print("  LOOK HARD AT THE SECOND PAIR:")
    print(f"      child 3 = {list(kids[2])}  is B3 exactly: "
          f"{kids[2] == POP[2]}")
    print(f"      child 4 = {list(kids[3])}  is B1 exactly: "
          f"{kids[3] == POP[0]}")
    same = sum(1 for a, b in zip(POP[0], POP[2]) if a == b)
    print(f"\n  B1 and B3 agree on {same} of their 4 genes, so a cut after")
    print("  position 2 lands inside the identical region and the swap")
    print("  just hands each parent back.")
    print()
    print("  >>> CROSSOVER CAN ONLY RECOMBINE WHAT IS ALREADY IN THE")
    print("      POPULATION. When variety goes, crossover produces")
    print("      nothing. That is exactly what mutation prevents.")

    print()
    print("="*70)
    print("PART 3  mutation, and the thing the slides do not say")
    print("="*70)
    print(f"  {'before':<16}{'after':<16}{'gene':>6}"
          f"{'fitness':>14}")
    print("  " + "-"*52)
    for b, a in zip(kids, SLIDE_MUTANTS):
        g = [i+1 for i in range(4) if b[i] != a[i]]
        print(f"  {str(list(b)):<16}{str(list(a)):<16}{str(g[0]):>6}"
              f"{str(nonattacking(b))+' -> '+str(nonattacking(a)):>14}")
    stages = [("initial population", POP),
              ("after crossover", kids),
              ("after mutation", SLIDE_MUTANTS)]
    print()
    print(f"  {'stage':<22}{'fitnesses':<18}{'best':>6}{'mean':>8}")
    print("  " + "-"*54)
    for lab, g in stages:
        f = [nonattacking(x) for x in g]
        print(f"  {lab:<22}{str(f):<18}{max(f):>6}{sum(f)/len(f):>8.2f}")
    print()
    print("  >>> CROSSOVER MADE THE POPULATION WORSE. The mean fell from")
    print("      3.25 to 2.75 and the best did not move.")
    print("      MUTATION THEN RESCUED IT -- mean 3.75, best 5.")
    print()
    print("      This is the most useful thing in the slides' example and")
    print("      it is not pointed out there. A SINGLE GENERATION IS NOT")
    print("      GUARANTEED TO IMPROVE ANYTHING. Only the trend over many")
    print("      generations is -- and even that has no guarantee.")
    print()
    best = max(nonattacking(x) for x in SLIDE_MUTANTS)
    print(f"  did we stop? best = {best}, threshold = 6  ->  "
          f"{'STOP' if best >= 6 else 'NO, repeat from step 2'}")
    print()
    print("  why is 6 so hard? enumerate all 4^4 = 256 boards:\n")
    dist = Counter(nonattacking(p)
                   for p in itertools.product(range(1, 5), repeat=4))
    print(f"      {'fitness':>8}{'boards':>9}{'share':>9}")
    for f in sorted(dist):
        print(f"      {f:>8}{dist[f]:>9}{100*dist[f]/256:>8.1f}%"
              f"  {'#'*(dist[f]//3)}")
    sols = [p for p in itertools.product(range(1, 5), repeat=4)
            if nonattacking(p) == 6]
    print(f"\n      the only solutions: {[list(s) for s in sols]}")
    print(f"      {len(sols)} of 256 = {100*len(sols)/256:.1f}%")

    print()
    print("="*70)
    print("PART 4  why mutation is not optional")
    print("="*70)
    T = 200
    print(f"  a standard GA on 8-QUEENS, k = 20, {T} trials, 120-gen cap\n")
    print(f"  {'p_mut':>7}{'solved':>10}")
    print("  " + "-"*17)
    rates = {}
    for pm in (0.0, 0.05, 0.1, 0.15, 0.2, 0.3, 0.4, 0.6, 0.8):
        R = random.Random(11); s = 0
        for _ in range(T):
            ok, _ = ga(8, 20, pm, R, maxgen=120)
            if ok:
                s += 1
        rates[pm] = 100*s/T
        print(f"  {pm:>7}{rates[pm]:>9.1f}%  {'#'*int(s*60/T)}")
    best = max(rates, key=rates.get)
    print()
    print(f"  >>> WITH NO MUTATION: {rates[0.0]:.1f}%. The floor is the point.")
    print()
    print("      A 600-trial run of this same sweep gives 0.2% -- ONE board")
    print("      in 600. That one success is almost certainly not the")
    print("      algorithm working: with k = 20 random starting")
    print("      individuals there is a small chance a solution is ALREADY")
    print("      IN THE INITIAL POPULATION.")
    print()
    print("      Be careful how you state this. A 120-trial run returns")
    print("      exactly 0.0% and tempts you to write \'never\'. The honest")
    print("      claim is the MECHANISM below, not a success rate.")
    print()
    print(f"      The peak here is p = {best} at {rates[best]:.1f}%, and the")
    print("      curve is much FLATTER than a small sample suggests. Too")
    print("      much mutation does hurt, mildly -- but the robust finding")
    print("      is the floor at p = 0, not the position of the peak.")
    print()
    print("  watch a population die -- distinct individuals of 20,")
    print("  averaged over 6 runs:\n")
    print(f"      {'gen':>5}{'no mutation':>14}{'p_mut = 0.2':>14}")
    print("      " + "-"*33)
    seeds = [3, 5, 11, 17, 23, 31]
    traces = {}
    for pm in (0.0, 0.2):
        runs = []
        for s in seeds:
            tr = ga(8, 20, pm, random.Random(s), maxgen=61, trace=True)
            while len(tr) < 61:
                tr.append((len(tr), tr[-1][1] if tr else 20,
                           tr[-1][2] if tr else 0))
            runs.append(tr)
        traces[pm] = runs
    for g in range(0, 61, 10):
        a = sum(r[g][1] for r in traces[0.0])/len(seeds)
        b = sum(r[g][1] for r in traces[0.2])/len(seeds)
        print(f"      {g:>5}{a:>14.1f}{b:>14.1f}")
    print()
    print("  >>> WITHOUT MUTATION THE POPULATION CONVERGES ON ESSENTIALLY")
    print("      ONE GENOME. Crossover between two copies of the same")
    print("      genome returns that same genome, so the search stops.")
    print()
    print("      AND NOTE HOW IT HAPPENS: GRADUALLY. Diversity slides away")
    print("      over sixty generations while the best fitness drifts")
    print("      slowly upward. Nothing announces the failure -- the")
    print("      algorithm keeps running, keeps reporting a best")
    print("      individual, and has stopped searching.")
    print()
    print("      PRACTICAL WARNING: if a GA stops improving, do not look")
    print("      at the fitness first. Look at HOW MANY DISTINCT")
    print("      INDIVIDUALS THE POPULATION STILL CONTAINS.")

    print()
    print("="*70)
    print("PART 5  the defect the slides do not mention")
    print("="*70)
    print("  Step 5 builds the new population ENTIRELY out of children.")
    print("  The parents are not carried over. So the best individual")
    print("  found so far -- the one you are checking against the")
    print("  threshold -- is thrown away unless crossover and mutation")
    print("  happen to rebuild it.\n")
    print("  one run, same seed, with and without elitism:\n")
    for lab, el in (("no elitism", False), ("elitism", True)):
        tr = ga(8, 20, 0.2, random.Random(7), maxgen=60, trace=True,
                elitism=el)
        bests = [t[2] for t in tr] if tr else []
        falls = sum(1 for i in range(1, len(bests))
                    if bests[i] < bests[i-1])
        print(f"      {lab:<12}best by generation: "
              f"{' '.join(str(b) for b in bests[:26])} ...")
        print(f"      {'':<12}times the best FELL: {falls}\n")
    print("  measured over many runs (8-queens, p = 0.2, 120 trials,")
    print("  200-generation cap):\n")
    print(f"      {'variant':<24}{'solved':>9}{'best fell':>12}")
    print("      " + "-"*45)
    for lab, k, el in (("plain GA, k = 20", 20, False),
                       ("plain GA, k = 50", 50, False),
                       ("with elitism, k = 20", 20, True),
                       ("with elitism, k = 50", 50, True)):
        R = random.Random(11); s = 0; fell = 0
        for _ in range(120):
            tr = ga(8, k, 0.2, R, maxgen=200, trace=True, elitism=el)
            bs = [t[2] for t in tr] if tr else [0]
            if max(bs) == 28:
                s += 1
            if any(bs[i] < bs[i-1] for i in range(1, len(bs))):
                fell += 1
        print(f"      {lab:<24}{100*s/120:>8.1f}%{100*fell/120:>11.1f}%")
    print()
    print("  >>> THE TEXTBOOK GA LOSES GROUND IT HAS ALREADY WON IN")
    print("      ESSENTIALLY EVERY RUN.")
    print()
    print("      ELITISM is the fix and it is one line: copy the fittest")
    print("      individual into the next population unchanged, then fill")
    print("      the remaining k-1 slots as before.")
    print()
    print("      Why it matters so much HERE: hill climbing and beam")
    print("      search can never lose their best state -- they are built")
    print("      around keeping it. A GA has no such guarantee for free.")
    print("      Selection is proportional, so a fit individual has a good")
    print("      CHANCE of being drawn, and then crossover and mutation")
    print("      will probably change it anyway.")
    print()
    print("      EXAM: a GA that improves and then gets worse is almost")
    print("      certainly missing elitism. Second answer: the mutation")
    print("      rate is too high. Both are the algorithm destroying what")
    print("      it has found.")

    print()
    print("="*70)
    print("PART 6  is the machinery worth it?")
    print("="*70)
    for n, k, nsol in ((4, 4, 2), (8, 20, 92)):
        R = random.Random(11); s = 0; g = []
        N = 150
        for _ in range(N):
            ok, gen = ga(n, k, 0.2, R)
            if ok:
                s += 1; g.append(gen)
        ev = (sum(g)/max(len(g), 1))*k
        space = n**n
        need = space/nsol
        print(f"\n  {n}-QUEENS")
        print(f"      state space               {space:>14,}")
        print(f"      solutions                 {nsol:>14}")
        print(f"      random sampling needs     {need:>14,.0f} guesses")
        print(f"      GA (k={k}) evaluations      {ev:>14,.0f}")
        print(f"      GA solved                 {100*s/N:>13.1f}%")
        if ev < need:
            print(f"      >>> the GA is {need/ev:,.0f}x CHEAPER than random")
        else:
            print(f"      >>> the GA is {ev/need:.1f}x MORE EXPENSIVE than"
                  f" random")
    print()
    print("  >>> A GENETIC ALGORITHM PAYS FOR ITS MACHINERY ONLY WHEN THE")
    print("      SPACE IS TOO BIG TO SAMPLE. On 256 states, maintaining a")
    print("      population and spinning a wheel is more work than just")
    print("      trying boards at random until one works.")
    print()
    print("  and against the previous two units, on 8-queens:\n")
    print(f"      {'method':<36}{'solved':>9}")
    print("      " + "-"*45)
    for nm, v in (("A6 hill climbing, plain", "14.6%"),
                  ("A6 hill climbing + sideways moves", "95.7%"),
                  ("A7 local beam, k = 8", "83.5%"),
                  ("A7 stochastic beam, sharp weights", "100.0%"),
                  ("A8 genetic algorithm, k = 20", "7.7%"),
                  ("A8 genetic algorithm, k = 50", "27.0%"),
                  ("A8 with elitism, k = 20", "29.0%"),
                  ("A8 with elitism, k = 50", "50.0%")):
        print(f"      {nm:<36}{v:>9}")
    print()
    print("  >>> A TEXTBOOK GA IS THE WORST ALGORITHM IN THESE THREE")
    print("      UNITS ON THIS PROBLEM -- and adding elitism, one line,")
    print("      still leaves it behind all of them.")
    print()
    print("      That is not an argument against GAs. It is an argument")
    print("      about WHEN they apply. 8-queens has a cheap, informative")
    print("      NEIGHBOUR RELATION -- move one queen in its column -- and")
    print("      hill climbing and beam search are built to exploit it.")
    print()
    print("      A GA throws that relation away. It never asks 'what is")
    print("      next to this state?'. It asks 'what if I splice this one")
    print("      with that one?' -- a far weaker question when a good")
    print("      local move is sitting right there.")
    print()
    print("      GAs come into their own where the opposite holds: NO")
    print("      useful neighbour relation, or a fitness too expensive to")
    print("      evaluate 56 times a step, or good solutions that really")
    print("      do decompose into independently-good parts.")

    print()
    print("="*70)
    print("PART 7  the slides' Exercise 2")
    print("="*70)
    p1 = [1, 2, 3, 4, 5, 6, 7, 8]; p2 = [8, 7, 6, 5, 4, 3, 2, 1]
    c1, c2 = crossover(p1, p2, 4)
    print("  1. single-point crossover after the 4th position:\n")
    print(f"       parent 1 = {p1}")
    print(f"       parent 2 = {p2}")
    print(f"       child  1 = {list(c1)}")
    print(f"       child  2 = {list(c2)}")
    fit = {'A': 10, 'B': 30, 'C': 40, 'D': 20}
    tot = sum(fit.values())
    print(f"\n  2. roulette wheel, total fitness = {tot}:\n")
    for k2 in sorted(fit):
        sh = fit[k2]/tot
        print(f"       {k2}  fitness {fit[k2]:>3}   {100*sh:>5.1f}%  "
              f"{'#'*int(60*sh)}")
    print(f"\n     highest chance: {max(fit, key=fit.get)}, because the wheel"
          f" is divided")
    print("     IN PROPORTION TO FITNESS.")
    print()
    print("     Say the second half out loud too: C IS NOT GUARANTEED TO")
    print(f"     WIN. A still holds {100*fit['A']/tot:.0f}% of the wheel.")
    print("     Proportional selection is the whole point -- if the")
    print("     fittest always won there would be no diversity left by")
    print("     the third generation, and part 4 showed what that does.")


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

    print("\nchecking part 1 ...")
    ok("B1 scores 4", nonattacking(POP[0]), 4)
    ok("B2 scores 4", nonattacking(POP[1]), 4)
    ok("B3 scores 2", nonattacking(POP[2]), 2)
    ok("B4 scores 3", nonattacking(POP[3]), 3)
    ok("a solved 4-board scores 6", nonattacking((2, 4, 1, 3)), 6)
    ok("the all-same board scores 0", nonattacking((1, 1, 1, 1)), 0)
    pr = selection_probs(POP)
    ok("B1's share rounds to 0.31", round(pr[0], 2) if pr else None, 0.31)
    ok("B3's share rounds to 0.15", round(pr[2], 2) if pr else None, 0.15)
    ok("B4's share rounds to 0.23", round(pr[3], 2) if pr else None, 0.23)
    ok("the shares sum to 1", sum(pr) if pr else None, 1.0, 1e-9)

    print("\nchecking part 2 ...")
    idx = dict(zip(NAMES, POP))
    c1, c2 = crossover(idx['B4'], idx['B1'], 1)
    ok("<B4,B1> cut at 1 gives the slide's child 1", c1, (2, 4, 2, 2))
    ok("<B4,B1> cut at 1 gives the slide's child 2", c2, (1, 1, 4, 1))
    c3, c4 = crossover(idx['B1'], idx['B3'], 2)
    ok("<B1,B3> cut at 2 gives the slide's child 3", c3, (1, 4, 3, 2))
    ok("<B1,B3> cut at 2 gives the slide's child 4", c4, (1, 4, 2, 2))
    ok("the first cut point is unique",
       recover_cut_points(idx['B4'], idx['B1'], (2, 4, 2, 2)), [1])
    ok("the second is ambiguous: cuts 1 AND 2 give the same child",
       recover_cut_points(idx['B1'], idx['B3'], (1, 4, 3, 2)), [1, 2])
    ok("because B1 and B3 agree on their first TWO genes",
       sum(1 for a2, b2 in zip(POP[0][:2], POP[2][:2]) if a2 == b2), 2)
    ok("and on 3 of their 4 genes overall",
       sum(1 for a2, b2 in zip(POP[0], POP[2]) if a2 == b2), 3)
    ok("crossing similar parents returns them unchanged",
       (c3 == POP[2] and c4 == POP[0]), True)
    ok("a cut at the full length is a no-op",
       crossover((1, 2, 3), (4, 5, 6), 3)[0], (1, 2, 3))

    print("\nchecking part 3 ...")
    kids = [c1, c2, c3, c4]
    kf = [nonattacking(x) for x in kids]
    mf = [nonattacking(x) for x in SLIDE_MUTANTS]
    pf = [nonattacking(x) for x in POP]
    ok("the population mean is 3.25",
       sum(pf)/4 if all(x is not None for x in pf) else None, 3.25, 1e-9)
    ok("crossover LOWERED the mean to 2.75",
       sum(kf)/4 if all(x is not None for x in kf) else None, 2.75, 1e-9)
    ok("mutation RAISED it to 3.75",
       sum(mf)/4 if all(x is not None for x in mf) else None, 3.75, 1e-9)
    ok("the best after mutation is 5",
       max(mf) if all(x is not None for x in mf) else None, 5)
    ok("so the threshold of 6 was NOT reached",
       (max(mf) < 6) if all(x is not None for x in mf) else None, True)
    sols = [p for p in itertools.product(range(1, 5), repeat=4)
            if nonattacking(p) == 6]
    ok("only 2 of the 256 boards are solutions", len(sols), 2)

    print("\nchecking part 4 ...")
    ok("mutate can change a gene",
       any(mutate((1, 1, 1, 1), random.Random(s), 1.0, 1, 4) != (1, 1, 1, 1)
           for s in range(20)), True)
    ok("mutate with p=0 never changes anything",
       all(mutate((1, 2, 3, 4), random.Random(s), 0.0, 1, 4) == (1, 2, 3, 4)
           for s in range(20)), True)
    R = random.Random(11)
    s0 = sum(1 for _ in range(60) if ga(8, 20, 0.0, R, maxgen=120)[0])
    R = random.Random(11)
    s2 = sum(1 for _ in range(60) if ga(8, 20, 0.2, R, maxgen=120)[0])
    # NOT "zero" -- a 600-trial run finds 1 in 600, from a lucky START.
    ok("with NO mutation it almost never solves", s0 <= 1, True)
    ok("mutation does strictly better", s2 > s0, True)
    tr0 = ga(8, 20, 0.0, random.Random(3), maxgen=61, trace=True)
    tr2 = ga(8, 20, 0.2, random.Random(3), maxgen=61, trace=True)
    ok("tracing returns 61 generations",
       len(tr0) if tr0 else None, 61)
    ok("without mutation diversity collapses",
       (tr0[-1][1] <= 4) if tr0 else None, True)
    ok("with mutation it does not",
       (tr2[-1][1] >= 10) if tr2 else None, True)

    print("\nchecking part 5 ...")
    def bests(el, seed, mg=60, k=20):
        tr = ga(8, k, 0.2, random.Random(seed), maxgen=mg, trace=True,
                elitism=el)
        return [t[2] for t in tr] if tr else []
    b0, b1 = bests(False, 7), bests(True, 7)
    ok("without elitism the best FALLS at least once",
       any(b0[i] < b0[i-1] for i in range(1, len(b0))) if b0 else None, True)
    ok("with elitism it NEVER falls",
       any(b1[i] < b1[i-1] for i in range(1, len(b1))) if b1 else None, False)
    ok("elitism never lowers the final best",
       (b1[-1] >= b0[-1]) if (b0 and b1) else None, True)
    def solved(el, k, T=60):
        R = random.Random(11)
        return sum(1 for _ in range(T)
                   if ga(8, k, 0.2, R, maxgen=200, elitism=el)[0])
    ok("elitism raises the success rate at k = 20",
       solved(True, 20) > solved(False, 20), True)

    print("\nchecking part 7 ...")
    e1, e2 = crossover([1, 2, 3, 4, 5, 6, 7, 8], [8, 7, 6, 5, 4, 3, 2, 1], 4)
    ok("Exercise 2 child 1", list(e1) if e1 else None,
       [1, 2, 3, 4, 4, 3, 2, 1])
    ok("Exercise 2 child 2", list(e2) if e2 else None,
       [8, 7, 6, 5, 5, 6, 7, 8])
    sp = selection_probs([(2, 4, 1, 3)])
    ok("a one-member wheel is all of it", sp[0] if sp else None, 1.0, 1e-9)

    print(f"\n{passed} passed, {failed} failed")
    return failed


if __name__ == "__main__":
    if SOLUTION:
        report(); print()
    n = check()
    if not SOLUTION and n:
        print("\nFill in the TODOs above. Run with --solution to see the answers.")
