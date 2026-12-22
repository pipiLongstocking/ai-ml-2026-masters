"""
ML L09 -- Evaluating Classifiers: Confusion Matrix, ROC and Imbalance
Guided lab -- SOLUTION.  Compare against your own lab.py.

You will build the confusion matrix and every metric from it, then use them to
reproduce the three results this unit rests on:

  * a 99%-accurate model that catches nothing;
  * the deck's T1/T2/T3 comparison, where the winner CHANGES with class skew;
  * that TPR and FPR do not move with skew at all -- which is why ROC exists.

This is the worked solution; the three functions are filled in.
Run with:   python3 lab.py
"""

# ---------------------------------------------------------------------------
# SOLUTION 1 -- the confusion matrix.
#
# Given two equal-length lists of 0/1 (1 = the positive class, the rare and
# interesting one), count the four cells and return them as (tp, fn, fp, tn).
#
#   tp: actual 1, predicted 1          fn: actual 1, predicted 0
#   fp: actual 0, predicted 1          tn: actual 0, predicted 0
#
# zip(actual, predicted) gives you the pairs.
# ---------------------------------------------------------------------------
def confusion(actual, predicted):
    tp = fn = fp = tn = 0
    for a, p in zip(actual, predicted):
        if a == 1 and p == 1: tp += 1
        elif a == 1 and p == 0: fn += 1
        elif a == 0 and p == 1: fp += 1
        else: tn += 1
    return tp, fn, fp, tn


# ---------------------------------------------------------------------------
# SOLUTION 2 -- precision and recall.
#
#   precision = tp / (tp + fp)     of the ones you FLAGGED, how many were real?
#   recall    = tp / (tp + fn)     of the ones that WERE real, how many caught?
#
# Both denominators can be zero (a model that flags nothing has no precision).
# Return 0.0 in that case rather than crashing -- and notice, when you do, that
# you are papering over something genuinely undefined.
# ---------------------------------------------------------------------------
def precision_recall(tp, fn, fp, tn):
    precision = tp / (tp + fp) if (tp + fp) else 0.0
    recall    = tp / (tp + fn) if (tp + fn) else 0.0
    return precision, recall


# ---------------------------------------------------------------------------
# SOLUTION 3 -- the ROC curve.
#
# Given scores (higher = more likely positive) and the true 0/1 labels, return
# a list of (fpr, tpr) points, one per distinct threshold, plus (0,0) and (1,1).
#
#   for each distinct score t, predict 1 when score >= t
#   tpr = tp / total_positives        fpr = fp / total_negatives
#
# Sweep the thresholds in DECREASING order so the curve runs left to right.
# ---------------------------------------------------------------------------
def roc_points(scores, labels):
    P = sum(labels)
    N = len(labels) - P
    points = [(0.0, 0.0)]
    for t in sorted(set(scores), reverse=True):
        tp = sum(1 for s, l in zip(scores, labels) if s >= t and l == 1)
        fp = sum(1 for s, l in zip(scores, labels) if s >= t and l == 0)
        points.append((fp / N if N else 0.0, tp / P if P else 0.0))
    points.append((1.0, 1.0))
    return points


# ===========================================================================
# Everything below is written for you.
# ===========================================================================

def f1(p, r):
    return 2 * p * r / (p + r) if (p + r) else 0.0

def accuracy(tp, fn, fp, tn):
    n = tp + fn + fp + tn
    return (tp + tn) / n if n else 0.0

def fpr_of(tp, fn, fp, tn):
    return fp / (fp + tn) if (fp + tn) else 0.0

def auc_of(points):
    pts = sorted(set(points))
    return sum((pts[i+1][0] - pts[i][0]) * (pts[i+1][1] + pts[i][1]) / 2
               for i in range(len(pts) - 1))

def expand(tp, fn, fp, tn):
    """Turn four counts back into actual/predicted lists, so TODO 1 is exercised."""
    actual    = [1]*tp + [1]*fn + [0]*fp + [0]*tn
    predicted = [1]*tp + [0]*fn + [1]*fp + [0]*tn
    return actual, predicted

def report(name, tp, fn, fp, tn):
    a, p_ = expand(tp, fn, fp, tn)
    c = confusion(a, p_)
    assert c == (tp, fn, fp, tn), f"confusion() disagrees: {c} vs {(tp,fn,fp,tn)}"
    prec, rec = precision_recall(*c)
    return dict(name=name, acc=accuracy(*c), prec=prec, rec=rec,
                f1=f1(prec, rec), tpr=rec, fpr=fpr_of(*c))

def rule(s):
    print("\n" + "=" * 74); print(s); print("=" * 74)


# -- step 1 -----------------------------------------------------------------
rule("STEP 1  --  the 99% model that catches nothing")
A = report("predict HIGH for everybody", 0, 10, 0, 990)
B = report("the deck's other model",     10, 0, 500, 490)
print(f"  {'model':30s} {'acc':>8s} {'prec':>8s} {'recall':>8s} {'F1':>8s}")
for m in (A, B):
    print(f"  {m['name']:30s} {m['acc']:8.4f} {m['prec']:8.4f} "
          f"{m['rec']:8.4f} {m['f1']:8.4f}")
print(f"\n  Model A has {A['acc']/B['acc']:.1f}x the accuracy of Model B and")
print(f"  catches {A['rec']:.0%} of the ten cases you actually care about.")
print("  Model B catches all ten, at the cost of 500 false alarms.")
print("\n  Note Model A's precision is really UNDEFINED (0/0), not 0. It")
print("  flagged nothing, so 'of the ones you flagged...' has no denominator.")
print("  Your TODO 2 guard returned 0.0 and hid that. Libraries do the same,")
print("  usually with a warning worth reading.")

print("\n  Why F1 and not the average of precision and recall?")
for m in (A, B):
    mean = (m['prec'] + m['rec']) / 2
    print(f"    {m['name']:30s}  ordinary mean {mean:.4f}   F1 {m['f1']:.4f}")
print("  The harmonic mean is dragged towards the SMALLER number, so you")
print("  cannot buy a good score by being excellent at one and awful at the")
print("  other. The ordinary mean calls Model B a coin flip; F1 does not.")


# -- step 2 -----------------------------------------------------------------
rule("STEP 2  --  the deck's T1/T2/T3, at three class skews")
S = {'low':    {'T1': (50, 50, 1, 99),    'T2': (99, 1, 10, 90),    'T3': (99, 1, 1, 99)},
     'medium': {'T1': (50, 50, 10, 990),  'T2': (99, 1, 100, 900),  'T3': (99, 1, 10, 990)},
     'high':   {'T1': (50, 50, 100, 9900),'T2': (99, 1, 1000, 9000),'T3': (99, 1, 100, 9900)}}
res = {}
for skew in ('low', 'medium', 'high'):
    print(f"\n  {skew.upper()} SKEW")
    print(f"    {'':4s} {'acc':>8s} {'prec':>8s} {'F1':>8s}   {'(TPR, FPR)':>16s}")
    for t in ('T1', 'T2', 'T3'):
        m = report(t, *S[skew][t]); res[(skew, t)] = m
        print(f"    {t:4s} {m['acc']:8.4f} {m['prec']:8.4f} {m['f1']:8.4f}   "
              f"({m['tpr']:.2f}, {m['fpr']:.3f})")
    winner_acc = max(('T1','T2','T3'), key=lambda t: res[(skew,t)]['acc'])
    winner_f1  = max(('T1','T2','T3'), key=lambda t: res[(skew,t)]['f1'])
    print(f"    best by accuracy: {winner_acc}     best by F1: {winner_f1}")

print("\n  T3 dominates: it has T2's recall AND T1's false alarm rate, so no")
print("  metric could prefer another. The interesting fight is T1 vs T2:\n")
print(f"    {'skew':8s} {'accuracy prefers':>18s} {'F1 prefers':>14s}")
for skew in ('low', 'medium', 'high'):
    a = 'T1' if res[(skew,'T1')]['acc'] > res[(skew,'T2')]['acc'] else 'T2'
    f = 'T1' if res[(skew,'T1')]['f1']  > res[(skew,'T2')]['f1']  else 'T2'
    print(f"    {skew:8s} {a:>18s} {f:>14s}")
print("\n  The verdict REVERSES, and neither classifier was retrained. Only")
print("  the number of negatives in the test set changed.")


# -- step 3 -----------------------------------------------------------------
rule("STEP 3  --  what did NOT change")
print("  For each classifier, (TPR, FPR) at all three skews:\n")
for t in ('T1', 'T2', 'T3'):
    vals = [(res[(s,t)]['tpr'], res[(s,t)]['fpr']) for s in ('low','medium','high')]
    same = all(abs(vals[0][0]-v[0]) < 1e-12 and abs(vals[0][1]-v[1]) < 1e-12
               for v in vals)
    print(f"    {t}: " + "  ".join(f"({a:.3f}, {b:.3f})" for a, b in vals)
          + f"   identical: {same}")
    assert same, "TPR/FPR should be invariant to skew"
print("\n  And precision over the same three skews:\n")
for t in ('T1', 'T2', 'T3'):
    ps = [res[(s,t)]['prec'] for s in ('low','medium','high')]
    print(f"    {t}: " + "  ".join(f"{p:.4f}" for p in ps)
          + f"   spread {max(ps)-min(ps):.4f}")
print("\n  TPR = TP/(TP+FN): both counts come from the POSITIVE row only.")
print("  FPR = FP/(FP+TN): both counts come from the NEGATIVE row only.")
print("  Neither fraction ever mixes the two rows, so changing how many")
print("  negatives exist cannot touch either one.")
print("\n  Precision = TP/(TP+FP) takes its numerator from one row and part")
print("  of its denominator from the other. That is the whole difference,")
print("  and it is why ROC is drawn in TPR-FPR space.")


# -- step 4 -----------------------------------------------------------------
rule("STEP 4  --  build the ROC curve from the deck's ten instances")
SC = [0.95, 0.93, 0.87, 0.85, 0.85, 0.85, 0.76, 0.53, 0.43, 0.25]
LB = [1,    1,    0,    0,    0,    1,    0,    1,    0,    1]
P, N = sum(LB), len(LB) - sum(LB)
print(f"  {P} positives, {N} negatives\n")
print(f"  {'thresh':>7s} {'TP':>3s} {'FP':>3s} {'TPR':>6s} {'FPR':>6s}")
for t in sorted(set(SC), reverse=True):
    tp = sum(1 for s, l in zip(SC, LB) if s >= t and l == 1)
    fp = sum(1 for s, l in zip(SC, LB) if s >= t and l == 0)
    print(f"  {t:7.2f} {tp:3d} {fp:3d} {tp/P:6.2f} {fp/N:6.2f}")
pts = roc_points(SC, LB)
auc = auc_of(pts)
print(f"\n  trapezoidal AUC = {auc:.4f}")
pos = [s for s, l in zip(SC, LB) if l == 1]
neg = [s for s, l in zip(SC, LB) if l == 0]
rank = sum(1 if a > b else 0.5 if a == b else 0 for a in pos for b in neg) / (len(pos)*len(neg))
print(f"  rank-sum AUC    = {rank:.4f}   (P that a random positive outscores")
print(f"                              a random negative, ties count a half)")
print(f"  the two agree: {abs(auc - rank) < 1e-9}")
print("\n  0.56 is barely above the 0.50 of random guessing. This is a small")
print("  teaching example, not a good classifier -- do not let it set your")
print("  expectation of what an ROC curve normally looks like.")
print("\n  Notice the three-way tie at 0.85 (two negatives, one positive).")
print("  No threshold can separate instances that share a score, so the")
print("  curve moves right and up together -- a diagonal segment.")


# -- step 5 -----------------------------------------------------------------
rule("STEP 5  --  one model, three classifiers: moving the threshold")
import random
random.seed(9)
scores, labels = [], []
for _ in range(2000):
    if random.random() < 0.08:            # 8% positive -- an imbalanced problem
        scores.append(min(1.0, max(0.0, random.gauss(0.62, 0.18)))); labels.append(1)
    else:
        scores.append(min(1.0, max(0.0, random.gauss(0.38, 0.18)))); labels.append(0)
print(f"  {sum(labels)} positives out of {len(labels)}  "
      f"({sum(labels)/len(labels):.1%})\n")
print(f"  {'threshold':>10s} {'acc':>7s} {'prec':>7s} {'recall':>7s} {'F1':>7s} {'FPR':>7s}")
best = (None, -1)
for thr in (0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8):
    pred = [1 if s >= thr else 0 for s in scores]
    c = confusion(labels, pred)
    p_, r_ = precision_recall(*c)
    m = f1(p_, r_)
    if m > best[1]: best = (thr, m)
    print(f"  {thr:10.2f} {accuracy(*c):7.4f} {p_:7.4f} {r_:7.4f} {m:7.4f} {fpr_of(*c):7.4f}")
print(f"\n  Best F1 is at threshold {best[0]:.2f}, not at 0.50.")
print("  Nothing was retrained between those rows. One model, one set of")
print("  scores, seven different classifiers -- and the default cut is not")
print("  the best one. On imbalanced data it usually is not.")
print("\n  Watch the accuracy column: it is HIGHEST where recall is near zero,")
print("  because predicting 'no' almost always is nearly always right here.")

rule("DONE")
print("""
What you built:
  * the confusion matrix, and precision/recall/F1/FPR on top of it;
  * the ROC curve and its AUC, checked two independent ways;
  * a demonstration that the 'better' classifier changes with class skew
    while TPR and FPR do not move at all.

The sentence worth remembering:

    TPR and FPR are each computed within ONE ROW of the confusion matrix,
    so they do not care how many of the other class exist. Precision and
    accuracy mix the rows, so they do.

That is the whole reason ROC is drawn the way it is.

Next: M10 drops the single straight boundary entirely and starts cutting the
space into boxes -- decision trees, entropy and information gain.
""")
