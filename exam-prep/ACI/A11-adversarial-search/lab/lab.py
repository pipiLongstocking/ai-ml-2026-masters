"""
ACI A11 -- Adversarial Search and Minimax
==========================================

Fill in the functions marked TODO, then run:

    python3 lab.py                 # check your work
    python3 lab.py --solution      # see the answers

Six parts:
  1. backing up one level
  2. full minimax on the slides' tree
  3. reconstructing a tree whose layout was lost
  4. the mistake everyone makes
  5. the castle battle, solved
  6. how much does the answer depend on your weights?
"""
import sys, itertools, collections
SOL = '--solution' in sys.argv
_p, _f = 0, 0

def ok(label, got, want, tol=None):
    global _p, _f
    if tol is not None and isinstance(got,(int,float)) and isinstance(want,(int,float)):
        good = abs(got-want) <= tol
    else:
        good = got == want
    if good: _p += 1; print(f"    PASS  {label}")
    else: _f += 1; print(f"    FAIL  {label}: got {got!r}, expected {want!r}")

TODO = "TODO"

# =====================================================================
# PART 1 -- backing up one level
# =====================================================================
def backup(values, player):
    """Back up one level of a binary game tree.

    values: a list of an EVEN number of child values, in order.
    player: 'MAX' or 'MIN'.

    Pair them up (0,1), (2,3), ... and return one value per pair:
    the MAXIMUM of the pair if player is 'MAX', the MINIMUM if 'MIN'.
    """
    if SOL:
        op = max if player == 'MAX' else min
        return [op(values[i], values[i+1]) for i in range(0, len(values), 2)]
    return TODO                                              # TODO

# =====================================================================
# PART 2 -- full minimax
# =====================================================================
def minimax(leaves, levels):
    """Back up a full binary game tree.

    leaves: the leaf values, left to right (a power of 2 of them).
    levels: the players of the internal levels, from the level JUST
            ABOVE THE LEAVES up to the root. So for a root-MAX tree of
            depth 3 you would pass ['MAX', 'MIN', 'MAX'].

    Apply backup() once per level and return the root's single value.
    """
    if SOL:
        v = list(leaves)
        for p in levels:
            v = backup(v, p)
        return v[0]
    return TODO                                              # TODO

def best_move(leaves, levels):
    """Return the index (0 or 1) of the root's best child.

    The root is levels[-1]. Back the leaves up to the root's CHILDREN
    (that is, apply all levels except the last), then return the index
    of the child the root would pick.
    """
    if SOL:
        v = list(leaves)
        for p in levels[:-1]:
            v = backup(v, p)
        root = levels[-1]
        return (max if root == 'MAX' else min)(range(len(v)), key=lambda i: v[i])
    return TODO                                              # TODO

# =====================================================================
# PART 3 -- the evaluation function
# =====================================================================
def evaluate(features, weights):
    """Weighted sum: sum of weights[i] * features[i]."""
    if SOL:
        return sum(w*f for w, f in zip(weights, features))
    return TODO                                              # TODO

def solve_castle(leaf_features, weights):
    """Solve the 2-ply castle tree.

    leaf_features: dict leaf-name -> 4-tuple of feature values.
      Leaves are named L1,L2 (under Attack Left Gate), M1,M2 (Main),
      R1,R2 (Right).

    Return (evals, backed_up, root_value, best_moves) where
      evals      : dict leaf name -> evaluation
      backed_up  : dict move name ('Left','Main','Right') -> MIN of its
                   two leaves
      root_value : MAX over backed_up
      best_moves : SORTED LIST of every move achieving root_value
                   (there may be more than one!)
    """
    if SOL:
        ev = {k: evaluate(f, weights) for k, f in leaf_features.items()}
        pairs = [('Left','L1','L2'), ('Main','M1','M2'), ('Right','R1','R2')]
        bu = {n: min(ev[a], ev[b]) for n, a, b in pairs}
        root = max(bu.values())
        best = sorted(n for n in bu if bu[n] == root)
        return ev, bu, root, best
    return TODO                                              # TODO

# =====================================================================
def main():
    print(__doc__)

    print("="*66); print("PART 1 -- backing up one level"); print("="*66)
    b = backup([-1, 8, -3, -1, 2, 1, -3, 4], 'MAX')
    if b is not TODO:
        print(f"  leaves      [-1, 8, -3, -1, 2, 1, -3, 4]")
        print(f"  MAX backup  {b}")
        print(f"  MIN backup  {backup([-1,8,-3,-1,2,1,-3,4],'MIN')}\n")
        ok("MAX takes the larger of each pair", b, [8, -1, 2, 4])
        ok("MIN takes the smaller of each pair",
           backup([-1,8,-3,-1,2,1,-3,4],'MIN'), [-1, -3, 1, -3])
        ok("backup halves the number of values", len(b), 4)
    else:
        ok("backup is filled in", False, True)

    print(); print("="*66)
    print("PART 2 -- the slides' three-level tree"); print("="*66)
    LEAVES = [-1, 8, -3, -1, 2, 1, -3, 4]
    LEVELS = ['MAX', 'MIN', 'MAX']      # bottom-up: MAX, MIN, root MAX
    r = minimax(LEAVES, LEVELS)
    if r is not TODO:
        v = list(LEAVES)
        print(f"  leaves              {v}")
        for p in LEVELS:
            v = backup(v, p)
            print(f"  after {p:3s} backup    {v}")
        print()
        ok("bottom MAX layer matches the slide",
           backup(LEAVES, 'MAX'), [8, -1, 2, 4])
        ok("MIN layer matches the slide",
           backup(backup(LEAVES,'MAX'), 'MIN'), [-1, 2])
        ok("the root's minimax value matches the slide", r, 2)
        bm = best_move(LEAVES, LEVELS)
        if bm is not TODO:
            ok("MAX plays the RIGHT branch", bm, 1)
        print()
        print(f"  >>> THE BEST LEAF IN THE TREE IS {max(LEAVES)}.")
        print(f"      THE MINIMAX VALUE IS {r}.")
        print()
        print(f"      MAX never reaches the {max(LEAVES)}: it sits in the LEFT")
        print(f"      subtree, whose value is "
              f"{backup(backup(LEAVES,'MAX'),'MIN')[0]}, because MIN moves in")
        print(f"      between and steers away from it.")
        print()
        print(f"      So MAX goes RIGHT, into a subtree whose best leaf is")
        print(f"      only 4, in exchange for a guaranteed {r}.")
        print()
        print(f"      A gap of {max(LEAVES)-r} between the best leaf and what you")
        print(f"      can actually get is NOT a flaw in minimax. It is the")
        print(f"      price of playing someone who is trying to beat you.")

    print(); print("="*66)
    print("PART 3 -- reconstructing a tree whose layout was lost")
    print("="*66)
    L16 = [8,7,3,15,9,8,-10,5,1,4,8,9,9,9,12,-3]
    SHOWN = [8,7,8,8,9,8,7,7,3,8,-10,1,8,9,-3]
    print("  The slide shows 16 leaves and 15 backed-up numbers, but the")
    print("  extraction lost their positions:\n")
    print(f"      leaves  {L16}")
    print(f"      shown   {SHOWN}\n")
    print("  15 = 8 + 4 + 2 + 1, so: root + 3 internal levels. The root")
    print("  is a square (MAX). Try all 8 assignments of the three levels")
    print("  below it and compare the MULTISET of backed-up values.\n")
    if backup([1,2],'MAX') is not TODO:
        target = collections.Counter(SHOWN)
        fits = []
        print(f"      {'levels (root downward)':>28}{'root':>7}{'matches':>10}")
        print("      " + "-"*45)
        for combo in itertools.product(['MAX','MIN'], repeat=3):
            v = list(L16); allv = []
            for lab in reversed(combo):
                v = backup(v, lab); allv += v
            root = max(v)
            allv = allv + [root]
            m = (collections.Counter(allv) == target)
            if m: fits.append((combo, root))
            print(f"      {'MAX -> ' + ' -> '.join(combo):>28}{root:>7}"
                  f"{str(m):>10}")
        print()
        ok("exactly one level assignment fits", len(fits), 1)
        if len(fits) == 1:
            combo, root = fits[0]
            ok("the levels alternate", combo, ('MIN','MAX','MIN'))
            ok("the root's minimax value is 8", root, 8)
            print()
            print(f"  >>> THE TREE IS MAX -> {' -> '.join(combo)} -> leaves,")
            print(f"      and its minimax value is {root}.")
            print()
            v = list(L16)
            print(f"      leaves            {v}")
            for lab in reversed(combo):
                v = backup(v, lab)
                print(f"      after {lab:3s} backup  {v}")
            print(f"      root (MAX)        {max(v)}")
            print()
            print(f"      best leaf {max(L16)}, minimax value {root}: "
                  f"{max(L16)-root} points surrendered.")
            print()
            print("  >>> WORTH KNOWING HOW TO DO THIS. Alternating levels is")
            print("      the usual convention but it is not forced by the")
            print("      notation, and a diagram that lost its layout can")
            print("      still be pinned down from the numbers alone.")

    print(); print("="*66)
    print("PART 4 -- the mistake everyone makes"); print("="*66)
    SMALL = [3, 5, -2, 4]
    if backup([1,2],'MAX') is not TODO:
        mins = backup(SMALL, 'MIN')
        root = max(mins)
        print(f"  leaves        {SMALL}")
        print(f"  MIN layer     {mins}      min(+3,+5)=+3, min(-2,+4)=-2")
        print(f"  root (MAX)    {root}            max(+3,-2)=+3\n")
        ok("left MIN node is +3", mins[0], 3)
        ok("right MIN node is -2", mins[1], -2)
        ok("the root is +3", root, 3)
        ok("the best leaf (+5) is NOT the root value",
           max(SMALL) != root, True)
        print()
        print("  THE SLIDE'S WARNING:")
        print('      "A common mistake is to say MAX should choose the')
        print('       branch that contains +5."')
        print()
        print("  >>> MAX CANNOT CHOOSE +5. After MAX picks the left branch,")
        print("      MIN moves -- and MIN picks +3. That is exactly why the")
        print("      left branch is WORTH +3.")
        print()
        print("      THE VALUE OF A BRANCH IS WHAT YOU GET AFTER THE")
        print("      OPPONENT REPLIES, not the best thing in it.")
        print()
        print("  NOW NOTICE SOMETHING UNCOMFORTABLE ABOUT THIS EXAMPLE:")
        greedy = 0 if max(SMALL[:2]) > max(SMALL[2:]) else 1
        proper = 0 if mins[0] >= mins[1] else 1
        print(f"      chasing the biggest leaf picks branch {greedy}")
        print(f"      minimax picks branch                  {proper}")
        ok("here the WRONG reasoning gives the RIGHT answer",
           greedy == proper, True)
        print()
        print("      The reasoning is wrong while the answer is right, so")
        print("      nothing corrects it. On the Part 2 tree the same")
        print("      reasoning would have sent MAX into the subtree with")
        print("      the 8 and cost it 3 points.")

    print(); print("="*66)
    print("PART 5 -- the castle battle, which the slides never solve")
    print("="*66)
    LEAF = {'L1':(2,3,2,0), 'L2':(1,4,0,1), 'M1':(3,2,3,0),
            'M2':(1,3,1,2), 'R1':(2,2,2,1), 'R2':(0,5,0,1)}
    W = (2, 3, 2, 4)
    print("  Eval = 2*SoldierAdv + 3*GateDamage + 2*MAXSafety")
    print("                                      + 4*SupplyControl\n")
    res = solve_castle(LEAF, W)
    if res is not TODO:
        ev, bu, root, best = res
        print(f"  {'leaf':>5}{'sold':>6}{'gate':>6}{'safe':>6}{'supp':>6}"
              f"{'working':>28}{'eval':>7}")
        print("  " + "-"*64)
        for k in ('L1','L2','M1','M2','R1','R2'):
            s,g,sa,su = LEAF[k]
            print(f"  {k:>5}{s:>6}{g:>6}{sa:>6}{su:>6}"
                  f"{f'2({s})+3({g})+2({sa})+4({su})':>28}{ev[k]:>7}")
        print()
        ok("L1 evaluates to 17", ev['L1'], 17)
        ok("M2 is the biggest leaf at 21", ev['M2'], 21)
        ok("M2 is the biggest leaf", max(ev, key=lambda k: ev[k]), 'M2')
        print()
        print("  MIN replies (MIN takes the SMALLER, being MAX's opponent):\n")
        for n, a, b in [('Left','L1','L2'),('Main','M1','M2'),
                        ('Right','R1','R2')]:
            which = a if ev[a] <= ev[b] else b
            print(f"      Attack {n+' Gate':<12} min({ev[a]}, {ev[b]}) = "
                  f"{bu[n]:>3}   (MIN plays {which})")
        print()
        ok("Attack Left Gate backs up to 17", bu['Left'], 17)
        ok("Attack Main Gate backs up to 18", bu['Main'], 18)
        ok("Attack Right Gate backs up to 18", bu['Right'], 18)
        print()
        print(f"  ROOT (MAX) = max(17, 18, 18) = {root}")
        print()
        ok("the minimax value is 18", root, 18)
        ok("the root is a TIE between two moves", best, ['Main','Right'])
        print("  >>> READ THAT ROOT AGAIN: IT IS A TIE.")
        print()
        print("      Attack Main Gate and Attack Right Gate BOTH guarantee")
        print("      18. MINIMAX RETURNS A VALUE, NOT NECESSARILY A UNIQUE")
        print("      MOVE. Any tie-break rule is outside the algorithm.")
        print()
        print("      If an exam asks for 'the best move' here, the complete")
        print("      answer names the value AND both moves.")
        print()
        print("  AND NOTICE THE TRAP THAT DOES *NOT* FIRE HERE:")
        print()
        print("      the biggest leaf is M2 at 21, and it sits under Attack")
        print("      Main Gate -- which IS one of the optimal moves. So a")
        print("      student chasing the 21 gets the right answer by the")
        print("      wrong route, exactly as in Part 4.")
        print()
        bump = dict(LEAF); bump['M2'] = (1, 3, 1, 5)
        ev2, bu2, root2, best2 = solve_castle(bump, W)
        print(f"      Test it: raise M2's supply control from 2 to 5, so M2")
        print(f"      jumps from {ev['M2']} to {ev2['M2']}.")
        print(f"      Attack Main Gate is still worth {bu2['Main']}.")
        ok("inflating the unreachable leaf changes nothing",
           bu2['Main'], bu['Main'])
        print()
        print("      A LEAF THAT MIN WILL NEVER LET YOU REACH CANNOT AFFECT")
        print("      THE VALUE OF THE BRANCH, HOWEVER LARGE YOU MAKE IT.")

    print(); print("="*66)
    print("PART 6 -- how much does the answer depend on your weights?")
    print("="*66)
    if res is not TODO:
        print("  The exercise hands you (2,3,2,4) as if it came from nature.")
        print("  Somebody designed it -- and 'design a static evaluation")
        print("  function' is literally the task. So does the answer")
        print("  survive a different design?\n")
        print("  FIRST, DELETE ONE FEATURE AT A TIME:\n")
        print(f"      {'weight removed':>18}{'best move(s)':>24}{'value':>8}")
        print("      " + "-"*50)
        base = None
        flips = 0
        for i, name in enumerate(['none (as given)', 'soldier advantage',
                                  'gate damage', 'MAX safety',
                                  'supply control']):
            w = list(W)
            if i > 0: w[i-1] = 0
            _, _, rt, bm2 = solve_castle(LEAF, tuple(w))
            if i == 0: base = bm2
            elif set(bm2) != set(base): flips += 1
            tag = '' if (i == 0 or set(bm2) == set(base)) else '  <-- CHANGES IT'
            print(f"      {name:>18}{'/'.join(bm2):>24}{rt:>8}{tag}")
        print()
        ok("deleting a single feature can change the answer", flips >= 1, True)
        ok("most single deletions change the answer", flips >= 3, True)
        print()
        print("  NOW ALL 5^4 = 625 INTEGER WEIGHTINGS, EACH WEIGHT 1..5:\n")
        cnt = collections.Counter(); tot = 0; notmain = 0
        for w in itertools.product(range(1,6), repeat=4):
            _, _, _, bm3 = solve_castle(LEAF, w)
            tot += 1
            for x in bm3: cnt[x] += 1/len(bm3)
            if 'Main' not in bm3: notmain += 1
        for n, c in cnt.most_common():
            print(f"      Attack {n+' Gate':<12} best in {100*c/tot:5.1f}% "
                  f"of the 625")
        print()
        print(f"      the slides' answer is NOT optimal in "
              f"{100*notmain/tot:.1f}% of them")
        print()
        ok("Main Gate is usually but not always best",
           0.5 < cnt['Main']/tot < 0.95, True)
        ok("the answer is genuinely weight-dependent",
           notmain/tot > 0.10, True)
        print()
        print("  >>> THIS IS THE REAL LESSON OF A STATIC EVALUATION")
        print("      FUNCTION, and the slides leave the opposite impression")
        print("      by presenting one set of weights as settled.")
        print()
        print("      A depth-limited minimax answer is only as good as the")
        print("      numbers you invented for the leaves. The BACKUP is")
        print("      exact -- the arithmetic is never in doubt -- but it is")
        print("      exact about ESTIMATES. Change the estimates and the")
        print("      move changes.")
        print()
        print("      So the useful question when you design an evaluation")
        print("      function is not 'is this a good function?' but")
        print("      'WOULD MY ANSWER CHANGE IF I HAD WEIGHTED THESE")
        print("      FEATURES DIFFERENTLY?' If it would, say so. That is a")
        print("      stronger answer than a confident single number.")

    print(); print("="*66); print("FUNCTIONS TO FILL IN"); print("="*66)
    for name, val in [("backup",      backup([1,2],'MAX')),
                      ("minimax",     minimax([1,2],['MAX'])),
                      ("best_move",   best_move([1,2],['MAX'])),
                      ("evaluate",    evaluate((1,1,1,1),(1,1,1,1))),
                      ("solve_castle",solve_castle(
                          {'L1':(1,1,1,1),'L2':(1,1,1,1),'M1':(1,1,1,1),
                           'M2':(1,1,1,1),'R1':(1,1,1,1),'R2':(1,1,1,1)},
                          (1,1,1,1)))]:
        ok(f"{name} is filled in", val is not TODO, True)

    print()
    print("="*66)
    print(f"{_p} passed, {_f} failed")
    if _f and not SOL:
        print("\nFill in the TODOs above. Run with --solution to see the answers.")

main()
