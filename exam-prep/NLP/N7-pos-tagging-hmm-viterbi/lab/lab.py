#!/usr/bin/env python3
"""
NLP Unit N7 -- Guided Lab
POS Tagging, HMMs and the Viterbi Algorithm
================================================================

    python3 lab.py

No libraries. Pure Python. Runs instantly.

You build a complete HMM tagger: count both probability tables from a
corpus, score paths by hand, then implement Viterbi with back-pointers
and check it against brute force.

Experiment 4 reproduces the companion's worked example AND the
discrepancy in the slides' STOP column. Experiment 5 shows greedy
decoding getting a sentence wrong that Viterbi gets right.
"""
import math, itertools
from collections import defaultdict

LINE = "-" * 68

# =============================================================================
# PART 1 -- COUNTING THE TWO TABLES
# =============================================================================

def count_matrices(corpus, start="*", stop="STOP"):
    """corpus: list of (sentence, tagstring). Return (trans, emit, tagcount).

        trans[a][b] = C(a followed by b)
        emit[t][w]  = C(tag t emitting word w)
        tagcount[a] = C(a appearing as a PREDECESSOR)

    Walk each sentence once. Before the first word the previous tag is
    `start`. The STOP tag is a transition target but emits nothing, so do
    not add it to `emit`.
    """
    trans = defaultdict(lambda: defaultdict(int))
    emit = defaultdict(lambda: defaultdict(int))
    tagcount = defaultdict(int)
    # TODO
    raise NotImplementedError("implement count_matrices")

def p_trans(trans, tagcount, a, b):
    """P(b | a) = C(a,b) / C(a).  Return 0.0 if a was never a predecessor."""
    # TODO
    raise NotImplementedError("implement p_trans")

def p_emit(emit, t, w):
    """P(w | t) = C(t,w) / C(t)."""
    # TODO
    raise NotImplementedError("implement p_emit")

# =============================================================================
# PART 2 -- SCORING A PATH
# =============================================================================

def score_path(tags, obs, T, E, start="<S>"):
    """The product from the companion's HMM equation:

        prod_i  P(t_i | t_{i-1}) * P(w_i | t_i)

    T and E are plain nested dicts here (already probabilities, not counts).
    Walk the two lists together, multiplying transition then emission.
    """
    # TODO
    raise NotImplementedError("implement score_path")

# =============================================================================
# PART 3 -- VITERBI
# =============================================================================

def viterbi(obs, tags, T, E, start="<S>", stop=None):
    """Return (best_path, best_prob, V, BP).

        V[j][t]  = score of the best path ENDING in tag t at position j
        BP[j][t] = which tag at j-1 that best path came from

    Three stages, and the third is the one people forget:

      INITIALISE  V[0][t] = P(t|start) * P(obs[0]|t)
      FILL        V[j][t] = max over p of  V[j-1][p] * P(t|p) * P(obs[j]|t)
                  and store the argmax in BP[j][t]
      BACKTRACE   start at the best tag of the LAST column and follow BP
                  backwards, then reverse

    If `stop` is given, the last column is scored by V * P(stop|t) before
    choosing the winner. Experiment 4 shows why that matters.
    """
    n = len(obs)
    V = [dict() for _ in range(n)]
    BP = [dict() for _ in range(n)]
    # TODO
    raise NotImplementedError("implement viterbi")

def brute_force(obs, tags, T, E, start="<S>", stop=None):
    """Score EVERY possible tagging with score_path and keep the best.

    This is the algorithm Viterbi exists to avoid. It is here only so you
    can prove Viterbi gets the same answer on an example small enough for
    both to run.
    """
    # TODO
    raise NotImplementedError("implement brute_force")

def greedy(obs, tags, T, E, start="<S>"):
    """Decide each word on the spot and never revisit. Return (path, prob).

    At each word pick the tag maximising P(t|prev) * P(w|t), using the tag
    you just committed to as `prev`. No look-ahead, no second thoughts.
    """
    # TODO
    raise NotImplementedError("implement greedy")


# =============================================================================
#                                  DATA
# =============================================================================

CORPUS = [("the employees pass an exam .",      "DT NNS VB DT NN STOP"),
          ("the employees wait for the pass .", "DT NNS VB IN DT VB STOP"),
          ("employers fire employees .",        "NNS VB NNS STOP")]

# --- ice cream (Eisner) ---
ICE_T = {"<S>": {"H": .8, "C": .2},
         "H":   {"H": .7, "C": .3},
         "C":   {"H": .4, "C": .6}}
ICE_E = {"H": {"1": .2, "2": .4, "3": .4},
         "C": {"1": .5, "2": .4, "3": .1}}

# --- 'the doctor is in' (companion Section 'A full worked example') ---
DOC_TAGS = ["Noun", "Verb", "Det", "Prep", "Adv"]
DOC_T = {"<S>": {"Noun":.3,"Verb":.1,"Det":.3,"Prep":.2,"Adv":.1,"STOP":0},
         "Noun":{"Noun":.2,"Verb":.4,"Det":.01,"Prep":.3,"Adv":.04,"STOP":.05},
         "Verb":{"Noun":.3,"Verb":.05,"Det":.3,"Prep":.2,"Adv":.1,"STOP":.05},
         "Det": {"Noun":.9,"Verb":.01,"Det":.01,"Prep":.01,"Adv":.07,"STOP":0},
         "Prep":{"Noun":.4,"Verb":.05,"Det":.4,"Prep":.1,"Adv":.05,"STOP":0},
         "Adv": {"Noun":.1,"Verb":.5,"Det":.1,"Prep":.1,"Adv":.1,"STOP":.1}}
DOC_E = {"Noun":{"a":0,"cat":.5,"doctor":.4,"in":0,"is":.1,"the":0,"very":0},
         "Verb":{"a":0,"cat":0,"doctor":.1,"in":0,"is":.9,"the":0,"very":0},
         "Det": {"a":.3,"cat":0,"doctor":0,"in":0,"is":0,"the":.7,"very":0},
         "Prep":{"a":0,"cat":0,"doctor":0,"in":1.0,"is":0,"the":0,"very":0},
         "Adv": {"a":0,"cat":0,"doctor":0,"in":.1,"is":0,"the":0,"very":.9}}

# --- greedy's downfall: "the police man the barricade" ---
# 'man' is a VERB here. Locally it looks overwhelmingly like a noun.
GP_TAGS = ["Det", "Noun", "Verb", "Adv"]
GP_T = {"<S>": {"Det":.85,"Noun":.10,"Verb":.03,"Adv":.02},
        "Det": {"Det":.01,"Noun":.95,"Verb":.02,"Adv":.02},
        "Noun":{"Det":.10,"Noun":.55,"Verb":.33,"Adv":.02},
        "Verb":{"Det":.80,"Noun":.10,"Verb":.05,"Adv":.05},
        "Adv": {"Det":.40,"Noun":.20,"Verb":.35,"Adv":.05}}
GP_E = {"Det": {"the":1.0,"police":0,"man":0,"barricade":0},
        "Noun":{"the":0,"police":.55,"man":.80,"barricade":.45},
        "Verb":{"the":0,"police":.45,"man":.20,"barricade":0},
        "Adv": {"the":0,"police":0,"man":0,"barricade":0}}


# =============================================================================
#                              EXPERIMENTS
# =============================================================================

def experiment_1():
    print(LINE); print("EXPERIMENT 1  --  count the two tables"); print(LINE)
    print("  Corpus (3 sentences, hand-tagged):\n")
    for s, t in CORPUS:
        print(f"    {s}")
        print(f"      {t}")
    trans, emit, tc = count_matrices(CORPUS)
    print("\n  TRANSITION  P(second | first)   -- 'relations between tags and tags'\n")
    order = ["*", "DT", "NNS", "VB", "NN", "IN"]
    for a in order:
        if not tc[a]:
            continue
        cells = "   ".join(f"{b} {trans[a][b]}/{tc[a]}={p_trans(trans,tc,a,b):.2f}"
                           for b in sorted(trans[a]))
        print(f"    {a:<4} -> {cells}")
    print("\n  EMISSION  P(word | tag)        -- 'relations between words and tags'\n")
    for t in ["DT", "NNS", "VB", "NN", "IN"]:
        tot = sum(emit[t].values())
        cells = "   ".join(f"{w} {emit[t][w]}/{tot}={p_emit(emit,t,w):.2f}"
                           for w in sorted(emit[t]))
        print(f"    {t:<4} -> {cells}")
    print("\n  Check every row sums to 1:")
    bad = []
    for a in order:
        if tc[a]:
            s = sum(p_trans(trans, tc, a, b) for b in trans[a])
            if abs(s - 1) > 1e-9: bad.append(("trans", a, s))
    for t in emit:
        s = sum(p_emit(emit, t, w) for w in emit[t])
        if abs(s - 1) > 1e-9: bad.append(("emit", t, s))
    print(f"    {'all rows sum to 1.0' if not bad else 'PROBLEM: ' + str(bad)}")
    print("\n  That is the whole model. Two tables of counts, each divided by a")
    print("  row total. Nothing else is stored, and nothing else is learned.")


def experiment_2():
    print(); print(LINE)
    print("EXPERIMENT 2  --  score a path by hand (Eisner's ice cream)")
    print(LINE)
    print("  You are a climatologist in 2799. You cannot find Baltimore's")
    print("  weather for summer 2007, but you have Jason Eisner's diary and")
    print("  it records how many ice creams he ate each day.\n")
    print("    observed : 1 3 1        hidden : H / C  (hot / cold)\n")
    obs = ["1", "3", "1"]
    print("  Scoring the single path C H C, factor by factor:\n")
    steps = [("P(C|Start)", ICE_T["<S>"]["C"]), ("P(1|C)", ICE_E["C"]["1"]),
             ("P(H|C)",     ICE_T["C"]["H"]),   ("P(3|H)", ICE_E["H"]["3"]),
             ("P(C|H)",     ICE_T["H"]["C"]),   ("P(1|C)", ICE_E["C"]["1"])]
    run = 1.0
    for nm, v in steps:
        run *= v
        print(f"    x {nm:<12} = {v:<5}   running = {run:.6f}")
    mine = score_path(["C", "H", "C"], obs, ICE_T, ICE_E)
    print(f"\n    score_path gives {mine:.4f}   companion says 0.0024   "
          f"{'MATCH' if abs(mine-0.0024)<1e-9 else 'MISMATCH'}")
    print("\n  Note the alternation: transition, emission, transition, emission.")
    print("  That IS the HMM equation. Scoring a path is never harder than this.\n")
    print("  Now all eight paths:\n")
    rows = sorted(((score_path(list(c), obs, ICE_T, ICE_E), "".join(c))
                   for c in itertools.product("HC", repeat=3)), reverse=True)
    for p, c in rows:
        print(f"    {c}   {p:.6f}{'   <-- best' if (p, c) == rows[0] else ''}")
    print(f"\n  The winner is {rows[0][1]}, and the sum of all eight is "
          f"{sum(r[0] for r in rows):.4f}")
    print("  -- the probability of observing 1 3 1 at all, by any weather.")
    print("\n  Eight paths for three days with two states. For a 20-word")
    print("  sentence with 45 tags there are 45^20 ~ 10^33. THAT is the")
    print("  problem Viterbi exists to solve.")


def experiment_3():
    print(); print(LINE)
    print("EXPERIMENT 3  --  disambiguating the word 'race'"); print(LINE)
    print("    Secretariat/NNP is/VBZ expected/VBN to/TO  race/VB  tomorrow/NR")
    print("    People/NNS continue/VB to/TO inquire/VB the/DT  race/NN  for/IN ...\n")
    print("  Same word, two tags. The counts, from an NLTK-tagged corpus:\n")
    P = {"VB|TO": .83, "NN|TO": .00047, "race|VB": .00012,
         "race|NN": .00057, "NR|VB": .0027, "NR|NN": .0012}
    for k, v in P.items():
        print(f"    P({k}) = {v}")
    vb = P["VB|TO"] * P["NR|VB"] * P["race|VB"]
    nn = P["NN|TO"] * P["NR|NN"] * P["race|NN"]
    print(f"\n  verb reading : {P['VB|TO']} x {P['NR|VB']} x {P['race|VB']} = {vb:.2e}")
    print(f"  noun reading : {P['NN|TO']} x {P['NR|NN']} x {P['race|NN']} = {nn:.2e}")
    print(f"\n  The VERB wins, by a factor of {vb/nn:.0f}.")
    print("  companion says 2.7e-07 and 3.2e-10 -> "
          f"{'MATCH' if abs(vb-2.7e-7)<1e-8 and abs(nn-3.2e-10)<1e-11 else 'MISMATCH'}")
    print("\n  NOW THE INTERESTING PART. Ask where that decision came from.\n")
    print(f"    emission only : P(race|NN) = {P['race|NN']}  vs  "
          f"P(race|VB) = {P['race|VB']}")
    print(f"                    the NOUN is {P['race|NN']/P['race|VB']:.1f}x more likely "
          f"-- on the word alone, NOUN WINS")
    print(f"\n    transition    : P(VB|TO) = {P['VB|TO']}  vs  P(NN|TO) = {P['NN|TO']}")
    print(f"                    the VERB is {P['VB|TO']/P['NN|TO']:.0f}x more likely "
          f"after 'to'")
    print("\n  So the word evidence points at NOUN and is overruled by one tag")
    print("  of context. A classifier looking at 'race' on its own would get")
    print("  this wrong. That is the entire argument for sequence models,")
    print("  and it fits in two lines of arithmetic.")


def experiment_4():
    print(); print(LINE)
    print("EXPERIMENT 4  --  Viterbi on 'the doctor is in'"); print(LINE)
    obs = ["the", "doctor", "is", "in"]
    path, prob, V, BP = viterbi(obs, DOC_TAGS, DOC_T, DOC_E)
    print(f"  {'':<6}" + "".join(f"{w:>13}" for w in obs))
    for t in DOC_TAGS:
        cells = ""
        for j in range(len(obs)):
            v = V[j][t]
            cells += f"{('%.5g' % v) if v > 0 else '0':>13}"
        print(f"  {t:<6}{cells}")
    print("\n  Back-pointers (where each live cell came from):")
    for j in range(1, len(obs)):
        live = [(t, BP[j][t]) for t in DOC_TAGS if V[j][t] > 0]
        print(f"    column {j+1} ({obs[j]:<6}): " +
              ", ".join(f"{t} <- {p}" for t, p in live))
    print(f"\n  BACKTRACE : {' '.join(path)}")
    print(f"  probability: {prob:.7g}")
    tagged = " ".join(f"{w}/{t}" for w, t in zip(obs, path))
    print(f"  tagged     : {tagged}")
    bf, bfp = brute_force(obs, DOC_TAGS, DOC_T, DOC_E)
    print(f"\n  BRUTE FORCE over all {len(DOC_TAGS)**len(obs)} sequences: "
          f"{' '.join(bf)}  p={bfp:.7g}")
    print(f"  Viterbi agrees: {'YES' if bf == path else 'NO'}")
    print(f"\n  Count the work: Viterbi filled {len(DOC_TAGS)*len(obs)} cells;")
    print(f"  brute force scored {len(DOC_TAGS)**len(obs)} paths.")
    print("  At 20 words with 45 tags that gap is 900 against 10^33.")
    print("\n  " + "-"*62)
    print("  NOW THE STOP TRANSITION -- the discrepancy in the slides")
    print("  " + "-"*62)
    p2, pr2, _, _ = viterbi(obs, DOC_TAGS, DOC_T, DOC_E, stop="STOP")
    bf2, bfp2 = brute_force(obs, DOC_TAGS, DOC_T, DOC_E, stop="STOP")
    print(f"\n    without STOP : {' '.join(path)}   p={prob:.6g}")
    print(f"    with    STOP : {' '.join(p2)}   p={pr2:.6g}")
    print(f"    brute force  : {' '.join(bf2)}   p={bfp2:.6g}  "
          f"({'agrees' if bf2 == p2 else 'DISAGREES'})")
    print(f"\n    P(STOP|Prep) = {DOC_T['Prep']['STOP']}  <-- a hard zero")
    print(f"    P(STOP|Adv)  = {DOC_T['Adv']['STOP']}")
    print("\n  Requiring a STOP transition CHANGES THE ANSWER, because the")
    print("  Prep path cannot reach STOP at all. The slides print .005443 in")
    print("  the STOP column -- but that number is V(Prep,'in'), and Prep has")
    print("  no route to STOP. The intended answer is the no-STOP one.")
    print("\n  IN AN EXAM: state your assumption in one line -- 'argmax over the")
    print("  final column, no STOP transition' -- and you are safe either way.")
    print("  And remember a ZERO in a transition matrix is a PROHIBITION,")
    print("  not a small number.")


def experiment_5():
    print(); print(LINE)
    print("EXPERIMENT 5  --  greedy decoding gets it wrong"); print(LINE)
    obs = ["the", "police", "man", "the", "barricade"]
    print(f"  Sentence: {' '.join(obs)}\n")
    print("  This is a garden-path sentence. 'man' is a VERB -- the police")
    print("  are manning the barricade. Read it again if it felt wrong the")
    print("  first time; almost everyone parses it as a noun at first.\n")
    g, gp = greedy(obs, GP_TAGS, GP_T, GP_E)
    v, vp, _, _ = viterbi(obs, GP_TAGS, GP_T, GP_E)
    b, bp = brute_force(obs, GP_TAGS, GP_T, GP_E)
    print(f"    greedy  : {' '.join(g)}")
    print(f"              p = {gp:.8g}")
    print(f"    viterbi : {' '.join(v)}")
    print(f"              p = {vp:.8g}")
    print(f"    brute   : {' '.join(b)}   (viterbi "
          f"{'agrees' if b == v else 'DISAGREES'})")
    print(f"\n    they differ: {g != v}    "
          f"viterbi is {vp/gp:.2f}x more probable")
    right = sum(1 for a, c in zip(g, v) if a == c)
    print(f"    greedy got {right} of {len(v)} tags right -- it missed only "
          f"'{obs[[a==c for a,c in zip(g,v)].index(False)]}'")
    print("\n  WHY GREEDY FELL FOR IT. At 'man', having just committed to Noun:\n")
    for t in GP_TAGS:
        a, b_ = GP_T["Noun"][t], GP_E[t]["man"]
        mark = "  <-- greedy takes this" if t == g[2] else ""
        print(f"    {t:<5} P({t}|Noun)={a:<5} x P(man|{t})={b_:<5} = {a*b_:.4f}{mark}")
    print(f"\n    Noun looks {(.55*.80)/(.33*.20):.1f}x better than Verb, locally.")
    print("    So greedy takes Noun, and can never take it back.\n")
    print("  WHAT IT COULD NOT SEE. The next word is 'the', which only Det")
    print("  emits -- and look at how each choice reaches a Det:\n")
    print(f"    from Noun : P(Det|Noun) = {GP_T['Noun']['Det']}")
    print(f"    from Verb : P(Det|Verb) = {GP_T['Verb']['Det']}   "
          f"<-- {GP_T['Verb']['Det']/GP_T['Noun']['Det']:.0f}x better")
    print("\n  Taking Verb costs you a factor of 6.7 now and repays 8 at the")
    print("  very next word. Greedy cannot make that trade, because when it")
    print("  chooses it has not seen the word that justifies the choice.")
    print("\n  Note the margin is only 1.2x, and greedy still got 4 of 5 tags.")
    print("  That matches what the slides say exactly: greedy 'occasionally")
    print("  has sufficient accuracy to be useful', but 'in general the hard")
    print("  decision causes too great a drop in performance'.")


def self_check():
    print(); print(LINE); print("SELF-CHECK"); print(LINE)
    ok = []
    def chk(name, got, want, tol=1e-9):
        good = (abs(got-want) < tol) if isinstance(want, float) else (got == want)
        ok.append(good)
        print(f"  [{'PASS' if good else 'FAIL'}]  {name}")
        if not good:
            print(f"          got {got!r}, want {want!r}")

    trans, emit, tc = count_matrices(CORPUS)
    chk("C(* then DT) = 2", trans["*"]["DT"], 2)
    chk("P(DT|*) = 2/3", p_trans(trans, tc, "*", "DT"), 2/3)
    chk("P(VB|NNS) = 3/4", p_trans(trans, tc, "NNS", "VB"), 3/4)
    chk("P(STOP|NN) = 1", p_trans(trans, tc, "NN", "STOP"), 1.0)
    chk("P(the|DT) = 3/4", p_emit(emit, "DT", "the"), 3/4)
    chk("P(pass|VB) = 2/4", p_emit(emit, "VB", "pass"), 1/2)
    chk("transition rows sum to 1",
        all(abs(sum(p_trans(trans,tc,a,b) for b in trans[a])-1) < 1e-9
            for a in trans if tc[a]), True)

    chk("score_path reproduces the ice-cream 0.0024",
        score_path(["C","H","C"], ["1","3","1"], ICE_T, ICE_E), 0.0024)

    obs = ["the", "doctor", "is", "in"]
    path, prob, V, BP = viterbi(obs, DOC_TAGS, DOC_T, DOC_E)
    chk("V(Det,the) = 0.21", V[0]["Det"], 0.21)
    chk("V(Noun,doctor) = 0.0756", V[1]["Noun"], 0.0756)
    chk("V(Verb,is) = 0.027216", V[2]["Verb"], 0.027216)
    chk("V(Prep,in) = 0.0054432", V[3]["Prep"], 0.0054432)
    chk("back-pointer: Verb at 'is' came from Noun", BP[2]["Verb"], "Noun")
    chk("backtrace is Det Noun Verb Prep", path, ["Det","Noun","Verb","Prep"])
    bf, bfp = brute_force(obs, DOC_TAGS, DOC_T, DOC_E)
    chk("Viterbi == brute force", path, bf)
    chk("...and the same probability", prob, bfp)
    p2, _, _, _ = viterbi(obs, DOC_TAGS, DOC_T, DOC_E, stop="STOP")
    chk("requiring STOP changes the answer", p2 == path, False)

    go = ["the","police","man","the","barricade"]
    g, gp = greedy(go, GP_TAGS, GP_T, GP_E)
    v, vp, _, _ = viterbi(go, GP_TAGS, GP_T, GP_E)
    chk("greedy and Viterbi disagree here", g == v, False)
    chk("greedy mis-tags 'man' as Noun", g[2], "Noun")
    chk("Viterbi tags 'man' as Verb", v[2], "Verb")
    chk("Viterbi's path is more probable", vp > gp, True)

    n = sum(ok)
    print(f"\n  {n} / {len(ok)} passed.")
    if n == len(ok):
        print("  You built an HMM tagger, and it beats greedy decoding.")
    return n == len(ok)


if __name__ == "__main__":
    print("=" * 68)
    print("  NLP N7 -- POS Tagging, HMMs and Viterbi")
    print("=" * 68)
    experiment_1()
    experiment_2()
    experiment_3()
    experiment_4()
    experiment_5()
    print()
    self_check()
