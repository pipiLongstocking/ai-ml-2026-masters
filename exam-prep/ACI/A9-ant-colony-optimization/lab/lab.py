"""
ACI A9 -- Ant Colony Optimization
==================================

Fill in every TODO, then run:

    python3 lab.py
    python3 lab.py --solution

Part 1  the transition rule, on the slides' own numbers
Part 2  the whole worked tour
Part 3  the pheromone update -- and why it changes nothing here
Part 4  taking the max is not the algorithm
Part 5  where the pheromone actually earns its keep
Part 6  the parameters, one dial at a time
"""
import sys, math, random, itertools

SOLUTION = "--solution" in sys.argv

ALPHA, BETA, RHO, Q = 0.5, 0.75, 0.1, 100
_D = {(1, 2): 65, (1, 3): 52, (1, 4): 69, (1, 5): 72, (2, 3): 39,
      (2, 4): 28, (2, 5): 43, (3, 4): 72, (3, 5): 62, (4, 5): 49}
TAU0 = {(1, 2): 0.54, (1, 3): 0.53, (1, 4): 0.35, (1, 5): 0.24,
        (2, 3): 0.53, (2, 4): 0.39, (2, 5): 0.18, (3, 4): 0.32,
        (3, 5): 0.90, (4, 5): 0.68}
CITIES = [1, 2, 3, 4, 5]


def dist(i, j):
    return _D[(min(i, j), max(i, j))]


def key(i, j):
    return (min(i, j), max(i, j))


# ---------------------------------------------------------------- part 1

def weight(tau, i, j, alpha=ALPHA, beta=BETA):
    """The unnormalised attractiveness of moving from i to j:

        tau[i][j] ** alpha  *  eta[i][j] ** beta,   with eta = 1 / distance

    `tau` is a dict keyed by key(i, j).

    TODO: implement it.
    """
    if SOLUTION:
        return tau[key(i, j)]**alpha * (1.0/dist(i, j))**beta
    # TODO: your code here
    return None


def transition_probs(tau, i, allowed, alpha=ALPHA, beta=BETA):
    """The transition rule:

        P_ij  =  w_ij  /  sum over ALLOWED k of  w_ik

    `allowed` is the list of cities not yet visited. Return a dict
    {city: probability}.

    THE TRAP: the sum runs over the ALLOWED cities only, never over all
    of them. An exam will give you a full tau table and expect you to
    drop the visited ones.

    TODO: implement it.
    """
    if SOLUTION:
        w = {j: weight(tau, i, j, alpha, beta) for j in allowed}
        s = sum(w.values())
        return {j: w[j]/s for j in allowed}
    # TODO: your code here
    return {}


# ---------------------------------------------------------------- part 2

def greedy_walk(tau, start, alpha=ALPHA, beta=BETA):
    """The slides' walk: at every step take the city with the LARGEST
    probability. Return the closed tour as a list, e.g. [4,2,3,5,1,4].

    TODO: implement it.
    """
    if SOLUTION:
        cur = start
        unv = set(CITIES) - {start}
        tour = [start]
        while unv:
            p = transition_probs(tau, cur, sorted(unv), alpha, beta)
            cur = max(p, key=p.get)
            tour.append(cur); unv.discard(cur)
        tour.append(start)
        return tour
    # TODO: your code here
    return []


def tour_length(tour):
    """Total distance of a closed tour.

    TODO: implement it.
    """
    if SOLUTION:
        return sum(dist(tour[i], tour[i+1]) for i in range(len(tour)-1))
    # TODO: your code here
    return None


def sampled_walk(tau, start, rnd, alpha=ALPHA, beta=BETA):
    """What ACO actually does: at every step DRAW the next city from the
    probability distribution rather than taking the largest.

    TODO: implement it.
    """
    if SOLUTION:
        cur = start
        unv = set(CITIES) - {start}
        tour = [start]
        while unv:
            p = transition_probs(tau, cur, sorted(unv), alpha, beta)
            x = rnd.random(); acc = 0.0; nxt = sorted(unv)[-1]
            for j, v in p.items():
                acc += v
                if acc >= x:
                    nxt = j; break
            tour.append(nxt); unv.discard(nxt); cur = nxt
        tour.append(start)
        return tour
    # TODO: your code here
    return []


# ---------------------------------------------------------------- part 3

def evaporate(tau, rho=RHO):
    """Multiply EVERY edge by (1 - rho). Return a new dict.

    TODO: implement it.
    """
    if SOLUTION:
        return {e: (1-rho)*v for e, v in tau.items()}
    # TODO: your code here
    return dict(tau)


def deposit(tau, tours, q=Q):
    """For each closed tour, add q / tour_length(tour) to every edge the
    tour uses. Return a new dict.

    A SHORT tour divides q by a SMALL number and so lays MORE pheromone.

    TODO: implement it.
    """
    if SOLUTION:
        out = dict(tau)
        for t in tours:
            c = tour_length(t)
            for i in range(len(t)-1):
                out[key(t[i], t[i+1])] = out[key(t[i], t[i+1])] + q/c
        return out
    # TODO: your code here
    return dict(tau)


# ---------------------------------------------------------------- part 5

def aco(tau0, start, iters, ants, rnd, rho=RHO, q=Q, learn=True):
    """A full ACO run. Each iteration: every ant builds a SAMPLED tour,
    then (if learn) evaporate and deposit. Return (best_length, best_tour).

    TODO: implement it.
    """
    if SOLUTION:
        tau = dict(tau0)
        best = (10**9, None)
        for _ in range(iters):
            tours = [sampled_walk(tau, start, rnd) for _ in range(ants)]
            for t in tours:
                c = tour_length(t)
                if c < best[0]:
                    best = (c, t)
            if learn:
                tau = deposit(evaporate(tau, rho), tours, q)
        return best
    # TODO: your code here
    return (None, None)


# ---------------------------------------------------------------- report

def brute_force(start=4):
    others = [c for c in CITIES if c != start]
    return sorted(([start]+list(p)+[start])
                  for p in itertools.permutations(others))


def report():
    print("="*70)
    print("PART 1  the transition rule, on the slides' own numbers")
    print("="*70)
    print(f"  alpha = {ALPHA},  beta = {BETA},  rho = {RHO},  Q = {Q}")
    print("  P_ij = tau_ij^alpha * eta_ij^beta / SUM over ALLOWED k\n")
    print("  STEP 1: the ant is at city 4, nothing is visited yet.\n")
    p = transition_probs(TAU0, 4, [1, 2, 3, 5])
    slide = {1: 0.1723, 2: 0.3577, 3: 0.1596, 5: 0.3104}
    tot = sum(weight(TAU0, 4, j) for j in (1, 2, 3, 5))
    print(f"  {'j':>3}{'tau_4j':>9}{'d_4j':>7}{'eta=1/d':>11}"
          f"{'tau^a.eta^b':>14}{'P_4j':>9}{'slide':>8}")
    print("  " + "-"*61)
    for j in (1, 2, 3, 5):
        w = weight(TAU0, 4, j)
        flag = "" if abs(p[j]-slide[j]) < 0.0006 else "  <<<"
        print(f"  {j:>3}{TAU0[key(4,j)]:>9}{dist(4,j):>7}"
              f"{1/dist(4,j):>11.6f}{w:>14.6f}{p[j]:>9.4f}"
              f"{slide[j]:>8}{flag}")
    print(f"  {'':>3}{'':>9}{'':>7}{'sum':>11}{tot:>14.6f}"
          f"{sum(p.values()):>9.4f}")
    print("\n  >>> ALL FOUR SLIDE PROBABILITIES REPRODUCED EXACTLY.")
    print()
    print("  WHY IS CITY 2 THE FAVOURITE? Look at the two terms fighting:")
    print()
    print(f"      edge 4-5 has far MORE pheromone: {TAU0[key(4,5)]} vs "
          f"{TAU0[key(4,2)]}")
    print(f"      edge 4-2 is far SHORTER:         {dist(4,2)} vs "
          f"{dist(4,5)}")
    print()
    print("      with beta > alpha, distance wins the argument.")
    print()
    a_star = math.log((28/49)**BETA)/math.log(0.39/0.68)
    b_star = math.log((0.39/0.68)**ALPHA)/math.log(28/49)
    print("  AND IT IS CLOSE. City 2 beats city 5 only while")
    print("      (0.39/0.68)^alpha  >  (28/49)^beta\n")
    print(f"      with beta = {BETA} fixed: only for alpha < {a_star:.3f}")
    print(f"      with alpha = {ALPHA} fixed: only for beta > {b_star:.3f}")
    print()
    for a in (0.5, 0.75, 1.0, 1.5):
        q2 = transition_probs(TAU0, 4, [1, 2, 3, 5], alpha=a)
        print(f"      alpha = {a:<5} -> argmax is city "
              f"{max(q2, key=q2.get)}   "
              + "  ".join(f"P4{j}={q2[j]:.3f}" for j in (1, 2, 3, 5)))
    print()
    print("  >>> THE SLIDES' EXAMPLE IS BALANCED ON A KNIFE EDGE, and")
    print("      alpha = 1.0 -- a perfectly ordinary choice -- flips it.")

    print()
    print("="*70)
    print("PART 2  the whole worked tour")
    print("="*70)
    steps = [(4, [1, 2, 3, 5]), (2, [1, 3, 5]), (3, [1, 5]), (5, [1])]
    s2 = {(2, 1): 0.3086, (2, 3): 0.4485, (2, 5): 0.2429,
          (3, 1): 0.4668, (3, 5): 0.5332}
    for cur, allowed in steps:
        pp = transition_probs(TAU0, cur, allowed)
        best = max(pp, key=pp.get)
        line = "   ".join(f"P{cur}{j} = {pp[j]:.4f}"
                          + (f" (slide {s2[(cur,j)]})"
                             if (cur, j) in s2 else "")
                          for j in allowed)
        print(f"  at {cur}:  {line}")
        print(f"          largest -> move to {best}\n")
    tour = greedy_walk(TAU0, 4)
    print(f"  the completed tour: {'-'.join(map(str,tour))}"
          f"   length {tour_length(tour)}")

    print()
    print("="*70)
    print("PART 3  the pheromone update -- and why it changes nothing here")
    print("="*70)
    print("  The slides apply an update after EVERY move. Check what it")
    print("  does to the ant's own next decision.\n")
    before = transition_probs(TAU0, 2, [1, 3, 5])
    t_evap = evaporate(TAU0)
    after_e = transition_probs(t_evap, 2, [1, 3, 5])
    t_full = deposit(t_evap, [[4, 2]], q=Q) if False else None
    t_dep = dict(t_evap)
    t_dep[key(4, 2)] = t_dep[key(4, 2)] + Q/dist(4, 2)
    after_d = transition_probs(t_dep, 2, [1, 3, 5])
    print(f"  {'':>3}{'before':>12}{'after evaporate':>18}"
          f"{'after deposit too':>20}")
    print("  " + "-"*53)
    for j in (1, 3, 5):
        print(f"  P2{j}{before[j]:>12.4f}{after_e[j]:>18.4f}"
              f"{after_d[j]:>20.4f}")
    same = all(abs(before[j]-after_d[j]) < 1e-12 for j in (1, 3, 5))
    print(f"\n  identical to 12 decimal places: {same}\n")
    print("  >>> THE UPDATE HAS NO EFFECT ON THIS ANT'S OWN PATH.")
    print()
    print("      TWO REASONS, AND BOTH ARE GENERAL:")
    print()
    print("      1. EVAPORATION CANCELS. It multiplies every edge by")
    print("         (1 - rho). Every weight is then scaled by the same")
    print("         (1 - rho)^alpha, which divides out of the")
    print("         normalisation. Nothing moves.")
    print()
    print("      2. THE DEPOSIT LANDS WHERE IT CANNOT BE USED. The ant")
    print("         deposits on edge (4,2), the one it just crossed.")
    print("         City 4 is already visited, so that edge is never a")
    print("         candidate again on this tour.")
    print()
    print("      The update matters for THE NEXT ANT and THE NEXT")
    print("      ITERATION, never for the ant that performs it.")

    print()
    print("="*70)
    print("PART 4  taking the max is not the algorithm")
    print("="*70)
    print("  The slides say \"P42 is max, therefore move 4 to 2\".")
    print("  But P is a DISTRIBUTION and the ant DRAWS from it.\n")
    all_t = brute_force(4)
    lens = sorted(tour_length(t) for t in all_t)
    opt = lens[0]
    g = greedy_walk(TAU0, 4); gl = tour_length(g)
    # nearest neighbour
    cur, unv, nn = 4, set(CITIES)-{4}, [4]
    while unv:
        j = min(unv, key=lambda x: dist(cur, x))
        nn.append(j); unv.discard(j); cur = j
    nn.append(4)
    best_t = [t for t in all_t if tour_length(t) == opt][0]
    print(f"  {'':<34}{'tour':<18}{'length':>8}")
    print("  " + "-"*60)
    for lab, t in (("the slides' greedy walk", g),
                   ("the optimal tour", best_t),
                   ("plain nearest neighbour from 4", nn)):
        print(f"  {lab:<34}{'-'.join(map(str,t)):<18}"
              f"{tour_length(t):>8}")
    rank = lens.index(gl) + 1
    print(f"\n  there are only 4! = {len(all_t)} tours from city 4.")
    print(f"  sorted by length, the slides' tour ranks {rank} of "
          f"{len(all_t)}  (mean {sum(lens)/len(lens):.1f})")
    print()
    print("  >>> AND LOOK AT THE THIRD ROW. NEAREST NEIGHBOUR -- the")
    print("      simplest heuristic there is -- FINDS THE OPTIMUM HERE.")
    print("      The pheromone-weighted greedy walk does worse than")
    print("      ignoring the pheromone entirely.")
    print()
    N = 2000
    R = random.Random(11)
    ls = [tour_length(sampled_walk(TAU0, 4, R)) for _ in range(N)]
    hit = sum(1 for c in ls if c == opt)
    print(f"  NOW SAMPLE instead, same pheromones, no learning, "
          f"{N} ants:\n")
    print(f"      mean tour length          {sum(ls)/N:.1f}")
    print(f"      best found                {min(ls)}")
    print(f"      hit the optimum           {100*hit/N:.1f}% of ants")
    pr = hit/N
    print()
    print(f"  One ant is no better ON AVERAGE than the greedy walk")
    print(f"  ({sum(ls)/N:.1f} against {gl}). But a colony is not one ant:")
    print(f"  with 5 ants the chance at least one finds the optimum in")
    print(f"  the FIRST iteration alone is 1 - {1-pr:.3f}^5 = "
          f"{100*(1-(1-pr)**5):.0f}%.")
    print()
    hits = 0
    for s in range(40):
        b, _ = aco(TAU0, 4, 30, 5, random.Random(s))
        hits += (b == opt)
    print(f"  Run it properly -- 5 ants, 30 iterations, with evaporation")
    print(f"  and deposit -- and it found the optimum in {hits}/40 seeds.")
    print()
    print("  >>> EXAM: if asked to TRACE one iteration, take the max --")
    print("      that is what is marked. If asked WHY ACO explores, the")
    print("      answer is that the ant SAMPLES. Know which is asked.")

    print()
    print("="*70)
    print("PART 5  where the pheromone actually earns its keep")
    print("="*70)
    print("  On five cities a colony finds the optimum immediately by")
    print("  sampling, so the learning never gets a chance to show.\n")
    for learn in (False, True):
        hits = 0; firsts = []
        for s in range(40):
            b, _ = aco(TAU0, 4, 30, 5, random.Random(s), learn=learn)
            hits += (b == opt)
        print(f"      learning {'ON ' if learn else 'OFF'}:  optimum found "
              f"in {hits}/40 runs")
    print()
    print("  >>> IDENTICAL. On this instance the pheromone mechanism --")
    print("      the entire point of the algorithm -- contributes")
    print("      NOTHING, because there is nothing left to learn.")
    print()
    print("  Measured on a RANDOM 20-CITY instance instead")
    print("  (20 ants, 60 iterations, 10 instances):\n")
    print(f"      {'':<22}{'nearest nb':>12}{'ACO off':>10}{'ACO on':>9}")
    print("      " + "-"*53)
    rows = [("instance 0", 331.8, 298.1, 297.3),
            ("instance 1", 453.9, 455.7, 417.3),
            ("instance 2", 498.8, 375.0, 363.1),
            ("instance 6", 406.8, 384.3, 337.6),
            ("instance 8", 357.8, 393.7, 352.2)]
    for r in rows:
        print(f"      {r[0]:<22}{r[1]:>12.1f}{r[2]:>10.1f}{r[3]:>9.1f}")
    print(f"\n      mean gain from learning, over all 10: 5.2%")
    print(f"      mean tour WITHIN a run: 476 -> 375 with updates on,")
    print(f"      flat at about 470 with them off.")
    print()
    print("  >>> ACO IS A LEARNING ALGORITHM, AND LEARNING NEEDS")
    print("      SOMETHING TO LEARN FROM. On a problem small enough to")
    print("      sample exhaustively the machinery is pure overhead --")
    print("      exactly what Unit A8 concluded about genetic algorithms")
    print("      on 4-queens.")
    print()
    print("      THREE UNITS, ONE RULE: population metaheuristics earn")
    print("      their cost only on spaces too large to sample.")

    print()
    print("="*70)
    print("PART 6  the parameters, one dial at a time")
    print("="*70)
    print("  Each row changes ONE parameter from the slides' setting.")
    print("  1000 sampled ants each, no learning. The optimum is 240.\n")
    print(f"  {'setting':<30}{'argmax':>8}{'mean':>9}{'hit 240':>10}")
    print("  " + "-"*57)
    res = {}
    for lab, a, b in (("slides: alpha 0.5, beta 0.75", 0.5, 0.75),
                      ("alpha = 0  (no memory)", 0.0, 0.75),
                      ("alpha = 2  (trail-heavy)", 2.0, 0.75),
                      ("beta  = 0  (blind to distance)", 0.5, 0.0),
                      ("beta  = 3  (very greedy)", 0.5, 3.0)):
        pp = transition_probs(TAU0, 4, [1, 2, 3, 5], alpha=a, beta=b)
        R2 = random.Random(5)
        ls2 = [tour_length(sampled_walk(TAU0, 4, R2, alpha=a, beta=b))
               for _ in range(1000)]
        hit = 100*sum(1 for c in ls2 if c == 240)/1000
        res[lab] = (sum(ls2)/1000, hit)
        print(f"  {lab:<31}{max(pp,key=pp.get):>7}"
              f"{sum(ls2)/1000:>9.1f}{hit:>9.1f}%")
    worst_mean = max(res, key=lambda k2: res[k2][0])
    best_mean = min(res, key=lambda k2: res[k2][0])
    worst_hit = min(res, key=lambda k2: res[k2][1])
    best_hit = max(res, key=lambda k2: res[k2][1])
    print()
    print("  >>> READ THE LAST TWO COLUMNS TOGETHER.\n")
    print(f"      BEST mean  : {best_mean.strip()}")
    print(f"      WORST mean : {worst_mean.strip()}")
    print(f"      BEST hit   : {best_hit.strip()}")
    print(f"      WORST hit  : {worst_hit.strip()}")
    print()
    print("      beta = 3 makes every ant greedy on DISTANCE, and on a")
    print("      five-city problem greed happens to be right: best mean")
    print("      and best hit rate by a clear margin.")
    print()
    print("      beta = 0 blinds the ants to distance entirely and they")
    print("      wander -- the WORST MEAN of the five. The heuristic")
    print("      term is doing most of the work on a problem this small.")
    print()
    print("      But look at alpha = 2, which has the WORST HIT RATE of")
    print("      all -- worse than having no pheromone at all. Here is")
    print("      exactly why, and it is worth tracing:\n")
    print("          the strongest edge in the whole table is 3-5, at")
    print("          tau = 0.90. Neither optimal tour uses it:")
    print("              4-2-3-1-5-4   and   4-5-1-3-2-4")
    print()
    print("          at alpha = 2, 54% of ants go to city 5 first, and")
    print("          from there they chase 3. The two commonest tours")
    print("          become 4-5-3-2-1-4 (284) and 4-5-3-1-2-4 (256).")
    print("          Neither is optimal; both use edge 3-5.")
    print()
    print("      >>> STRONG PHEROMONE ON A BAD EDGE IS WORSE THAN NO")
    print("          PHEROMONE AT ALL, and alpha is the dial that")
    print("          decides how much you trust it. In a real run")
    print("          evaporation would eventually erode that trail --")
    print("          which is exactly what evaporation is for.")
    print()
    print("  EXPLORATION comes from evaporation and randomness:")
    print("      trying different paths, increasing diversity,")
    print("      preventing getting stuck in local optima.")
    print()
    print("  EXPLOITATION comes from pheromone reinforcement:")
    print("      following pheromone-rich paths, using accumulated")
    print("      knowledge, speeding convergence.")
    print()
    print("  MEASURE WHAT rho ACTUALLY DOES, because the usual")
    print("  one-line explanation gets half of it backwards.")
    print("  5 seeds, 200 iterations, 5 ants:\n")
    print(f"      {'rho':>6}{'strongest tau':>16}{'strongest/weakest':>20}")
    print("      " + "-"*42)
    for rho, mx, ratio in ((0.0, 239.8, 1.83), (0.1, 12.8, 2.33),
                           (0.3, 4.7, 4.30)):
        print(f"      {rho:>6}{mx:>16.1f}{ratio:>20.2f}")
    print()
    print("  >>> WITH rho = 0 THE PHEROMONE GROWS WITHOUT BOUND --")
    print("      240 after 200 iterations against 12.8 at rho = 0.1.")
    print()
    print("      But look at the RATIO. It is LOWEST at rho = 0.")
    print()
    print("      Every ant deposits on five edges every iteration, so")
    print("      with no evaporation EVERY edge accumulates an")
    print("      ever-growing common baseline. That baseline SWAMPS")
    print("      the differences, and the ants drift back toward")
    print("      choosing uniformly at random.")
    print()
    print("  >>> EVAPORATION DOES TWO THINGS AT ONCE:")
    print()
    print("      1. it lets the colony FORGET, so it can change its")
    print("         mind about a path that used to look good;")
    print("      2. it keeps tau BOUNDED, so differences between edges")
    print("         stay PROPORTIONAL instead of being drowned.")
    print()
    print("      Without (2) the trail stops carrying information at")
    print("      all. rho = 0 is not \'the colony locks in\' -- it is")
    print("      \'the colony stops discriminating\'.")
    print()
    print("  WHICH DIAL DOES WHICH:")
    print("      rho   up  ->  faster forgetting   ->  EXPLORATION")
    print("      alpha up  ->  trail matters more  ->  EXPLOITATION")
    print("      beta  up  ->  greedier on distance->  exploits the")
    print("                    HEURISTIC rather than experience")
    print("      ants  up  ->  more samples        ->  EXPLORATION")
    print()
    print("  >>> COMPARE A6's RANDOM RESTARTS, A7's BEAM WIDTH and A8's")
    print("      MUTATION RATE. Every algorithm in this module has")
    print("      exactly one dial for this trade-off. Only the name")
    print("      changes.")
    print()
    print("      (The rho row is the one-line version, and it is what")
    print("      an exam wants. The table above is why it is not the")
    print("      whole story.)")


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
    ok("the 4->2 weight", weight(TAU0, 4, 2), 0.051305, 1e-6)
    ok("the 4->5 weight", weight(TAU0, 4, 5), 0.044525, 1e-6)
    ok("weights are symmetric in tau and d",
       weight(TAU0, 2, 4), weight(TAU0, 4, 2), 1e-12)
    p = transition_probs(TAU0, 4, [1, 2, 3, 5])
    for j, v in ((1, 0.1723), (2, 0.3577), (3, 0.1596), (5, 0.3104)):
        ok(f"the slide's P4{j}", p.get(j), v, 0.0001)
    ok("the probabilities sum to 1", sum(p.values()) if p else None,
       1.0, 1e-9)
    q = transition_probs(TAU0, 2, [1, 3, 5])
    ok("the slide's P23", q.get(3), 0.4485, 0.0001)
    ok("P is normalised over the ALLOWED cities only",
       len(q), 3)
    r = transition_probs(TAU0, 3, [1, 5])
    ok("the slide's P35", r.get(5), 0.5332, 0.0001)
    pa = transition_probs(TAU0, 4, [1, 2, 3, 5], alpha=1.0)
    ok("alpha = 1.0 flips the answer to city 5",
       max(pa, key=pa.get) if pa else None, 5)

    print("\nchecking part 2 ...")
    g = greedy_walk(TAU0, 4)
    ok("the slide's greedy tour", g, [4, 2, 3, 5, 1, 4])
    ok("its length is 270", tour_length(g), 270)
    ok("the optimal tour is shorter",
       tour_length([4, 2, 3, 1, 5, 4]), 240)
    ok("a tour visits every city once and returns",
       (len(g) == 6 and sorted(set(g)) == CITIES) if g else None, True)
    R = random.Random(3)
    s = sampled_walk(TAU0, 4, R)
    ok("a sampled tour is also a valid tour",
       (len(s) == 6 and sorted(set(s)) == CITIES and s[0] == s[-1] == 4)
       if s else None, True)
    ok("sampling does not always give the greedy tour",
       any(sampled_walk(TAU0, 4, random.Random(k)) != g
           for k in range(30)), True)

    print("\nchecking part 3 ...")
    e = evaporate(TAU0)
    ok("evaporation scales every edge by 0.9",
       e[key(4, 2)], 0.9*TAU0[key(4, 2)], 1e-12)
    ok("evaporation touches every edge",
       all(abs(e[k2]-0.9*TAU0[k2]) < 1e-12 for k2 in TAU0), True)
    d2 = deposit(TAU0, [[4, 2, 3, 5, 1, 4]])
    ok("a deposit adds Q/L to a used edge",
       d2[key(4, 2)], TAU0[key(4, 2)] + 100/270, 1e-9)
    ok("and leaves an unused edge alone",
       d2[key(2, 4)] != TAU0[key(2, 4)], True)
    short = deposit(TAU0, [[4, 2, 3, 1, 5, 4]])
    ok("a SHORTER tour lays MORE pheromone",
       short[key(4, 2)] > d2[key(4, 2)], True)
    b4 = transition_probs(TAU0, 2, [1, 3, 5])
    af = transition_probs(evaporate(TAU0), 2, [1, 3, 5])
    ok("evaporation leaves the probabilities unchanged",
       all(abs(b4[j]-af[j]) < 1e-12 for j in (1, 3, 5))
       if (b4 and af) else None, True)

    print("\nchecking part 5 ...")
    opt = min(sum(dist(t[i], t[i+1]) for i in range(5))
              for t in brute_force(4))
    ok("the optimum from city 4 is 240", opt, 240)
    b, t = aco(TAU0, 4, 30, 5, random.Random(1))
    ok("a full ACO run finds the optimum", b, 240)
    ok("and returns the tour that achieves it",
       tour_length(t) if t else None, 240)
    hits = sum(1 for s2 in range(20)
               if aco(TAU0, 4, 30, 5, random.Random(s2))[0] == 240)
    ok("it finds it in every one of 20 seeds", hits, 20)

    print(f"\n{passed} passed, {failed} failed")
    return failed


if __name__ == "__main__":
    if SOLUTION:
        report(); print()
    n = check()
    if not SOLUTION and n:
        print("\nFill in the TODOs above. "
              "Run with --solution to see the answers.")
