# Build notes

These are the per-unit build and verification records for the study kit in
this folder, taken from the commit messages of the repository the kit was built
in. Each entry says what was checked, what reproduced against the source slides,
and what did not.

The full commit-by-commit history lives in the original working repository at
`sem-1-2/_exam-prep`; this file carries the findings forward so they survive the
import into this repository.


---

## Add exam-prep study kit: 33 units across NLP, DRL, UDL and ACI

`387e69f20`


Built from the sem-1-2 lecture slides with make-lecture-kit-detailed, then
chunked into study-able units rather than following the lecture boundaries.

Each of the 33 units carries:
  - companion.tex / companion.pdf  (slide-replacement reading, 549 pages total)
  - <COURSE>-L<NN>-<slug>.epub     (same text, reflowable for Kindle)
  - lecture.html                   (interactive panels, 304 in total)
  - flashcards.html                (active recall, 1109 cards in total)
  - lab/lab.py + lab/solution.py   (guided coding, TODOs to fill in)

Per subject: NLP 7 units, DRL 8, UDL 8, ACI 11, ML 27 — 61 units. 352 generated figures.

Every numeric claim in the prose was computed in Python before it was written,
and each lab was run twice — unfilled to confirm it fails, filled to confirm it
passes. Two slide claims did not survive that check and are documented in the
companions where they occur:

  - DRL D1: the slides' tic-tac-toe player does not get stuck under pure greedy
    play, because initialising every board to 0.5 is optimistic relative to the
    true win rates. "Initialise to 0.5" and "no update on exploratory moves" are
    presented as separate bullets but are coupled; with a pessimistic start,
    epsilon-exploration fails too.
  - ACI A11: the castle exercise is a tie at 18 between two moves, which the
    slides do not mention.

Also includes the build scaffolding in _shared/, the generated site at
index.html, a planning prompt for external schedulers, and STUDY-PLAN.md —
the 20-day schedule now mirrored on Google Calendar.

Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>


---

## Rebalance the schedule: ACI gains an hour, A9 and A10 get a real pass

`1011f5411`


ACI was the squeezed subject: 20.9% of the companion pages but 16.0% of the
study hours, and 341 flashcards at 21 cards an hour against NLP's 6.

The hour came out of UDL, not NLP. NLP's study sits 15-20 Dec and ACI's sits
29 Dec - 3 Jan, so hours cannot cross that gap; trimming NLP would only have
freed time that no ACI unit could use. UDL had the slack instead (18.5 h needed
against 21.0 allotted), so U3 gave up its separate lecture block and now runs as
one pass on 28 Dec.

The cascade:
  28 Dec D   U3 part 2 + lecture in one block; U3 deck moves to that night's SR
  29 Dec C   A3 companion, pulled forward from 31 Dec (UDL morning, ACI evening)
  31 Dec C   A3 lecture + lab, moved up a slot
  31 Dec D   A9 + A10, now a reduced pass rather than a 20-minute deck skim
   3 Jan     A9 + A10 become recall instead of a first meeting

NLP's own total is unchanged at 32.4 h; what changed there is internal. N5's
lecture and lab merged into one block, which let N7 - the heaviest NLP unit -
read across 19 and 20 Dec instead of being crammed in behind N6's lab. 20 Dec
is no longer the worst-balanced day in the plan.

Measured per subject, for the record:

  subject  pages  cards  panels  eq/page  pages/hr  cards/hr
  NLP        142    203      49     1.52       4.4       6.3
  DRL        173    319      74     1.64       5.6      10.4
  UDL        119    279      35     0.83       5.7      13.3
  ACI        115    341      91     0.47       7.2      21.3

DRL and UDL were already within a point of proportional. ACI's pages are the
lightest (a third of NLP's equation density), so pages alone overstated the
squeeze; the real shortfall was revision time, which is what this buys back.

Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>


---

## Add ML units M1-M5: foundations through gradient descent

`049780b73`


Builds the first five units of the 23-unit ML track from the
sem-1-1 Prereads decks, chunked by concept rather than by lecture:

  M1  what machine learning is
  M2  the ML workflow and data
  M3  preprocessing, sampling and features
  M4  linear regression: hypothesis, cost, least squares
  M5  gradient descent and its variants

Each unit ships a companion PDF (QA clean, no overfull boxes), a
Kindle EPUB (21 PASS / 0 WARN / 0 FAIL), an interactive lecture page,
a flashcard deck under 30 cards, and a guided lab with its solution.
Every arithmetic claim in the companions is reproduced in Python
before it goes into the text, and every lab's checks pass.

Also:
  - preflight.py now catches \textsuperscript and \setcounter
  - build_site.py and new_unit.py know about the ML course
  - the lecture grid fix applied across all 34 pre-existing units

Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>


---

## Add ML M6: evaluating regression, basis functions, bias-variance

`69b0c2ebf`


Built around a finding in the deck's own data: fitting the four cars
at degree 3 gives a training R-squared of exactly 1.000 and an unseen
SSE of 658,571 -- about 5,650x worse than the humble line. The exact
value is confirmed in rational arithmetic.

Two corrections to source material, both flagged in the companion:
  - the slide's two named car models (8.5+0.5m-1.5m^2 and -5.5+1.5m)
    do not fit its own data; Model 1 predicts about -130 crore per
    car against real prices of 1.75 to 10.48. They are placeholders
    for the shape of the comparison, not a fitted pair.
  - the unit's U-curve and training-size figures are averaged over
    300 and 200 independent samples, because a single draw puts the
    minimum in the wrong place and can show 300 points scoring worse
    than 40.

Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>


---

## Add ML M7: regularization -- ridge, lasso, elastic net, choosing lambda

`7bafb82fd`


Two corrections to source material, both worked out and flagged:

  - The deck's numerical exercise (alpha=0.02, lambda=5, 2 iterations)
    DIVERGES on the second iteration, for all three methods. The cause
    is M5's lesson: alpha is ~100x too large for unscaled features
    where diastolic pressure reaches 100. Iteration 1, which is all
    the slide shows, looks fine. The unit works it as written, says
    so, then repairs it at alpha=2e-4 where the methods separate.

  - The deck's own L1 update cannot produce sparsity. Run as written
    it oscillates about zero in a band the size of the shrink step,
    never landing: at 400 iterations w1 reads +1.4e-6, and at 399 it
    reads -2.1e-4. Only the soft-thresholded form reaches exact zero.
    That is the practical content of the deck's own bullet about
    non-differentiability, and it is TODO 3 in the lab.

Also aligns the lambda convention across companion, figures and lab
to the deck's own (1 - alpha*lambda) shrink factor, and fixes
build_unit.sh, which silently exited when TeX left the PATH.

Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>


---

## Add ML M8: decision theory and logistic regression

`e0a3e7dcd`


Three claims checked rather than repeated, two of which needed work:

  - The deck's "failure due to adding a new point" is real but needs the
    right configuration. Worked: eight separable students, boundary at
    CGPA 3.000, all correct. Add a ninth at CGPA 16 who DID get an offer
    and the boundary moves to 3.593, losing the student at 3.5 -- a point
    it had right. Adding a correct point made it worse.

  - These data are linearly separable, so the logistic likelihood has NO
    maximum: theta grows without bound (4.5 -> 14.1 over 400k iterations)
    and the boundary creeps. So the unit quotes the SHIFT (0.5928 vs
    0.0014) rather than two boundary positions, which are really
    statements about where you stopped iterating.

  - "Alpha too large still diverges" is FALSE for logistic regression.
    At alpha=1000 the weights reach 6933 and the cost stays finite --
    never nan. The gradient is (h-y)x with |h-y| <= 1, so every step is
    bounded. What you get instead is a quieter failure: probabilities
    saturated to 0 and 1, useless. Corrected in the companion and rebuilt
    as demo 8.

Also fixes build_unit.sh, which blessed a stale EPUB: the epub build had
been failing silently (python3 -I hides the user site-packages where
Pillow lives) while lint_epub.py passed yesterday's file. It now compares
mtimes and hard-fails. M7's EPUB was stale and is rebuilt here.

Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>


---

## Add ML M9: evaluating classifiers -- confusion matrix, ROC, imbalance

`57113ea54`


The deck shows three classifiers at three class skews and asks "which
is better?" three times without answering. Working it out gives the
unit its spine:

  - T3 is a red herring: it has T2's recall AND T1's false alarm rate,
    so it dominates and no metric could prefer another.

  - T1 vs T2 REVERSES with skew. At 50% positive, accuracy and F1 both
    prefer T2 (0.945/0.947 vs 0.745/0.662). At 1% positive both prefer
    T1 (0.985/0.400 vs 0.901/0.165). In between the two metrics
    disagree with each other. Neither classifier was retrained.

  - And (TPR, FPR) is EXACTLY invariant across all nine cases: T1 is
    (0.500, 0.010) at every skew while its precision falls 0.9804 ->
    0.3333. TPR draws both counts from the positive row only, FPR from
    the negative row only; neither ever mixes them. Precision and
    accuracy do. That is why ROC is drawn in TPR-FPR space, and the
    deck's own slides prove it without saying so.

The deck's ten-instance ROC gives AUC 0.5600, confirmed twice
(trapezoid and Mann-Whitney rank-sum) -- barely above the 0.50 of
random guessing, which the unit says plainly so the worked example
does not set a false expectation. The three-way tie at 0.85 produces
the diagonal segment, explained rather than glossed.

Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>


---

## Add ML M10: decision trees -- entropy, information gain and ID3

`fc229fecf`


Verified every number in the CS7 deck against Python first, and found
two arithmetic errors worth teaching rather than quietly fixing:

  - Slide 14 computes E(3,1) = 0.4421 + 0.5 = 0.94. The second term is
    right; the first is 0.3113, so the answer is 0.8113. The printed
    0.94 is E(9,5) -- the entropy of the 14-row PlayTennis set from
    later in the same deck, pasted across with the first term
    back-filled to make the sum work. The unit works it correctly and
    uses the slip to teach sanity-checking against the entropy curve:
    a 75/25 split cannot be as mixed as a near-even one.

  - Slide 29 lists Gain(S, Wind) = 0.084. It is 0.0481 -- the digits
    are transposed. Instructive because it is invisible from the
    conclusion: both values rank third, so Outlook still wins the root
    and the tree built is identical. Nothing downstream changes, which
    is exactly why it survived.

Everything else in the deck checks out: H(S) = 0.9403, Outlook 0.2467,
Humidity 0.1518, Temperature 0.0292, and in the Sunny branch Humidity
gains the parent's full 0.9710. (Slide 31's "3.5 x 0.918" is a typo
for 3/5; its stated 0.019 is correct.)

The unit's spine is why Outlook actually wins: not tidier branches --
Sunny and Rain sit at 0.9710, messier than Humidity's 0.5917 -- but
Overcast alone, four days all Yes, entropy 0, contributing nothing to
the weighted average. And why Temperature never appears in the finished
tree: it lost a race, not an argument.

Also hardens splice.py. M10 first spliced with eight dead demos
because cv() lives inside the region the splicer replaces and the new
DEMOS_HEAD did not redefine it; lint passed and only the browser
caught it. The splicer now asserts that every helper the demos call is
defined somewhere in the finished page.

Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>


---

## Add ML M11: trees in practice -- thresholds, pruning, Gini, gain ratio

`6a2791d26`


Continuous splits (A_c = [A < c]), the Fayyad-Irani guarantee that the
optimal threshold is always at a class boundary, overfitting by
construction, pre- vs post-pruning with the horizon effect, Gini, gain
ratio and split information, and minimum description length.

Every number verified against Python before it went into the text: the
six-day threshold sweep (c=54 wins at 0.4591), the HomeOwner Gini split
(0.4200 / 0.3429 / gain 0.0771), the 20-customer gain-ratio reversal
(Customer ID 1.0000/4.3219 = 0.2314 loses to Car Type's 0.4076), and all
five prunings of the deck's 9-row tree.

Two things the deck leaves out, both now explicit:

- Validation accuracy is flat at 0.5000 from 8 nodes down to 4 because
  two of the four validation rows are UNLEARNABLE -- (Oval, Green, Small)
  is the identical row to a contradicting training row, and (Round,
  Brown, Big) sits in a pure Reject branch.  Pruning hit the ceiling with
  half the tree; it did not fail.  The companion also says plainly that
  four validation rows is too few to conclude anything from.

- MDL's bit-costs are a modelling choice that decides the answer.  Costed
  from first principles (log2(3)+1 a node, log2(9)+1 an error) the
  minimum lands at 4 nodes / 18.68 bits, agreeing with post-pruning; a
  hand-picked price list would have chosen the degenerate 1-node tree,
  which scores 0.2500.  The demo lets you move the sliders and watch the
  verdict change.

PDF QA clean, EPUB 21 PASS / 0 WARN / 0 FAIL, both HTML pages lint clean,
all 8 demos browser-probed with every narrative branch confirmed firing,
and the lab's solution run end to end.

Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>


---

## Add ML M12: instance-based learning -- kNN for classification and regression

`b9cc71396`


Lazy vs eager, the algorithm, kNN regression as a step function, choosing k,
distance weighting with the three kernels, and both of the deck's worked
examples.

Module 6 (CS9 & CS10) is 56 slides carrying four separate subjects, so it is
split into M12-M15 rather than the two units the plan originally had; PLAN.md
now records that and the reasoning.  The two dated copies of that deck in the
source folder are the same deck -- the later one has one extra blank slide and
nothing else.

All 47 arithmetic claims verified against Python before they went into the
text, and the lecture's JS engine independently reproduces every one.

Three things the deck leaves implicit, now explicit:

- Its elbow slide says the error "drops down to zero" as k approaches N.  Read
  literally that is backwards: at k = N every query gets the global majority
  and the error gets worse.  It means the k = 1 end, on TRAINING error -- which
  is zero because every point is its own nearest neighbour, the same empty
  number as a tree grown to purity in M11.  The demo plots training and
  leave-one-out validation together so the difference is visible.

- Its two worked examples both say "give equal weight to each attribute" and
  then use DIFFERENT mixed-type distances -- Gower on slide 21, a
  Euclidean-plus-average scheme on slide 31.  Scored both ways the same five
  customers give a different nearest neighbour (C5 vs C0).  The weighted
  verdict survives, but by luck.

- Problem Type 1's verdict flips with k (3-0, 3-2, 3-4) under an unweighted
  vote and never flips at all once weighted, because three Positives at
  distance 1 hold 3.0000 against all four Negatives' 1.5000.  That is the real
  argument for distance weighting, and the deck does not make it.

kd-trees are presented honestly rather than as the answer: the demo models the
2^p leaves backtracking actually inspects, giving 752x at 3 dimensions, 23x at
8, and nothing at all by 15 -- which is what the literature reports.

PDF QA clean, EPUB 21 PASS / 0 WARN / 0 FAIL, both HTML pages lint clean, all
9 demos browser-probed with every narrative branch confirmed firing, and the
lab's solution run end to end.

Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>


---

## Add ML M13: measuring distance -- Minkowski, mixed types, curse of dimensionality

`bd5ad7875`


Covers Module 6 slides 10-22: the data and dissimilarity matrices, the
Minkowski family and the metric axioms, standardisation, nominal/binary/
ordinal attributes, Gower distance for mixed types, and the curse of
dimensionality.

Verified against the deck: all eighteen Minkowski matrix entries on slide
16 and all three binary distances on slide 13 (0.3333, 0.6667, 0.7500)
reproduce exactly. Both tables are images in the PDF, so they were read by
rendering the slides with pdftoppm.

Two things the deck asserts but never demonstrates are built and measured
here instead: that standardising can change the nearest neighbour (it does
-- B to A, and to C under over-correction), and that irrelevant attributes
degrade kNN (they do, but only when the signal is marginal; a 4-sigma
separation survives 200 noise columns).

Also hardens scratchpad splice.py with a demo-host guard. M13 first spliced
with all ten demos dead -- the sections used data-demo="X" while the demos
look up id="d-X", and because each demo bails out quietly on a missing host,
lint.py still reported 10 PASS. The guard now requires the two sides to
match and is verified to fire. The existing helper guard was also broadened
to accept `const cv=` as well as `function cv(`.

Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>


---

## Add ML M14: locally weighted regression -- kernels, bandwidth, the LMS rule with K

`47b3589b9`


Module 6 slides 33-46. Eight sections: why fit instead of vote; a fresh model
per query; the Gaussian kernel; the three error criteria E1/E2/E3; the update
rule; the deck's worked example cell by cell; what the deck's answer hides;
cost, challenges and remedies.

Three findings the deck does not state:

- Its table prints "New weight = 0.44" while its stated answer is 0.43. The
  exact value is 0.4328, so 0.43 is right. And it is one cell, not a rounding
  policy: rounding K to 2dp and multiplying exactly still gives 0.43, and
  uniform term-rounding gives 0.40 / 0.42 / 0.43. Only a table that keeps four
  cells at two decimals and writes the fifth -- the largest weight, 2.5474 --
  as 2.6 produces 0.44.

- Its alpha = 0.2 is above the stability bound 2/sum(K x^2) = 0.0649, so the
  procedure diverges if iterated (6.46 -> 20.6 -> -54.8 -> 348 -> -1803). The
  one-step answer is still correct to the question asked; at a stable rate the
  fit settles near 8.70, not 6.4595.

- "The price of a size-7 product" has four defensible answers: 6.6000, 7.7468,
  9.1000 and 6.4595. The deck's box gives the last without saying which
  question it answers.

Also verified: the deck's printed 6.459515 is reproduced exactly by the five
rows with K >= 0.01, and at b=1 the kernel selects precisely the 5-NN set on
its own.

companion.pdf QA clean; EPUB 21 PASS / 0 WARN / 0 FAIL; lecture 8 demos and
flashcards 26 cards both 0 FAIL. Lab has 3 TODOs and its solution runs clean.
Live probe at 1280x900: 8 canvases all drawing, 35 branch assertions fired,
90 MathJax containers, no raw TeX.

Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>


---

## Add ML M15: model selection and cross-validation; fix dropped readout lines

`380c5d7f3`


M15 covers Module 6 slides 47-56 and is the unit M12-M14 kept deferring to:
selection vs assessment, the three-way split, holdout's four steps, the
validation-size squeeze, and the four cross-validation techniques.

Quantified what the deck asserts but never shows:

- Slide 49's "5%" reproduced from pure noise. 100 candidate models that are
  ALL exactly equally good (true error 10%), measured on one 200-row test
  set: the best of them reads 5.1%. Nothing improved -- the minimum of N
  noisy numbers measures how low the noise went, not model quality.

- The selection itself degrades, not just the number: on 50 rows the lowest
  measured error belongs to the genuinely best of 20 candidates only 32.9%
  of the time.

- Slide 50's step 3 (retrain the winner on the full training set) is doing
  far more work than its one line suggests. Skipping it costs +3.18 MSE at
  v=102 of 120 rows and ~0 at v=12, which is why the naive size-vs-error
  curve looks misleadingly flat. Because the cost is refundable you are
  freer to size the validation set for good selection.

- Cross-validation roughly doubles selection accuracy over holdout
  (32.8% -> 65.2% at k=5) from the same data; returns then flatten while
  cost does not, which is why k=5 or 10 is standard.

- Plain 10-fold leaves 10.9% of folds with no positive example at all on a
  10%-positive set, so recall is undefined there and the average is
  silently wrong. Stratified gives exactly 2 per fold, every time.

Also fixes a bug class that had shipped: `o+(...)` instead of `o+=(...)`
builds a string and discards it, so a readout line vanishes with no error
and lint.py reporting PASS. Seventeen instances in M15 and one each in M13
and M14 (both already committed) are corrected, and splice.py now refuses
to publish a page containing one -- verified to fire on a broken input and
to accept every real unit.

M15: companion QA clean, EPUB 21 PASS/0 WARN/0 FAIL, lecture 7 demos and
flashcards 22 cards both 0 FAIL, lab 3 TODOs with the solution run end to
end. Live probe at 1280x900: 7 canvases drawing, 45 branch assertions
fired. The comparison demo now accumulates trials and states its own count,
reaching 33.3/62.5/65.0/70.4 against the companion's 32.8/65.2/70.8/73.6.

Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>


---

## Add ML M16: SVM I -- margins, duality, KKT and the soft margin

`70aaefdc6`


Covers slides 1-51 of the SVM deck, which splits itself cleanly at "SVM - II".
The arc: zero training error does not pick a line out of infinitely many
-> break the tie with clearance -> fix the scaling so the margin is 2/||w||
-> maximise margin = minimise (1/2)||w||^2 -> Lagrange and KKT -> the dual
-> complementary slackness gives sparsity -> slack variables and C.

Verified the deck's worked example (slides 36-40) cell by cell. Its system,
its alphas (3.5, 0.75, 0.75), its w = [0 1 -2] and its boundary y = 2 are
all correct, and a brute-force search over every boundary pinned by three
of the eight points confirms it is the true optimum rather than merely
feasible, with exactly those three support vectors.

Three things the deck leaves to trip the reader, now named:

- Sum(alpha*y) = -2 in that example, not 0. Nothing is wrong: the deck
  folds the bias into the feature vector, so there is no separate b to
  differentiate and the constraint never arises. Anyone who memorised
  "sum(alpha*y) = 0" will think the worked example is broken.

- The threshold for a misclassification is xi > 1, not xi > 0. A point can
  be correctly classified and still charged, because the hinge starts at
  the margin edge. The lab's 80-point fit has 11 points with xi > 0 and
  only 4 genuine errors -- counting xi > 0 overstates it threefold.

- Slide 47's "large C does a better job of getting training points
  classified correctly" is conditional, not automatic. Two regimes, both
  live in the lecture: with four points planted deep in the wrong class,
  C rises a thousandfold, the margin narrows 2.43 -> 1.94 and the support
  vectors fall 20 -> 13, while the error count sits at 4 the whole way;
  with genuinely overlapping clusters the errors do fall, 11 -> 9. C always
  trades margin against slack, but it buys accuracy only when a tighter
  line can rescue the offenders.

Also sparsity tested directly rather than asserted: refitting on only the
three support vectors reproduces the boundary exactly, deleting any of the
five others changes nothing, and deleting a support vector moves it.

Three bug classes found and now caught by the splicers, each of which had
produced a page that looked fine and passed every existing check:
  - ALL-CAPS constants used but never defined (FILL, LINE, PINK): every
    canvas throws ReferenceError and renders blank, lint.py says PASS.
  - a flashcard <canvas> placed outside its .fc-back div: the deck copies
    only the face divs, so the diagram never reaches the screen.
  - named colours inside FC_DIAGRAMS: the flashcard page exports no
    palette, so the diagram renders blank. Literal hex is required.
All three guards verified to fire on a broken input and to accept M12-M16.

PDF QA clean, EPUB 21 PASS/0 WARN/0 FAIL, lecture 8 demos and flashcards
28 cards both 0 FAIL, lab 3 TODOs with the solution run end to end. Live
probe at 1280x900: 8 canvases drawing, 57 branch assertions fired, the
in-page max-margin search lands at -60 degrees with clearance 0.8745
against sklearn's 0.87465, and the deck is driven card by card with 139
MathJax containers, 0 raw TeX and all 3 diagrams rendering.

Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>


---

## Add ML M17: SVM II -- kernels, Mercer's conditions and multi-class

`a005701d5`


Covers slides 52-96, the second half of the SVM deck. The arc picks up
exactly where M16 stopped: the dual touches the data only through dot
products, so swap the dot product for a kernel and the boundary can live
in a space you never build.

Example-1 (slides 71-84) worked end to end, and TWO of its printed
numbers are wrong:

- The deck prints alpha1 = alpha2 = 0.859. The correct value is 0.0859
  -- exactly 11/128. A decimal point slipped one place; the answer is
  ten times too large. alpha3 = -91/64 = -1.421875 is right, which is
  what makes the slip easy to miss. Substituting the slide's values back
  into its own third equation gives +28.4 where it should give -1.

- Slide 84 gives w = (1,1), b = -10.057. The direction is right, but
  scaling b by the same factor of 8 gives exactly -10. The 0.057 is what
  you get by dividing by a four-decimal-rounded w1 = 0.1243 instead of
  the exact 0.125. The boundary is the clean line u1 + u2 = 10.

Neither slip changes which side any point lands on, so both "work".
That is why they survived onto the slide, and why the unit makes
substituting-your-answer-back a habit rather than a footnote.

Verified besides: the map Phi point by point, that no line separates the
eight raw points (an exhaustive search over every line in the plane
bottoms out at three wrong), that the deck's three chosen support
vectors are the correct ones, and all three kernel identities from
slides 63, 64 and 65/67 on 2000 random pairs each.

Also established, with experiments rather than assertion:
  - the cost the trick avoids: a degree-5 polynomial on 100 features
    needs 96,560,646 explicit coordinates per point against the kernel's
    100 multiplications; RBF's feature space is infinite-dimensional.
  - gamma is a complexity knob with a cliff, not a slope. On two
    concentric rings: 0.705 at gamma=0.01, then 0.999 / 0.999 / 0.993
    across three decades, then 0.843 and 0.522. That last row has the
    BEST training accuracy in the table (a perfect 1.000) and the worst
    model in it, with every one of the 120 points a support vector.
  - Mercer: two plausible, continuous, symmetric similarity functions
    (x.z - 1 and sin(x.z)) have negative Gram eigenvalues, so no feature
    map can exist for either.
  - one-vs-one trains 4.5x more classifiers than one-vs-all at C=10 and
    still costs 5.6x less, because SVM training is ~O(n^2) and each ovo
    classifier sees a fifth of the data. That is why libsvm defaults to it.

The in-page RBF fit is kernelised Pegasos with an unregularised bias,
tuned offline until it reproduced the companion's sklearn sweep across
all six gamma settings, collapse included (0.515 live against sklearn's
0.522). Without the bias term it degenerates to 1-NN at large gamma and
scores 0.995 -- which would have contradicted the companion on the page.

PDF QA clean, EPUB 21 PASS/0 WARN/0 FAIL, lecture 8 demos and flashcards
28 cards both 0 FAIL, lab 3 TODOs with the solution run end to end. Live
probe at 1280x900: 8 canvases drawing, 80 branch assertions fired, the
in-page solver reproduces alpha = (0.0859375, 0.0859375, -1.4218750) and
all five Mercer eigenvalues to four decimals against Python, and the deck
is driven card by card with 132 MathJax containers, 0 raw TeX and all 3
diagrams rendering.

Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>


---

## Add ML M18: maximum likelihood estimation -- least squares and cross-entropy derived

`c8883119f`


Covers the i.i.d. setup, the density/likelihood distinction, the three-step
recipe and why the log is both allowed and necessary, MLE for linear
regression (= least squares) and for logistic regression (= cross-entropy),
the deck's discrete PMF example worked line by line, and MLE's two honest
limits (exact zeros on sparse data, the (n-1)/n variance bias).

Eight interactive demos, 28 flashcards, a 3-TODO guided lab.

Deck corrections carried in the companion:
- slide 12 prints the Gaussian constant as 1/sqrt(2*pi*sigma); it should be
  1/(sigma*sqrt(2*pi)). At sigma=2 the slide's version integrates to 1.414.

Numbers verified against Python/sklearn before shipping; demos 3, 4 and 5 run
on the same datasets as the companion figures and the lab, so the page, the
PDF and the lab agree to 6+ decimal places.

Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>


---

## Add ML M19: MAP, the Bayes optimal classifier and Gibbs

`1b42ac60e`


Covers the MLE/MAP swap and Bayes' theorem as the bridge, the four-step MAP
recipe and why the evidence may be dropped, the deck's prior-2x example worked
end to end, when MAP and MLE coincide, slide 8's h_MAP trap, the Bayes optimal
weighted vote, and Gibbs with its factor-of-two bound.

Eight interactive demos, 27 flashcards, a 3-TODO guided lab.

Deck correction carried in the companion:
- slide 7 reports P(X|Y=3) = {0, 0.125, 0}, but 0.125 is the UNNORMALISED
  posterior. The evidence is 1/15, so the actual posterior density at x=0.5
  is 1.875. The argmax is unaffected, which is why the slip is easy to miss.

Also adds, beyond the deck: the MLE-vs-MAP contrast on the same example
(1/3 against 1/2), and the closed form (n+a)/(3n+a) showing the prior's
influence shrinking as data accumulates.

The Gibbs bound is simulated in the theorem's own setting rather than
asserted. The in-page sweep reports a per-row standard error and flags rows
whose gap is inside the sampling noise, so the page never claims a ratio
its own numbers contradict.

Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>


---

## Add ML M20: naive Bayes, the zero-frequency problem and Laplace smoothing

`64405c612`


Covers the parameter explosion that makes the plain MAP classifier
unaffordable, the conditional independence assumption stated precisely
(and measured on the deck's own table, where it fails by a factor of two),
training by counting, the worked example unsmoothed, Laplace smoothing and
the m-estimate it specialises, and the example redone.

Eight interactive demos, 28 flashcards, a 3-TODO guided lab that reproduces
scikit-learn's CategoricalNB to nine decimals.

The headline result, worked in full: on this query smoothing REVERSES the
prediction. Unsmoothed the Yes score is exactly 0 -- vetoed by the single
empty cell P(Rainy|Yes) = 0/3 -- so No wins by default at 1/448. With
alpha = 1 the scores are 36/4375 vs 2/441 and the answer is Yes.

Deck note carried in the companion: the example is titled "Play Tennis"
but the columns are Sky/AirTemp/Humidity/Wind/Forecast with label
EnjoySport -- it is Mitchell's EnjoySport table, not PlayTennis.

Beyond the deck, two things it does not say:
- alpha is a real hyperparameter with a usable band. The prediction flips
  at alpha = 0.151 and flips BACK at alpha = 9.32, because over-smoothing
  drags every estimate to 1/d and hands the decision to the prior.
- the usual "naive Bayes is robust to correlated features" is only half
  true. Duplicating the STRONGER feature leaves all 3,000 test decisions
  untouched; duplicating the WEAKER one collapses accuracy from 0.843 to
  0.595 at five copies, because the model counts evidence rather than
  weighing it. Companion, figure, lab and page share one RNG so all four
  report the same numbers.

Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>


---

## Add ML M21: Gaussian naive Bayes and continuous features

`3f059ecaf`


Covers why counting fails for a continuous feature, the Gaussian density
(and that a density is not a probability), class-conditional fitting,
the deck's mixed worked example, underflow and log-space scoring, and
the three standard failure modes.

Flags three errors in the source deck, each verified in Python:
  - slide 39 labels sigma^2 what is really a standard deviation with the
    (N-1) denominator -- matched independently in both classes, and one
    slide after slide 38 used the /N variance
  - the printed P(60|Yes) = 0.15e-95 matches no reading of the slide's
    own numbers; reproducing it needs sigma = 1.16117, which is not any
    statistic of the data
  - row 4's Sky silently changed from Sunny to Rainy, removing the zero
    that the previous unit's smoothing discussion was built on

Build: QA clean, EPUB 21 PASS / 0 WARN / 0 FAIL; both pages lint clean.
Nine demos and 26 flashcards probed live: 188 assertions, 0 failures.
Lab solution runs clean and matches sklearn's GaussianNB exactly.

Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>


---

## Add ML M22: ensembles and bagging

`608ff7f76`


Covers the Occam's-razor / No-Free-Lunch tension, the two issues (making
base learners diverse, combining them), the two necessary conditions,
bootstrap aggregating, the deck's full worked example, and what bagging
does to bias versus variance.

Every claim on CS12 verified in Python:
  - all ten of the deck's bagging splits are entropy-optimal for their
    own bootstrap sample, and every class label is the majority of its
    side -- the deck's table is correct throughout
  - the vote row 2 2 2 -6 -6 -6 -6 2 2 2 reproduces exactly
  - exhaustive search confirms 7/10 is the ceiling for ANY single stump
    on this data, while the ensemble scores 10/10
  - the e < 0.5 crossing located numerically at exactly 0.5000000000
  - the "37% smaller" is (1-1/N)^N -> 1/e = 0.3679

Adds a finding the deck does not make: rounds 2 and 10 score only 6/10
each and predict one class everywhere, so they look like the obvious
members to prune. Drop them and accuracy collapses from 10/10 to 4/10,
with six points becoming 4-4 ties -- those two were breaking the
deadlock at both ends. The lesson is not "add bad models" but "do not
prune ensemble members by their individual accuracy".

Build: QA clean, EPUB 21 PASS / 0 WARN / 0 FAIL; both pages lint clean.
Eight demos and 27 flashcards probed live: 108 assertions, 0 failures.
Lab solution runs clean and reproduces every deck number.

Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>


---

## Add ML M23: random forests and AdaBoost

`ebdf5d02b`


Covers random forests (bagging plus per-node feature subsampling, unpruned
trees, sqrt(d), feature importance) and boosting through AdaBoost in full:
the weighted error, the alpha formula, the weight update, the deck's
three-round worked example, and the bias/variance contrast with bagging.

Random forests, measured rather than asserted (25 PAIRED repeats, 100
trees, 2400 rows; lab/forest_experiment.py):
  - as p falls, average tree accuracy and tree correlation BOTH fall
    monotonically and substantially -- the trade-off is real and large
  - with 8 informative features of 30 the forest genuinely improves at
    p = 8 or 15 (+0.009 +- 0.004): every member damaged, committee better
  - with only 2 informative of 40 it never improves, and p = sqrt(40) is
    significantly WORSE than plain bagged trees
  - P(blind) = C(d-k,p)/C(d,p) predicts which regime you are in: 18% of
    splits see no informative feature in the first case, 72% in the second
  - almost all the benefit is from bagging, not the feature subsampling

AdaBoost: the deck's epsilon formula carries an extra 1/N, and since the
weights already sum to 1 that divides the error rate by N a second time.
epsilon_1 is printed as 0.03 where three misses out of ten at uniform
weight give 0.3. Every alpha is then ~4x too large. The deck is internally
consistent -- its printed 1.7380 / 2.7784 / 4.1195 reproduce exactly from
its own convention -- and no answer in the lecture changes, because only
the sign of the weighted sum matters. The deck also prints alpha_2 twice,
as 2.7587 and 2.7784 (rounded vs exact weights), three slides apart.

Derives the invariant that catches it: after every round the missed rows
carry EXACTLY half the total weight, since eps*e^alpha and (1-eps)*e^-alpha
both equal sqrt(eps(1-eps)). The deck's version gives 0.93, 0.91, 0.91.
Verified exactly across 1287 (N, eps) pairs in the live demo.

Adds a finding the slogan hides: boosting does not chase all noise, it
chases whatever it CANNOT FIT. Flipping a block-interior label makes that
row 1.7-2.5x heavier; flipping a block-EDGE label makes it 1.3-1.7x
LIGHTER, because a stump can sit on the moved boundary.

Build: QA clean, all cross-references resolve, EPUB 21 PASS / 0 WARN /
0 FAIL; both pages lint clean. Eight demos and 28 flashcards probed live:
156 assertions, 0 failures. Two real defects found by probing and fixed
(the invariant demo emptied a group at high eps; the noise demo asserted
a trend that held for only 4 of 10 rows).

Also fixes _shared/preflight.py: a bare \titlebanner takes four arguments
and silently swallows the following section, which breaks titlesec and
leaves every \ref unresolved. Guard added and verified against all 23 ML
units plus two synthetic bad cases.

Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>


---

## Add ML M24: gradient boosting and XGBoost

`53042c29a`


Covers the whole of CS13 slides 29-42: the "you may only ADD a model"
setup, residuals as the forced answer, pseudo-residuals as the negative
gradient, descent in function space, the six-row worked example, the
learning rate, AdaBoost as a special case, and what XGBoost actually adds.

Derives the identity the lecture only names: for squared loss
-dL/dF = y - F, so "pseudo-residual" and "residual" are the same column of
numbers. Then shows why the longer word exists by tabulating what the
other losses give instead -- sign(y-F) for absolute loss, a clipped
residual for Huber, y - sigma(F) for logistic -- and what that buys: a cap
on how far one outlier can drag the ensemble. The lab makes it concrete:
move one row from 88 kg to 300 kg and the mean (squared loss's F0) is
dragged +35.33 kg while the median (absolute loss's F0) does not move at
all.

The worked example reproduces exactly -- the mean 71.2, both residual
columns, both sets of leaf values, the updates. Two things the slides do
not say:

  - The round-1 residuals sum to -0.2, not 0. Residuals from a
    least-squares constant must sum to zero; these do not, because they
    were taken against the ROUNDED 71.2 instead of 71.1667.

  - The tree was drawn, not fitted. Its second leaf holds residuals +4.8
    and -15.2 and predicts -5.2 for both -- rows that disagree by 20 kg.
    Scoring every candidate root split: height >= 5.10 leaves SSE 129.50,
    the lecture's gender split leaves 374.67, nearly 3x worse. Grown to
    four leaves, training SSE is 5.0 fitted against 208.0 drawn. Run both
    for 60 rounds at rate 0.1 and the fitted tree goes 11.36 -> 0.08 while
    the lecture's goes 11.36 -> 5.89 and STALLS: its bad leaf ends up off
    by -9.99 and +10.01 on its two rows, and a leaf cannot be wrong in two
    directions at once. The arithmetic is right; the intermediate object
    is not one the stated procedure would build.

Learning rate, measured (Friedman-1, 900/600, depth 3, 600 rounds, 15
PAIRED repeats):
  - shrinkage helps and then stops. 1.0 -> 0.1 gains 0.512 +- 0.052; 0.05
    and 0.02 are statistically indistinguishable from 0.1 while needing
    172 and 385 trees against 82.
  - the real prize is forgiveness. Running to 600 instead of stopping at
    the optimum costs +1.163 at rate 1.0 (optimum: round 4) and +0.024 at
    rate 0.02 (optimum: round 385). A small rate turns the stopping point
    from a knife-edge into a plateau.
  - rate 1.0 reaches training RMSE 0.0001 -- a perfect memorisation -- with
    the worst held-out error of all six. Training error never says when to
    stop.

Build: QA clean, all references resolve, EPUB 21 PASS / 0 WARN / 0 FAIL;
both pages lint clean. Eight demos and 28 flashcards probed live: 191
assertions, 0 failures; 19/19 JS routines cross-checked against Python.

Also fixes _shared splicer: a <canvas class="fc-canvas"> placed in the
fc-FRONT passes every existing check and still never draws, because the
painter only runs for the revealed back face. M24 shipped four blank boxes
before a live ink probe caught it. Added a structural guard and verified it
fires on the bad shape and passes on the good one.

Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>


---

## Add ML M25: k-means clustering

`33a64ae9b`


Covers CS14 slides 4-32: unsupervised learning, the objective J, the
E-step and M-step with their derivations, the eight-candidate worked
example, the convergence proof, initialisation, and choosing K.

Derives both steps rather than stating them. The E-step is exactly
optimal in one pass because each point's term in J involves no other
point. The M-step falls out of dJ/dmu_k = 0 and returns the MEAN --
and the unit makes the point that the objective picks the
representative: write J with absolute distances and the same derivation
returns the median. Measured in the demo and lab: holding memberships
fixed and shifting a centroid by d raises J by exactly n*d^2.

Worked example checked exhaustively. Every distance on slides 18-19
reproduces, the centroids are (73.83, 182.83) and (58, 169), it
converges in 2 iterations at J = 233.67. Two things the slides do not
say:

  - That answer is the GLOBAL optimum -- it ranks 1st of all 127
    two-way partitions.
  - All 28 possible pairs of data points as starting centroids converge
    to it. There is exactly one reachable local optimum.

So the lecture's own example is completely immune to the problem its
slides 21-22 spend two slides warning about. Built a dataset that is
not: three blobs of 60, two close together, K=3. Over 400 random
starts only ~74% find the right answer, there are 7 distinct local
optima, and the worst is 2.70x the best. The failure is not random --
it swallows the two NEAR blobs into one cluster of 120 and spends its
two spare centroids splitting the FAR blob in half, fully converged.
Measured both standard defences on the same data: k-means++ reaches the
best J in 99.2% of SINGLE runs against 73.8% for random, and keeping
the best of ten random restarts found it in 100 of 100 runs.

Also quantifies the two SSE warnings. SSE is monotone in K (896.75,
233.67, 79.00, 39.67, 17.00, 7.00) and hits 0 at K = N, so SSE alone
can never choose K. And "a good small-K clustering can beat a poor
large-K one" is made exact: 5586 of the 5796 valid K=3 partitions --
96% -- score worse than the best K=2.

Notes the slides' coordinate-order inconsistency (candidate 3 written
weight-first, candidate 8 glucose-first, iteration 2 glucose-first
throughout). The arithmetic survives because squared distance adds the
coordinates, but it is worth pinning down before checking the work.

Build: QA clean, all references resolve, EPUB 21 PASS / 0 WARN / 0 FAIL;
both pages lint clean. Eight demos and 28 flashcards probed live: 123
assertions, 0 failures; 31/31 JS routines cross-checked against Python.
Fixed one real defect found by probing: the initialisation demo keyed
its tally of outcomes at 2 dp, which made the "best known J" it reported
slightly LOWER than the J it actually achieved, so a fresh run appeared
to beat the best.

Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>


---

## Add ML M26: mixture models, GMM and the EM algorithm

`c7211289a`


Covers CS14 slides 33-71 and the CS15 numerical deck: why hard
assignment loses information, the generative mixture story, the GMM,
responsibilities as Bayes' rule, the M-step updates, the full worked
example, and the covariance_type taxonomy.

Derives both steps and ties them back to k-means: set every gamma to 0
or 1 and the M-step collapses into the k-means M-step exactly, so
k-means IS EM with hard responsibilities -- which is why it inherits
every local-optimum problem EM has.

The worked example reproduces exactly. Every density on slide 61, the
Doc2 figures on slide 64, the responsibility table on slide 67, the
log-likelihood of -12.16 and N1 = 2.0059 all check out. Three things
the slides do not say:

  - The iteration-2 table headed "SDs" holds VARIANCES. Quoted 6.32 vs
    our variance 6.2321 and sd 2.4964; quoted 0.03 vs 0.0268 and
    0.1637. But the INITIAL table used the same heading to mean a real
    sigma -- the 4 in (4, 0.707) enters the exponent as 2*4^2. One
    convention going in, the other coming out. Feed 6.32 back as sigma
    and you use a variance 6.4x too large.

  - The slide writes the log-likelihood as ln(0.010)+ln(0.083)+
    ln(0.006) = -12.16, but those three rounded numbers give -12.21.
    The -12.16 comes from the unrounded sums.

  - MOST IMPORTANTLY: this example does not converge. It explodes.
    Log-likelihood -12.158 -> +0.453 -> +infinity; cluster 2's variance
    (0.25, 0.5) -> (0.00055, 0.00125) -> (0, 0) at iteration 3. The
    slide's own quoted "0.001" is the last finite step before the fall.
    Cluster 2 owns one document at 0.994, so the M-step parks its mean
    on Doc2 and sets its variance to the spread of a single point. The
    likelihood of a Gaussian mixture is UNBOUNDED -- not a bug in EM
    but a defect in the objective. The positive log-likelihood at
    iteration 2 is the early warning (these are densities, so >1 is
    legal). Measured the standard fix: variance floors of 1e-6, 1e-3,
    1e-2, 1e-1 give +17.4, +3.6, -1.0, -5.7 after 60 iterations -- the
    floor is a guardrail, not a knob to tune.

Built a dataset the three documents cannot illustrate: two flat stripes
that never overlap in y. k-means scores 0.532 and never can do better
(a straight bisector cuts them lengthwise); a GMM scores 1.000. But at
scikit-learn's DEFAULT tol=1e-3 the same model stops after 7 iterations
at 0.537 and sets converged_ = True -- it halted on a plateau 0.83
nats/point short. covariance_type measured on the same data: full,
diag and tied all 1.000, spherical 0.533, since round components cannot
describe a stripe.

The page's demo 8 tells the local-optimum half of that story rather
than the tolerance half, because the in-page model uses diagonal
covariances where tolerance provably changes nothing: measured across
the slider, bad starts converge to -1529 at both 1e-3 and 1e-9 while
good starts reach -1287. Narrative and numbers agree in each.

Build: QA clean, all references resolve, EPUB 21 PASS / 0 WARN / 0 FAIL;
both pages lint clean (one WARN is raw TeX inside a MathJax block,
confirmed to render and not overflow at 1280px). Eight demos and 28
flashcards probed live: 149 assertions, 0 real failures; 37/37 JS
routines cross-checked against Python.

Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>


---

## Add ML M27: text classification, multinomial naive Bayes vs logistic regression

`acc0dfd41`


Final ML unit, from the CS12 "Bayes examples" deck (29 pp). Covers the bag of
words, the multinomial model, both worked examples, the Bernoulli contrast, and
the Tom Mitchell derivation showing Gaussian naive Bayes with a shared variance
IS a logistic model.

Verified against the slides:

- Example 1 (sports). The Sports score 2.765e-5 reproduces exactly. The slide's
  Not-Sports figure 2.396e-5 could NOT be reproduced under any reading tried,
  including every denominator from 10 to 29; the correct value is 5.7175e-6,
  4.2x smaller. Verdict unchanged (Sports wins either way) but the slide implies
  P(Sports|X) = 0.54, a near coin toss, when it is actually 0.83.

- Unsmoothed, BOTH classes score exactly zero, not just Sports: "very" and
  "game" never appear in a Not-Sports sentence either. The classifier is not
  biased there, it is undefined. The slides mention only the Sports zero.

- Example 2 (the Stanford IR China example) reproduces exactly: 3.01e-4 vs
  1.35e-4, matching the slide's 0.0003 and 0.0001.

- But what carries that decision is NOT the repeated word, as one would assume.
  Splitting the odds: prior 3.00 x Chinese^3 7.17 x Tokyo,Japan 0.103. The two
  word factors multiply to 0.741 -- BELOW ONE. On the words alone it looks like
  a not-China document; the 3:1 prior is what drags it over. Both ingredients
  are needed: equal priors -> 0.741 (flips), Chinese counted once -> 0.598
  (flips).

- Bernoulli NB on the identical four documents answers "not China" (0.0219 vs
  0.0052), flipping the multinomial verdict, because it counts "chinese" once
  and also scores the absent Beijing/Shanghai/Macao.

- The GNB -> logistic derivation is EXACT: the closed form and the Gaussian NB
  posterior it came from agree to 8.3e-16 over 4000 points. The weights it
  implies still differ from fitted logistic regression (mean |difference| 0.022)
  -- same family of boundaries, different member.

- Generative vs discriminative, 20 features, 25 paired repeats. Assumptions
  hold: naive Bayes ahead at every n with the lead decaying +0.0615 -> +0.0026,
  every row beyond 2 s.e. Assumptions fail (rho = 0.9): logistic regression
  0.999 vs naive Bayes 0.682, a gap of -0.317 that never closes.

The textbook "generative wins at small n" claim did NOT reproduce with sklearn's
GaussianNB, which fits per-class variances and so has more parameters than
logistic regression; it reproduces cleanly against the shared-variance GNB the
slides actually assume.

Checks: preflight clean; QA clean, all references resolved; EPUB 21 PASS /
0 WARN / 0 FAIL; node cross-check 35/35 matched Python; live probe 96 assertions
across all 8 demos with every narrative branch reachable and matching its own
numbers; 28 flashcards all visited and flipped, 5 diagrams all painted, 0 raw
TeX. Lecture page lints 9 PASS / 1 WARN (raw TeX inside a MathJax block;
browser-confirmed no overflow at 1280px).

One correction found by the lab's own output: an earlier draft claimed
"1.93^3 beats 3.11^2", which is false (7.17 < 9.68). Corrected in both the
companion and the lab to the prior-carries-it analysis above. Demo 8's rho=0
branch now reports an error bar on both endpoints and says plainly when its own
12-repeat simulation cannot resolve the gap.

Also updates ML/PLAN.md to the built numbering and records the three
unreproducible slide claims across M21, M26 and M27.

Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>


---

## Fix the hardcoded subject count on the site index

`eb4248b29`


The header read "Four subjects" while the page listed five (NLP, DRL, UDL, ACI
and ML) and the title tag already named all five. The count is now derived from
the subjects that actually have units, so it cannot drift again.

Verified in the browser: header reads "Five subjects - 60 study units built",
and all 135 ML links plus 20 sampled links from the other four subjects return
HTTP 200.

Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>
