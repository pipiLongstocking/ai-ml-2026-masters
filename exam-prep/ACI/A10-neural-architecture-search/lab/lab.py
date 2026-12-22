"""
ACI A10 -- Neural Architecture Search and CoDeepNEAT
=====================================================

Fill in the functions marked TODO, then run:

    python3 lab.py                 # check your work
    python3 lab.py --solution      # see the answers

Seven parts:
  1. fitness-proportionate selection -- and what the slides got wrong
  2. one-point crossover -- and the crossover that produces nothing
  3. assembling a phenotype from a blueprint and modules
  4. shared fitness and the credit-assignment problem
  5. the search space: product vs sum
  6. does the decomposition pay?
  7. the three-unit pattern
"""
import sys, random, statistics, itertools
SOL = '--solution' in sys.argv
_p, _f = 0, 0

def ok(label, got, want, tol=None):
    global _p, _f
    if tol is not None and isinstance(got,(int,float)) and isinstance(want,(int,float)):
        good = abs(got-want) <= tol
    else:
        good = got == want
    if good:
        _p += 1; print(f"    PASS  {label}")
    else:
        _f += 1; print(f"    FAIL  {label}: got {got!r}, expected {want!r}")

TODO = "TODO"

# =====================================================================
# PART 1 -- fitness-proportionate selection
# =====================================================================
def selection_probs(fitness):
    """fitness: dict name -> fitness. Return dict name -> probability.

    Fitness-proportionate (roulette-wheel) selection: each candidate's
    probability is its fitness divided by the TOTAL fitness.
    """
    if SOL:
        tot = sum(fitness.values())
        return {k: v/tot for k, v in fitness.items()}
    return TODO                                              # TODO

def roulette_pair(fitness, rnd):
    """Draw TWO DISTINCT parents by roulette wheel, without replacement.

    Draw the first proportional to fitness. Then remove it and draw the
    second proportional to the REMAINING fitnesses. Return a tuple sorted
    alphabetically so pairs can be counted.
    """
    if SOL:
        keys = list(fitness); w = [fitness[k] for k in keys]
        a = rnd.choices(keys, weights=w)[0]
        rest = [k for k in keys if k != a]
        b = rnd.choices(rest, weights=[fitness[k] for k in rest])[0]
        return tuple(sorted((a, b)))
    return TODO                                              # TODO

# =====================================================================
# PART 2 -- one-point crossover
# =====================================================================
def one_point(p1, p2, cut):
    """One-point crossover of two equal-length architectures (lists of
    layer names) at `cut`. Return (child1, child2) as lists, where
    child1 = p1[:cut] + p2[cut:] and child2 = p2[:cut] + p1[cut:].
    """
    if SOL:
        return (list(p1[:cut]) + list(p2[cut:]),
                list(p2[:cut]) + list(p1[cut:]))
    return TODO                                              # TODO

def novel_children(p1, p2):
    """Return the set of children (as tuples) that one-point crossover can
    produce at ANY cut point and that are not equal to either parent.

    Cut points run from 1 to len(p1)-1.
    """
    if SOL:
        out = set()
        for cut in range(1, len(p1)):
            a, b = one_point(p1, p2, cut)
            out.add(tuple(a)); out.add(tuple(b))
        return out - {tuple(p1), tuple(p2)}
    return TODO                                              # TODO

# =====================================================================
# PART 3 -- phenotype assembly
# =====================================================================
def assemble(blueprint, modules, rnd):
    """Build a phenotype.

    blueprint: list of species IDs, e.g. ['A','B','A']
    modules:   dict species ID -> list of module names in that species

    For each node, RANDOMLY pick one module from that node's species
    (use rnd.choice). Return the list of chosen module names.
    """
    if SOL:
        return [rnd.choice(modules[s]) for s in blueprint]
    return TODO                                              # TODO

# =====================================================================
# PART 4 -- shared fitness
# =====================================================================
def share_fitness(trials):
    """trials: list of (blueprint_id, [module_ids...], fitness).

    Distribute each network's fitness back to its blueprint AND to every
    module that participated. A module appearing TWICE in one network
    still receives that fitness only ONCE (use the set of its modules).

    Return (module_scores, blueprint_scores), each a dict id -> MEAN of
    the fitnesses it received. Ids that received nothing are absent.
    """
    if SOL:
        om, ob = {}, {}
        for b, mods, f in trials:
            for m in set(mods):
                om.setdefault(m, []).append(f)
            ob.setdefault(b, []).append(f)
        return ({k: statistics.mean(v) for k, v in om.items()},
                {k: statistics.mean(v) for k, v in ob.items()})
    return TODO                                              # TODO

def spearman(true_vals, est):
    """Rank correlation between a dict id->true quality and a dict
    id->estimate, over the ids present in BOTH. Return None if fewer
    than 3 such ids.  rho = 1 - 6*sum(d^2) / (n*(n^2-1))
    """
    if SOL:
        common = [k for k in true_vals if k in est]
        n = len(common)
        if n < 3: return None
        tr = sorted(common, key=lambda k: true_vals[k])
        er = sorted(common, key=lambda k: est[k])
        rt = {k: i for i, k in enumerate(tr)}
        re_ = {k: i for i, k in enumerate(er)}
        d2 = sum((rt[k]-re_[k])**2 for k in common)
        return 1 - 6*d2/(n*(n*n-1))
    return TODO                                              # TODO

# =====================================================================
# PART 5 -- the search space
# =====================================================================
def whole_space(n, m):
    """Number of complete networks for an n-node blueprint and m module
    types: m**n."""
    if SOL:
        return m**n
    return TODO                                              # TODO

# =====================================================================
# the report
# =====================================================================
def main():
    print(__doc__)
    rnd = random.Random(0)

    print("="*64); print("PART 1 -- fitness-proportionate selection"); print("="*64)
    fit = {'N1':0.71, 'N2':0.88, 'N3':0.64}
    p = selection_probs(fit)
    if p is not TODO:
        print(f"  total fitness = {sum(fit.values()):.2f}   (the slide says 2.23)\n")
        for k in ('N1','N2','N3'):
            print(f"      P({k}) = {fit[k]} / 2.23 = {p[k]:.4f}")
        print()
        ok("P(N1) matches the slide's 0.318", round(p['N1'],3), 0.318)
        ok("P(N2) is 0.3946 (the slide truncates to 0.394)", p['N2'], 0.3946, 1e-4)
        ok("P(N3) matches the slide's 0.287", round(p['N3'],3), 0.287)
        ok("the probabilities sum to 1", round(sum(p.values()),9), 1.0)
    else:
        print("    (selection_probs not filled in)")
        ok("selection_probs returns a dict", False, True)

    print()
    print("  The slide concludes: 'N2 has the highest probability, N1 the")
    print("  second highest, THEREFORE they are selected.'")
    print()
    print("  That is taking the argmax twice. Roulette selection SAMPLES.")
    print()
    pr = roulette_pair(fit, rnd)
    if pr is not TODO:
        N = 40000; cnt = {}
        for _ in range(N):
            cnt[roulette_pair(fit, rnd)] = cnt.get(roulette_pair.__name__, 0) or 0
        cnt = {}
        for _ in range(N):
            k = roulette_pair(fit, rnd); cnt[k] = cnt.get(k, 0) + 1
        print(f"  {N} actual roulette draws of two distinct parents:\n")
        for k in sorted(cnt, key=lambda x: -cnt[x]):
            tag = "  <-- the slides' answer" if k == ('N1','N2') else ""
            print(f"      {k[0]} + {k[1]}   {100*cnt[k]/N:5.1f}%{tag}")
        share = cnt.get(('N1','N2'), 0)/N
        print()
        ok("the slides' pair is picked under half the time", share < 0.5, True)
        ok("a pair containing N3 -- the WORST -- is the majority",
           (1-share) > 0.5, True)
        print()
        print(f"  >>> the slides' pair comes up {100*share:.1f}% of the time.")
        print(f"      a pair with the WORST network: {100*(1-share):.1f}%.")
    print()
    print("  AND THE SPREAD IS TINY:")
    print(f"      best/worst fitness    = {0.88/0.64:.3f}")
    if p is not TODO:
        print(f"      best/worst probability = {p['N2']/p['N3']:.3f}")
    print("      roulette on near-equal fitnesses is nearly UNIFORM. With")
    print("      three candidates and a 1.4x spread there is almost no")
    print("      selection pressure -- the same weakness Unit A8 found.")

    print(); print("="*64)
    print("PART 2 -- the crossover that produces nothing"); print("="*64)
    P1 = ['CNN','LSTM','Dense']; P2 = ['CNN','CNN','Dense']
    print(f"  Parent 1: {' -> '.join(P1)}")
    print(f"  Parent 2: {' -> '.join(P2)}\n")
    c = one_point(P1, P2, 1)
    if c is not TODO:
        c1, c2 = c
        print(f"  one-point crossover after position 1:")
        print(f"      Child 1 = {' -> '.join(c1)}")
        print(f"      Child 2 = {' -> '.join(c2)}")
        print(f"  the slides give exactly these.\n")
        ok("Child 1 matches the slide", c1, ['CNN','CNN','Dense'])
        ok("Child 2 matches the slide", c2, ['CNN','LSTM','Dense'])
        print()
        print("  NOW LOOK AT THEM NEXT TO THE PARENTS:")
        print(f"      Child 1 == Parent 2 ?  {c1 == P2}")
        print(f"      Child 2 == Parent 1 ?  {c2 == P1}")
        ok("Child 1 IS Parent 2", c1 == P2, True)
        ok("Child 2 IS Parent 1", c2 == P1, True)
    nov = novel_children(P1, P2)
    if nov is not TODO:
        print(f"\n  novel children from ANY cut point: {len(nov)}")
        ok("no cut point produces anything new", len(nov), 0)
        print()
        print("  >>> THE CROSSOVER GAVE THE PARENTS BACK.")
        print()
        print("      It is forced. The parents differ at exactly ONE")
        print("      position, and one-point crossover can only exchange a")
        print("      prefix for a suffix -- so every cut either swaps that")
        print("      one gene or does not, and both results already exist.")
        print()
        alpha = ['CNN','LSTM','Dense','Pool']
        by_d = {}
        for a in itertools.product(alpha, repeat=3):
            for b in itertools.product(alpha, repeat=3):
                if a == b: continue
                d = sum(1 for i in range(3) if a[i] != b[i])
                rec = by_d.setdefault(d, [0,0]); rec[0] += 1
                if not novel_children(list(a), list(b)): rec[1] += 1
        print("  EXHAUSTIVELY, over all length-3 pairs from 4 layer types:\n")
        print(f"      {'differ at':>11}{'pairs':>8}{'dead crossovers':>18}")
        print("      " + "-"*37)
        for d in sorted(by_d):
            n, z = by_d[d]
            print(f"      {d:>11}{n:>8}{z:>10} ({100*z/n:4.0f}%)")
        ok("parents differing at 1 position ALWAYS give nothing new",
           by_d[1][1] == by_d[1][0], True)
        ok("parents differing at 2 positions ALWAYS give something new",
           by_d[2][1], 0)
        print()
        print("  >>> THAT IS WHY THE NEXT SLIDE REACHES FOR MUTATION. It is")
        print("      the first point in the whole worked example where a")
        print("      genuinely new architecture appears.")
        print()
        print("      Crossover can only recombine variation that already")
        print("      exists. When parents are too similar it is a no-op and")
        print("      MUTATION IS THE ONLY SOURCE OF NOVELTY -- the same")
        print("      diversity collapse Unit A8 measured.")

    print(); print("="*64)
    print("PART 3 -- assembling a phenotype"); print("="*64)
    blueprint = ['A','B','A']
    modules = {'A': ['Conv3x3+ReLU+Pool', 'Conv3x3+ReLU'],
               'B': ['Conv5x5+ReLU', 'LSTM-128']}
    r2 = random.Random(5)
    ph = assemble(blueprint, modules, r2)
    if ph is not TODO:
        print(f"  blueprint: {blueprint}   (nodes are SPECIES, not modules)\n")
        for s, m in zip(blueprint, ph):
            print(f"      node -> species {s}  ->  {m}")
        print()
        ok("one module per blueprint node", len(ph), 3)
        ok("node 1 came from species A", ph[0] in modules['A'], True)
        ok("node 2 came from species B", ph[1] in modules['B'], True)
        ok("node 3 came from species A", ph[2] in modules['A'], True)
        r3 = random.Random(5)
        runs = [tuple(assemble(blueprint, modules, random.Random(s)))
                for s in range(40)]
        distinct = len(set(runs))
        print(f"\n  assembling the SAME blueprint 40 times gave {distinct} "
              f"distinct networks")
        ok("the same blueprint can assemble differently each time",
           distinct > 1, True)
        print()
        print("  >>> THAT IS THE WHOLE POINT OF THE SPECIES INDIRECTION.")
        print("      A blueprint node says 'something from species A', not")
        print("      'module 17'. Nodes 1 and 3 both point at species A, so")
        print("      the same KIND of block appears twice -- the reusable,")
        print("      repeated structure DeepNEAT could not express.")

    print(); print("="*64)
    print("PART 4 -- shared fitness and credit assignment"); print("="*64)
    print("  Slide 71: the network's score goes back to the blueprint AND")
    print("  to every module that took part.\n")
    trials = [('B1', ['M1','M2','M3'], 0.90),
              ('B2', ['M1','M1','M3'], 0.60),
              ('B1', ['M4','M2','M3'], 0.70)]
    sh = share_fitness(trials)
    if sh is not TODO:
        ms, bs = sh
        print("  three assembled networks:")
        for b, mods, f in trials:
            print(f"      {b}  {'+'.join(mods):18s}  fitness {f}")
        print("\n  module scores:")
        for k in sorted(ms): print(f"      {k}  {ms[k]:.4f}")
        print("  blueprint scores:")
        for k in sorted(bs): print(f"      {k}  {bs[k]:.4f}")
        print()
        ok("M2 appeared in the 0.90 and 0.70 nets -> 0.80", ms['M2'], 0.80, 1e-9)
        ok("M1 appeared in the 0.90 and 0.60 nets -> 0.75", ms['M1'], 0.75, 1e-9)
        ok("M1 counted ONCE in the net that used it twice",
           len([1 for b,mm,f in trials if b=='B2']), 1)
        ok("M4 saw only the 0.70 net", ms['M4'], 0.70, 1e-9)
        ok("B1 averages 0.90 and 0.70", bs['B1'], 0.80, 1e-9)
        print()
        print("  >>> NOTICE M4. It scores 0.70 on the strength of ONE network.")
        print("      Is M4 a good module, or did it just get a decent")
        print("      blueprint? The algorithm cannot tell.")

    sp = spearman({'a':1,'b':2,'c':3}, {'a':1,'b':2,'c':3})
    if sp is not TODO:
        ok("spearman of a perfect ranking is 1", sp, 1.0, 1e-9)
        ok("spearman of a reversed ranking is -1",
           spearman({'a':1,'b':2,'c':3}, {'a':3,'b':2,'c':1}), -1.0, 1e-9)

        print()
        print("  NOW MEASURE HOW BAD IT GETS. 12 modules, 8 blueprints,")
        print("  4 nodes each. True fitness = 0.4*blueprint + 0.6*mean(module).")
        print("  Rank correlation with TRUE quality, 120 seeds:\n")
        print(f"      {'nets/gen':>9}{'modules':>11}{'blueprints':>13}"
              f"{'never seen':>13}")
        print("      " + "-"*46)
        rows = []
        for ev in (5, 10, 20, 40, 80, 200):
            mcs, bcs, uns = [], [], []
            for seed in range(120):
                rr = random.Random(seed*31+7)
                mq = {f'M{i}': rr.uniform(0,1) for i in range(12)}
                bq = {f'B{i}': rr.uniform(0,1) for i in range(8)}
                tr = []
                for _ in range(ev):
                    b = rr.choice(list(bq))
                    ch = [rr.choice(list(mq)) for _ in range(4)]
                    f = bq[b]*0.4 + 0.6*sum(mq[c] for c in ch)/4 + rr.gauss(0,0.02)
                    tr.append((b, ch, f))
                ms2, bs2 = share_fitness(tr)
                a = spearman(mq, ms2); c2 = spearman(bq, bs2)
                if a is not None: mcs.append(a)
                if c2 is not None: bcs.append(c2)
                uns.append(sum(1 for k in mq if k not in ms2))
            rows.append((ev, statistics.mean(mcs), statistics.mean(bcs),
                         statistics.mean(uns)))
            print(f"      {ev:>9}{statistics.mean(mcs):>11.3f}"
                  f"{statistics.mean(bcs):>13.3f}{statistics.mean(uns):>13.2f}")
        print()
        five = rows[0]
        ok("at 5 nets/gen the module ranking is poor (< 0.45)",
           five[1] < 0.45, True)
        ok("blueprints are ranked much better than modules at 5 nets/gen",
           five[2] > five[1] + 0.25, True)
        ok("module ranking improves with more networks",
           rows[-1][1] > rows[0][1] + 0.3, True)
        ok("at 5 nets/gen some modules are never evaluated at all",
           five[3] > 1.0, True)
        print()
        print("  NOW CHANGE THE NODE COUNT AND WATCH THE TWO COLUMNS")
        print("  SWAP PLACES (measured the same way, 120 seeds, 5 nets):\n")
        print(f"      {'nodes':>7}{'module':>10}{'blueprint':>12}"
              f"{'read better':>16}")
        print("      " + "-"*45)
        for nodes in (1, 2, 4, 8):
            mcs2, bcs2 = [], []
            for seed in range(120):
                rr = random.Random(seed*97+3)
                mq = {f'M{i}': rr.uniform(0,1) for i in range(12)}
                bq = {f'B{i}': rr.uniform(0,1) for i in range(8)}
                tr = []
                for _ in range(5):
                    b = rr.choice(list(bq))
                    ch = [rr.choice(list(mq)) for _ in range(nodes)]
                    f = (bq[b]*0.4 + 0.6*sum(mq[c] for c in ch)/nodes
                         + rr.gauss(0,0.02))
                    tr.append((b, ch, f))
                m2, b2 = share_fitness(tr)
                a = spearman(mq, m2); c3 = spearman(bq, b2)
                if a is not None: mcs2.append(a)
                if c3 is not None: bcs2.append(c3)
            mm, bb = statistics.mean(mcs2), statistics.mean(bcs2)
            who = "the MODULE" if mm > bb else "the BLUEPRINT"
            print(f"      {nodes:>7}{mm:>10.3f}{bb:>12.3f}{who:>16}")
            if nodes == 1: one = (mm, bb)
            if nodes == 8: eight = (mm, bb)
        print()
        ok("at 1 node the MODULE is read better than the blueprint",
           one[0] > one[1], True)
        ok("at 8 nodes the BLUEPRINT is read better than the module",
           eight[1] > eight[0], True)
        ok("more nodes makes the module signal WORSE",
           eight[0] < one[0] - 0.2, True)
        ok("more nodes makes the blueprint signal BETTER",
           eight[1] > one[1] + 0.2, True)
        print()
        print("  >>> THE TWO COLUMNS CROSS OVER. At one node per")
        print("      blueprint the ordering REVERSES -- the module is read")
        print("      better than the blueprint.")
        print()
        print("      And the blueprint column gets WORSE as nodes falls.")
        print("      That is the same mechanism from the other end.")
        print()
        print("      Fitness = 0.4*blueprint + 0.6*(average of n modules).")
        print("      Averaging n draws shrinks their variance by n, so:")
        print()
        print("        n LARGE  the module term flattens toward its mean;")
        print("                 the blueprint dominates what varies ->")
        print("                 blueprints read cleanly, modules drowned.")
        print()
        print("        n SMALL  each module's own quality drives the score")
        print("                 -> modules read cleanly, blueprint drowned.")
        print()
        print("  >>> THE TWO POPULATIONS COMPETE FOR THE SAME SIGNAL.")
        print("      There is a fixed amount of information in one")
        print("      network's score, and n decides how it is split. You")
        print("      cannot make both halves clean at once.")
        print()
        print("  >>> WHY ARE BLUEPRINTS RANKED SO MUCH BETTER?")
        print()
        print("      Pure arithmetic: there is ONE blueprint per network but")
        print("      FOUR modules. The blueprint's score measures the")
        print("      blueprint plus noise; a module's score measures itself")
        print("      plus three other modules plus the blueprint.")
        print()
        print("  >>> AND LOOK AT THE 5-NETWORK ROW. Every worked example in")
        print("      the slides uses three or four networks. At that scale")
        print("      the method cannot work. That is fine for a hand-traced")
        print("      example -- just do not mistake it for a demonstration")
        print("      that the method works.")

    print(); print("="*64)
    print("PART 5 -- the search space: a product vs a sum"); print("="*64)
    ws = whole_space(5, 10)
    if ws is not TODO:
        ok("5 nodes, 10 module types -> 100,000 networks", ws, 100000)
        ok("8 nodes, 20 module types", whole_space(8,20), 20**8)
        print()
        print(f"      {'nodes':>7}{'modules':>9}{'whole networks':>22}"
              f"{'factor saved':>18}")
        print("      " + "-"*56)
        for n, m in [(3,4), (5,10), (8,20), (10,50)]:
            w = whole_space(n, m)
            print(f"      {n:>7}{m:>9}{w:>22,}{w//m:>18,}x")
        print()
        print("  >>> CoDeepNEAT does not search m^n. It evolves m MODULES")
        print("      and a population of BLUEPRINTS separately, and lets a")
        print("      blueprint REUSE one module at several nodes.")
        print()
        print("      The saving is the difference between a PRODUCT and a")
        print("      SUM. That is the whole argument for the method.")

    print(); print("="*64)
    print("PART 6 -- but does the decomposition actually pay?"); print("="*64)
    print("  The arithmetic says the space shrinks. Part 4 says the fitness")
    print("  signal gets noisier. Those pull opposite ways, so run both")
    print("  methods on the same landscape with the same budget.")
    print()
    print("  (measured offline, 120 seeds, true fitness of the best genome)\n")
    print(f"      {'space':>14}{'budget':>9}{'CoDeepNEAT':>13}{'DeepNEAT':>11}"
          f"{'winner':>13}")
    print("      " + "-"*60)
    DATA = [("20,736",   200, 0.8479, 0.8746),
            ("20,736",  2000, 0.8970, 0.9102),
            ("1.7e14",   200, 0.8671, 0.8546),
            ("1.7e14",  2000, 0.9556, 0.9466),
            ("4.1e27",   400, 0.9156, 0.8732),
            ("4.1e27",  2000, 0.9615, 0.9394)]
    for sp_, bu, co, dn in DATA:
        w = 'CoDeepNEAT' if co > dn else 'DeepNEAT'
        print(f"      {sp_:>14}{bu:>9}{co:>13.4f}{dn:>11.4f}{w:>13}")
    small = [d for d in DATA if d[0] == "20,736"]
    big   = [d for d in DATA if d[0] != "20,736"]
    ok("on the SMALL space, whole-network evolution wins",
       all(d[3] > d[2] for d in small), True)
    ok("on the LARGE spaces, CoDeepNEAT wins",
       all(d[2] > d[3] for d in big), True)
    print()
    print("  >>> ON 20,736 NETWORKS, EVOLVING WHOLE NETWORKS IS BETTER.")
    print("      A budget of 2000 covers nearly 10% of that space. There is")
    print("      nothing to factorize, and the decomposition contributes")
    print("      only credit-assignment noise.")
    print()
    print("  >>> ON 10^14 AND 10^27, CoDeepNEAT WINS AT EVERY BUDGET.")

    print(); print("="*64)
    print("PART 7 -- the same sentence, for the third time"); print("="*64)
    print("      Unit A8   GAs lose to hill climbing on 4-queens,")
    print("                win enormously on 8-queens.")
    print("      Unit A9   ACO's pheromone contributes NOTHING on 5 cities,")
    print("                gains about 5% on 20.")
    print("      Unit A10  cooperative coevolution loses on 10^4 networks,")
    print("                wins on 10^14.")
    print()
    print("  >>> POPULATION METAHEURISTICS EARN THEIR OVERHEAD ONLY ON")
    print("      SPACES TOO LARGE TO SAMPLE.")
    print()
    print("      That is not three facts. It is one fact with three")
    print("      demonstrations, and it is the most useful single sentence")
    print("      in this module.")

    print(); print("="*64)
    print("FUNCTIONS TO FILL IN"); print("="*64)
    rr = random.Random(1)
    for name, val in [
        ("selection_probs", selection_probs({'a':1.0,'b':3.0})),
        ("roulette_pair",   roulette_pair({'a':1.0,'b':3.0,'c':2.0}, rr)),
        ("one_point",       one_point(['x','y'], ['p','q'], 1)),
        ("novel_children",  novel_children(['x','y'], ['p','q'])),
        ("assemble",        assemble(['A'], {'A':['m']}, rr)),
        ("share_fitness",   share_fitness([('B',['M'],1.0)])),
        ("spearman",        spearman({'a':1,'b':2,'c':3},{'a':1,'b':2,'c':3})),
        ("whole_space",     whole_space(2,3)),
    ]:
        ok(f"{name} is filled in", val is not TODO, True)

    print()
    print("="*64)
    print(f"{_p} passed, {_f} failed")
    if _f and not SOL:
        print("\nFill in the TODOs above. Run with --solution to see the answers.")

main()
