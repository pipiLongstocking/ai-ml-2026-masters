# Per-unit build recipe (and the traps already paid for)

```bash
cd /Users/raviteja/Documents/MTech/sem-1-2/_exam-prep
python3 -I _shared/new_unit.py NLP N3 word2vec "2-3 (part 2)" "Dense Embeddings and word2vec"
# write figures/*.py (each starts with: exec(open(.../_hdr.py).read()))
# append body to companion.tex, ending with \end{document}
bash _shared/build_unit.sh "$PWD/NLP/N3-word2vec" "NLP-L03-word2vec" "NLP L03 — Dense Embeddings and word2vec"
python3 -I _shared/build_site.py
```

## LaTeX traps (all cost a rebuild cycle on N2)
- **Never** `\addlinespace` or `\textsubscript` — pandoc silently drops them. Use `$_2$`.
- Tables: **4 columns maximum**, or `lint_epub.py` warns and the Kindle stacks them badly.
- Any `\[...\]` wider than ~1.6 screen columns gets shrunk on e-ink. Split long
  square-root/sum chains across two or three display lines.
- Cross-reference equations with `\label`/`\eqref`, never a hard-coded number. To read the
  numbers back for the lab's docstrings: build once, then `grep 'newlabel{eq:' companion.aux`.
- Minipages can vanish in pandoc — use a two-column `tabular` instead.

## HTML traps
- MathJax here is configured `inlineMath: [['\\(','\\)']]`. **Inline `$...$` will not
  render.** Never bulk-convert `$` in a file: `$('#id')` is the DOM helper and a regex
  will eat it.
- `setupCanvas(cv, draw)` calls `draw` immediately. Create the sliders FIRST, hold
  `let api=null`, guard `if(api) api.redraw()`, and assign `api=setupCanvas(...)` last.
- Extra CSS classes the template lacks: `.warn`, `.keyidea`, `.btnrow`, `.tbl`,
  `blockquote`. N2 added them; copy that block forward.
- Verify in the browser, not just the linter: check every canvas has painted pixels,
  every readout has text, and `mjx-container` count > 0.

## Lab design rule
Write the experiments, run them, then **read the output against the narration**. On N2 the
first corpus made "sugar" a neighbour of "drum" and the write-up claimed the opposite.
A lab whose printout contradicts its own commentary teaches the wrong thing. Budget one
tuning pass per lab.

## LaTeX traps found in N3

- **Never open a callout box with a bare display equation.** A `worked` (or any
  breakable tcolorbox) whose first content is `\[ ... \]` makes tcolorbox's height
  bookkeeping fail with ~20 `Undefined control sequence` errors on `\tcb@h@padding`,
  pointing at the box's `\end{}` line. The knock-on effect is worse than the error:
  the run aborts before writing `.aux`, so **every** `\ref` and `\eqref` in the
  document reports as unresolved. One lead-in sentence before the display fixes it.
  Symptom to recognise: "22 undefined control sequences, all on one line" together
  with "19 unresolved references".
- **`\ttfamily` is on the pandoc drop-list.** Use `\texttt{...}` instead, inside
  `center` and in table cells alike.
- **Three-term arithmetic chains overflow.** A line like
  `(a)(b) + (c)(d) + (e)(f) = x + y + z = w` is too wide for both the PDF margin and
  an EPUB column. Split it at the first `=` into two consecutive `\[ \]` displays.
- Build QA reports overfull boxes by line number but `build_unit.sh` deletes
  `companion.log` at the end. To inspect the log, run `scripts/build_pdf.py`
  directly instead.

## Traps found in N5

- **The scaffolded `companion.tex` mentions `\begin{document}` inside its header
  comment.** Splitting the file on the *first* occurrence silently throws away the whole
  real preamble — `\documentclass`, every package, every callout definition — and
  `preflight.py` still reports clean, because it only looks for box traps. Always split on
  a **line-initial** occurrence, and assert `\documentclass` survives:
  ```python
  idx=[m for m in range(len(src)) if src.startswith("\\begin{document}",m) and (m==0 or src[m-1]=="\n")]
  pre=src[:idx[-1]];  assert "\\documentclass" in pre
  ```
- **Never write figure scripts through an unquoted heredoc.** `<<PY` (as opposed to
  `<<'PY'`) lets the shell expand `$_1$`, so a label `"w$_1$=0.2"` reached matplotlib as
  `w$_1/bin/zsh.2` — `$_` is a shell variable. Either quote the delimiter, or keep the
  header in a variable and use `r"..."` for every mathtext string. Worth a grep for
  `bin/zsh` across `figures/*.py` after any heredoc write.
- **Header macros are `\CourseShort` / `\SessionNo` / `\LectureTitle`.** There is no
  `\SessionLine`; a regex that misses just reports "NOT FOUND" and leaves the header
  reading "Session 0".
- Full-width parentheses `（` and stray non-ASCII identifiers get through a careless
  paste and fail only at `new Function(...)`. Lint every JS block with node before
  splicing, not after.

## Lab design rule, restated after N5

Three of this unit's narrations contradicted their own printout on first run:
a merged-pair display where the pair and the value printed as the same literal; a
"linear layers can't do XOR" claim sitting directly above a result that got **3 of 4**;
and a "settles on 0.5 for everything" line above outputs spanning 0.36–0.57. In every
case the fix was to **report the real number and make it the lesson** — the linear net's
3/4 is luck plus the actual argument (any function of $x_1+x_2$ sees 0,1,1,2 but XOR
needs 0,1,1,0), and the training failure is diagnosed by the loss plateauing at
$\ln 2 = 0.693$, not by an accuracy that flickers on float noise at exactly 0.5.
**Never report an accuracy that is decided by rounding a value sitting on the threshold.**

## Traps found in N6

**Splicing a lecture.html from a previous unit: the demos live AFTER the STORY
array, not before it.** The script region is ordered:
`window.__demos=[];` -> `runDemos` / `initTheme` / `initReveal` -> `const STORY=[...]`
-> `initStory` -> the `DEMOS` banner comment -> all the `__demos.push(...)` blocks
-> `/* boot */`. Replacing everything between `window.__demos=[];` and `const STORY=[`
therefore deletes the helper functions and leaves the previous unit's demos in place.
Symptom: every lab canvas blank, `window.__demos.length` equals old+new, and the
console says `runDemos is not defined`. The four splice points are: the `<nav>`
block, `<main>`, the `const STORY=[...]` array, and the region from the `DEMOS`
banner comment to `\n/* boot */`. Verify after splicing:
```
node -e "const h=require('fs').readFileSync('lecture.html','utf8');
 console.log('pushes', (h.match(/window.__demos.push/g)||[]).length);
 console.log('helpers', /function runDemos/.test(h));"
```

**A toy corpus can actively teach the OPPOSITE of the lesson.** The first N6 cat/dog
corpus paired `cat gets fed` with `dog gets walked`. To predict fed vs walked the model
*must* separate cat and dog, so `cos(cat,dog)` trained to **-0.305** and the narration
claiming they had been "placed together" was flatly contradicted by its own output. For
a generalisation demo the two words must (a) share many contexts, so the embeddings
converge, and (b) have the *test* context present for one and wholly absent for the
other, so nothing is leaked. After the redesign: `cos` positive on every seed,
`P(fed | the dog gets) = 0.997` at rank 1, from a corpus with no `dog gets` at all.
Always check the claim across 3 seeds before writing the prose around it.

**Compare like with like when counting parameters.** A window of N words predicting the
next word is an **(N+1)-gram**. Comparing an N=3 neural model against a *trigram* table
quietly hands the count table one word less context. Give both figures: 193,000x against
a trigram, 1.9e9 against the like-for-like 4-gram.

**Never assert a measured-sounding number you only constructed illustratively.** The N6
companion first claimed real embeddings put cat and dog at "cosine around 0.99". That
0.9975 came from four hand-written vectors in a verification script, not from any real
embedding. Softened to "sit close together"; the lab now prints its own measured cosine.

**Do not let the narration assert a rank the RNG decides.** The lab prints dog as cat's
nearest neighbour under one seed and 4th under another; both support the claim. Compute
and print the *actual* rank and the furthest word, and argue from "same side of the
space", not from "nearest".

## Traps found in N7

**The lecture template's demo block sits AFTER `const STORY`, and `runDemos` sits
BEFORE it.** Confirmed twice now. Splice exactly four regions and nothing else:
`<nav>`, `<main>`, the `const STORY=[...]` array, and the span from the `DEMOS` banner
comment to `\n/* boot */`. Replacing the span between `window.__demos=[];` and
`const STORY=[` deletes `runDemos`, `initTheme` and `initReveal`, and leaves the previous
unit's demos behind. Always assert after splicing:
`pushes == <your count>` and `/function runDemos/.test(html)`.

**`\hyperref[...]{text}` does not survive into the EPUB** — the link target is dropped and
`lint_epub.py` FAILS on "internal links resolve". Use `Section~\ref{...}` instead.

**A backtrace printed forwards but joined with `<-` is a contradiction.** The N7 lab page
printed `Det <- Noun <- Verb <- Prep (read right to left)`, which read right to left gives
the reversed answer. Print the walk reversed (`Prep <- Verb <- Noun <- Det`), then state
the result forwards. Read every generated narration against the thing it describes.

**`lint.py` counts a `<br>&bull;`-joined list as ONE sentence**, so bullet lists blow the
readability check and it FAILS rather than warns. Put a full stop at the end of every
bullet. Budget one readability pass per HTML artifact; target is under ~4% of sentences
over 28 words.

**Check the slides' arithmetic, and say so when it is wrong.** Slide 66's STOP column
prints a Prep value in the Noun row, and `P(STOP|Prep)=0` makes that path impossible.
Requiring STOP flips the answer from `Det Noun Verb Prep` to `Det Noun Verb Adv`. Both are
reproduced by brute force in the lab. Document the discrepancy and tell the student what
to write in an exam, rather than quietly copying the slide or quietly "fixing" it.

**`np.log10` fails on a large Python int** (`45**20`). Use `math.log10`.

**figstyle's `rbox` signature is `rbox(ax, x, y, w, h, TEXT, COLOUR, fs=...)`** — text
before colour, and it draws the label itself. Copy `_hdr.py` forward from the previous
unit rather than re-deriving it; a bare `exec(figstyle.py)` does not define `rbox`/`save`.

## Traps found in D2

**`\begin{document}` appears in the scaffold's HEADER COMMENT.** Splitting the template with
`s.index('\begin{document}')` truncates the preamble to ~1.3 KB and silently destroys the file.
Always use `rindex`.

**`build_unit.sh` takes three arguments** — `<unit-dir> <EPUB-NAME> <EPUB TITLE>` — and the dir
must be ABSOLUTE, since the script `cd`s to the skill folder first. Called with one argument it
exits silently with no output. `preflight.py` takes the unit DIRECTORY, not the .tex path.

**A simulation seed can disprove the lesson it was chosen to teach.** `greedy_trap(seed=0)` found
the *better* arm, so the "greedy gets stuck" narration would have contradicted its own output.
Fixed by measuring the RATE over 500 seeds (greedy is trapped 14% of the time on two arms, 0% at
ε=0.1) rather than showing one run. The honest number is also the better lesson: the trap is a
risk, not a certainty, and that is why you never argue from one seed. **Whenever a lab makes a
claim about a stochastic method, make it report a rate, not an anecdote.**

**Numpy `argmax` tie-breaking flatters greedy.** Always taking the lowest index acts as a mild
optimistic initialisation (greedy cycles through arms until one pays), lifting its plateau from
1.03 to a wrong-looking value. Break ties uniformly at random, as Sutton & Barto do.

**"Greedy is competitive at 100 steps" is false** and the lab's own output said so (greedy 1.100
vs ε=0.1's 1.124 at step 100). Greedy leads on average reward for only about **53 steps**.
Fixed by having the lab MEASURE the crossover from its own curves and print it, instead of the
prose asserting a step count. Where a number is computed on the page, never also hard-code it in
the prose: make the prose quote the computation.

**Name the curve when claiming a crossover.** ε=0.01 overtakes ε=0.1 on *average reward* around
step 1500–2000, but on *percentage optimal* it is still behind at step 6000 (84% vs 86%). Two
curves, two different answers; an unqualified "overtakes" is wrong on one of them.

## Traps found in D3 (multi-armed bandits II)

- **The sidebar brand block is not spliced.** `<div class="brand">` near line 249 carries
  the SOURCE unit's course, number and subtitle. Splicing nav/main/STORY/demos leaves it
  saying "NLP · Unit D2 — Neural Networks & XOR". It had been wrong in N7 and D2 too,
  unnoticed, because it is the one piece of the chrome nobody reads while testing.
  **Add it to the splice checklist and grep for the previous unit's title after assembling.**
- **A helper used by a `setupCanvas` draw function must be DECLARED ABOVE the
  `setupCanvas` call.** `setupCanvas` invokes drawFn immediately, so a `const` cache
  declared further down the closure is still in its temporal dead zone:
  `ReferenceError: Cannot access 'SWEEP' before initialization`, and the canvas silently
  renders without the line that needed it while the readout stays EMPTY. An empty
  `<pre class="readout">` is the signature of a throwing report(); check every readout has
  text, not just that every canvas has pixels.
- **A random walk sometimes wanders home.** The stationarity lab showed one drifting arm
  and concluded that the full-history average was worse — while its own numbers had the
  average CLOSER (error 0.1444 against alpha's 0.2633), because that seed's walk ended
  near where it began. Same class of error as D2's greedy-trap seed. Fixed by measuring
  300 runs per drift level and printing the sweep: 1/n's mean error grows with the drift
  (0.024 / 0.097 / 0.189 / 0.373 / 0.557 at drift 0 / 0.01 / 0.02 / 0.04 / 0.06) while
  alpha's barely moves (0.137 → 0.156), so they cross near drift 0.015.
- **State a per-run claim only if the per-run number supports it.** Even well past the
  crossover, constant alpha beats 1/n on only 60% of individual runs at drift 0.02 and
  83% at 0.06. "alpha wins" is a statement about the MEAN; say which.
- **Do not build a worked example out of a state the algorithm cannot reach.** The
  "unpulled arm" UCB case was `N=[5,3,0]`, while the narration said UCB tries every arm
  once before any arm twice — a state that rule can never produce. Changed to `N=[1,1,0]`,
  which is exactly what UCB holds on its third turn, so the example now demonstrates the
  convention instead of contradicting it.
- **Pandoc chokes on `\texorpdfstring` in a subsection title** (`unexpected ()` in
  body.tex) and produces no EPUB. Rename the subsection instead of inlining math in it.
- **matplotlib mathtext cannot span `\left[ ... \right]` across separate math segments.**
  Make the whole line one math expression.

## Traps found in D4 (finite MDPs)

- **`python3 -I` cannot import `_hdr`.** `-I` removes the script's own directory from
  `sys.path`, so every figure script fails with `ModuleNotFoundError: No module named
  '_hdr'`. Use plain `python3 figures/fNN_x.py`. (`-I` is for reading UNTRUSTED downloaded
  files, not for the unit's own scripts.)
- **The EPUB builder opens figures with PIL, so figures must be `.png`, not `.pdf`.**
  `save(fig, "f09.pdf")` compiles fine into the PDF and then kills the EPUB build with
  `PIL.UnidentifiedImageError`, AFTER the PDF has been produced and QA'd — so it looks like
  an EPUB problem. Every earlier unit saved `.png`; keep doing that, and reference
  `figures/fNN_x.png` in `\housefig`.
- **`new_unit.py` takes FIVE arguments:** `<SUBJ> <CODE> <slug> <session-number> "<Title>"`.
  With four it dies on an unpacking error.
- **A three-part `\begin{equation}` with two `=` signs overflows both the page and the EPUB
  column.** Split it into `align` with `\notag` on all but the last line; the build then
  reports no overfull hbox and no over-wide display.
- **`setupCanvas` calls its draw function IMMEDIATELY**, so any `const` the draw function
  reads must be declared ABOVE the `setupCanvas(...)` call in the same closure. Declaring a
  cache below it throws `Cannot access 'X' before initialization` — the canvas still paints
  most of its content, and the signature of the failure is an EMPTY `<pre class="readout">`.
  After assembling a lecture, assert that every readout has text, not only that every canvas
  has pixels.
- **Make an interactive's DEFAULT state reproduce the exam's own numbers.** The dynamics-table
  lab split the remaining probability 40/60 and so opened on 0.24/0.36 instead of the notes'
  0.20/0.40; the worked figures in the prose then did not match the panel beside them.
- **Say which quantity a hand check disagrees with.** Re-deriving a published value from its
  ROUNDED neighbours gives 0.675 where the exact linear solve gives 0.6731, and 8.83 where
  the exact value is 8.7893. Quote both and name the gap as rounding; that distinction is
  itself an exam answer (review Q14).
- **Verified against the notes:** every figure in the D4 chapter reproduced exactly, and the
  full 25-cell $v_\pi$ table and the $v_*$ table both match Sutton Figures 3.2 and 3.5 to one
  decimal. No slide errors found.

## Traps found in D5 (dynamic programming)

- **THE BIG ONE: a flashcard diagram needs a `<canvas class="fc-canvas" data-diagram="X">`
  INSIDE `.fc-back`.** Putting `data-diagram="X"` on the `<article>` does nothing — the
  renderer reads `$$('canvas.fc-canvas', backFace)`. Every DRL deck from D2 to D5 was built
  that way and **not one of their diagrams had ever rendered**, while `lint.py` passed
  10/10 because it does not check this. The NLP decks were all correct. Fixed in all four.
  The correct form is
  `<div class="diagram"><canvas class="fc-canvas" data-diagram="X" width="340" height="150"></canvas></div>`.
  **Verify flashcards by stepping through every card in the browser** and checking that each
  canvas inside `#faceBack` has painted pixels — a deck that lints clean can still be blank.
- **The flashcards template contains a SAMPLE `<article class="fc-card">` inside its
  explanatory HTML comment.** Splicing from the first match of `<article class="fc-card"`
  therefore starts inside the comment, swallows the `-->` and the `<div class="deck">`
  opener, and the page renders zero cards while the HTML still parses. **Find the comment's
  `-->` first, then the first article after it.**
- **Build an interactive's claim from its own measurement, then re-read it.** Three claims
  written from intuition were contradicted by the panel beside them: "needs about thirty
  sweeps" (measured 42), "drag the mean down by a factor of roughly n" (measured 183.8x at
  n=1000), and "watch the −5 turn half the grid negative" (it turns exactly 2 of 9 negative,
  and the real finding is far better: the random-policy grid is ANTISYMMETRIC, with three
  cells at exactly 0).
- **If a lab's dial changes nothing, measure a different quantity.** The GPI lab first
  measured "rounds to a stable policy" and reported 2 for every setting, because the race
  car's policy is optimal after one improvement. Measuring **backups to reach $10^{-6}$ of
  $v_*$** turned it into a genuine U-curve: 1264 backups at 1 sweep/round, 728 at 12, 744 at
  30 — and the explanation (the improvement step costs as much as a sweep, so improving
  every sweep doubles the bill) is a real lesson.
- **Check a cross-reference against the assembled page's own numbering.** "Chapter 03's
  second lab proves it" pointed at the section the sentence was already in.
- **Verified against the notes:** every number in the D5 chapter reproduced exactly — all
  three five-cell tables, the race-car $q$ values 10/11/10/−10, the three value-iteration
  sweeps, the in-place 2.9575, and all four $3\times3$ matrices. No slide errors found.
  Two things the notes understate: $V_{\pi_0} = (10,10)$ is EXACT, not "approximately"; and
  the published $k=3$ grid matrix is already $v_*$ — a fourth sweep changes nothing.

## Traps found in D6 (Monte Carlo, on-policy)

- **zsh's `echo` eats `\e`.** `echo '\end{document}' >> companion.tex` appended a literal
  ESC byte plus `nd{document}`. pdflatex still produced a PDF and preflight still passed, but
  the EPUB's XHTML was malformed and `lint_epub.py` reported `not well-formed (invalid token)`
  plus a dangling nav link. **Close the document with `printf '%s\n' '\end{document}'` or a
  heredoc, and check with `tail -c 40 companion.tex | od -c`.**
- **`rbox(..., fc=None)` does NOT mean "use the default".** It overrides `fc="white"` and
  matplotlib falls back to a dark fill, so coloured bold text lands on a dark blue box and is
  unreadable. Pass nothing, or `fc="white"`.
- **`rbox` centres its text vertically in the rectangle, so never draw other text inside the
  same rectangle.** Doing it in two figures produced titles overprinted by formulas. Give the
  box a short header only and put the rest below it.
- **Verified against the notes:** every number in the D6 chapter reproduced exactly — all four
  grid-prediction episodes and their running table, all five repeated-visit episodes with both
  first-visit AND every-visit (all ten averages), both control examples, and every review
  question with a numeric answer. No slide errors found.
- **An interactive can cross-check the notes from a different direction.** Lab 14 solves the
  line world's $\epsilon$-soft policy as a 2x2 linear system rather than sampling it; at
  $\epsilon = 0$ it returns $v(x) = 8.1$, which is exactly the notes' $G(x,\text{Right})$.
  That is a stronger check than reproducing the sampled numbers again.
- **When a lab shows $v$ and a neighbouring chapter shows $q$, say they are different
  quantities.** Lab 14 printed $v(x) = -2.63$ while chapter 09 printed $Q(x,R) = 7.59$ for the
  same state and policy; without the decomposition
  $v(x) = \pi(R|x)q(x,R) + \pi(L|x)q(x,L)$ it reads as a contradiction.
- **Flashcards: `grep -c` both markup forms before browser-verifying.** The D6 deck was built
  with the canvas inside `.fc-back` from the start (`article-attr: 0`), and stepping through
  all 41 cards confirmed 12 diagrams, 0 blank. The `#faceBack` clone means the DOM holds one
  more canvas than the deck does — that is not an orphan.

## Traps found in D7 (off-policy Monte Carlo)

- **Verified against the notes:** every number in the off-policy chapter reproduced exactly —
  $\rho_{0:2}=4.48$; all three episodes' returns and ratios; $V_{\rm OIS}=10.6960$ and
  $V_{\rm WIS}=3.8699$; the first/every-visit pair 4.5/3 and 2.5; the divergent series and its
  ratio 1.8; the incremental table landing on the batch average 4; both line-world episodes
  including $C(x,R)=1.25$, $W=1.5625$ at $(y,L)$ and the break; and review questions 4, 5, 10,
  11, 13 and 14. No slide errors found.
- **A simulated lab will contradict narration written before it ran, and the measurement is
  usually the better fact.** Three cases in one lab here. (1) "about half of all episodes are
  pure waste" measured 9.2% usable — because the $\rho=0$ test applies at *every* step, not
  just the first: $P(\text{usable}) = 0.05/0.55 = 1/11$. (2) "that spread is the infinite
  variance made visible" was written against a spread of 0.052 — tight, and undercutting the
  claim; the real finding is that all three runs sit *below* 1, because the mass that makes the
  estimator unbiased lives in trajectories 5000 episodes rarely contain. (3) "weighted IS barely
  moves" is weaker than the truth: it reads **exactly 1**, since every $\rho>0$ episode has
  $G=1$, so $\Sigma\rho G/\Sigma\rho = 1$ identically.
- **Never assert that two simulated means "agree" without the standard error.** The
  per-decision lab printed means differing by 0.142 and called them agreeing; with
  $\mathrm{sd}\approx 11.8$ at $N=4000$ that is 0.71 s.e., which *is* agreement — but only the
  s.e. line makes it an argument rather than an assertion. Print the gap, the s.e., and the
  ratio of the two.
- **A readout line built from an expression that collapses to the empty string prints nonsense.**
  One line (a) of the control-loop lab shipped as `G ← 0.9() ...` from a placeholder expression.
  Reading every readout in the browser caught it; no linter would.
- **Figures: the same two collisions recur.** A vertical arrow drawn between two boxes runs
  through any caption text sitting between them (move the arrow to the margin, not the text);
  and an annotation placed with `xytext` offsets collides with whatever is already at the
  destination — check the destination, not just the anchor.

## Traps found in D8 (temporal-difference learning)

- **Verified against the notes:** every number in the TD chapter reproduced exactly — the
  line-world propagation ($-50$ then $-22.5$), the random walk's $v_\pi = k/6$ and the
  $C\!\to\!B\!\to\!A$ episode moving only $V(A)$ to $0.45$, the certainty-equivalence
  $6/8 = 0.75$ with $V_{MC}(A)=0$ and $V_{TD}(A)=0.75$, the Sarsa and Q-learning
  illustrations, Expected Sarsa's $3.5$ and $1.86$, and review questions 3, 4, 5, 7, 12, 14,
  16, 19. No slide errors found.
- **A fact worth adding that the notes leave implicit:** for two iid $\mathcal{N}(0,\sigma^2)$
  errors, $\mathbb{E}[\max] = \sigma/\sqrt{\pi} \approx 0.5642\sigma$ exactly, and
  $P(\max > 0) = 3/4$. Both are reproduced by simulation here. Turning "the expected maximum
  can be positive" into a closed form is the difference between a hand-wave and a result.
- **Two labs on the same page must agree to the last digit.** Lab 14's spread control used
  `5 - sp*0.333`, giving a middle value of $2.003$ and an Expected Sarsa target of $3.15054$
  — while Lab 13, two sections above, printed the notes' $3.1500$. Use exact fractions
  (`sp/3`) in anything a reader will compare against another panel.
- **"The means agree" is only a finding if the two means were computed differently.** Lab 14
  compared the analytic mean against the analytic expectation — the same formula twice — and
  called the $0$ gap a result. The real comparison is the *sampled* mean against the exact
  one, with a standard error attached ($0.032$ at $0.0557$ s.e. $= 0.58$ s.e.).
- **A free PASS in an unfilled lab is worse than a FAIL.** Checks that test a module constant
  (`check("true value of A", WALK_TRUE[0], 1/6)`), or that recompute the answer inline instead
  of calling the student's function, pass with every TODO empty. Three more passed because the
  expected value *equalled the initial value* — the teaching point being that those entries do
  not move; gate those on the student's function having returned a trace. Target: 0 passed
  with nothing filled in.
- **The same figure collisions recur, and the same fixes work.** A vertical arrow between
  table rows lands on whatever text is in the destination column — move it to the margin
  (D7 f01, D8 f02). A waterfall drawn as a *stacked horizontal bar* is unreadable when any
  segment is negative: the labels overlap and the sign is invisible. Draw it as vertical bars
  with a running baseline and dotted connectors instead.
- **DRL runs to 16 sessions; D8 (session 9) ends "Topic 6" and tabular RL.** Session 10 begins
  function approximation. That is the natural boundary for a mid-semester kit.

## Traps found in U1–U2 (UDL: the map, and PCA)

- **A survey lecture still needs one verifiable spine.** UDL session 1 is slides of
  screenshots with no arithmetic in it. The unit only became teachable once it was built
  around a measurable claim: the histogram's $1/\sqrt{n}$ convergence and its collapse at
  about 14 binary pixels. Find the one computable thing in a survey and build on it.
- **Check a "shocking number" before shipping it.** A draft read "24 pixels already needs
  more samples than exist": $100 \times 2^{24} = 1.7$ billion, which plainly exists. The
  true, checkable statements are that $d = 14$ first exceeds ImageNet's 1,281,167 images,
  and $d = 21$ is where the *cells* first outnumber them. Compute the crossing; never
  estimate it in prose.
- **A demo can accidentally make its own point invisible.** The centring lab shifted the
  data along $(1,1)$ — which happened to lie near that dataset's true PC1, so the error
  read $2.27^\circ$ and looked harmless. Shifting perpendicular gave $89.66^\circ$ with a
  reported "99.96% explained variance". Choose the demo's parameters to *show* the effect,
  then say in the narration that the damage depends on them.
- **Pick worked examples with exact closed forms, by search.** Rather than inventing a
  covariance matrix and getting $\lambda = 7.959\ldots$, enumerate small symmetric integer
  matrices until one has distinct integer eigenvalues. $C = [[2,0,2],[0,4,3],[2,3,8]]$ gives
  $\lambda = 10, 3, 1$ with eigenvectors $(1,2,4)$, $(-2,3,-1)$, $(2,1,-1)$ and
  char. poly $(\lambda-10)(\lambda-3)(\lambda-1)$ — every step hand-checkable.
- **Two labs on one page must agree with the companion to the last digit.** U2's Lab 14
  analogue: a spread control using `0.333` instead of `1/3` made one panel read $3.15054$
  where another read $3.1500$.
- **When a demo promises a failure, make the failure actually happen.** The lab narrated
  "the covariance route returns a negative variance", but scaled-Gaussian data stayed
  well-conditioned even at $\kappa = 10^{10}$. The failure needs *collinear* columns: the
  Läuchli matrix $[[1,1,1],[\varepsilon I]]$, whose small eigenvalues are exactly
  $\varepsilon^2$, gives $-5.48\times10^{-16}$ from NumPy at $\varepsilon = 10^{-8}$.
  Note that the *particular* wrong answer is solver-dependent — the JS Jacobi routine
  returns exactly $0$ — so narrate the class of failure, not one solver's output.
- **Question a slide's hand-wave before repeating it.** The slides call incremental PCA
  "approximate" without saying why, and the natural reading — that batching loses
  information — is wrong. Batched covariance accumulation is exact to $10^{-6}$ degrees
  at any batch size; the error is entirely from *truncating* to the top $k$ between
  batches. The correction is worth more than the restatement.
- **Default a control to a value that shows the effect.** The incremental-PCA lab defaulted
  to keeping 3 of 3 directions, so it truncated nothing and read "exact" on load. Keeping
  2 of 3 shows the contrast immediately.

## Traps found in U3 (Kernel PCA, ICA, CCA, LLE)

- **Check the helper signature before writing 13 of them.** The flashcard template
  calls each diagram as `name(ctx, w, h)` via `setupCanvas` — the context is passed
  in. Writing them as `name(x){const c=cv(x)...}` made all 13 throw silently and paint
  nothing. Read one existing function in the template before writing new ones.
- **The deck's canvases are painted only inside `#faceBack`.** A document-wide
  `querySelectorAll('canvas.fc-canvas')` check is weak, because the canvases inside the
  hidden `<article>` elements are never painted and the clone in the visible face is.
  The honest check steps through every card with `#nextBtn` and inspects
  `#faceBack canvas` each time.
- **The lecture splice drops the `const DIAGRAMS={` wrapper.** It replaces the whole
  statement, so the file it reads must be a bare body; if it is, the script has to put
  `const DIAGRAMS={` and `};` back. Check `grep -c 'const DIAGRAMS={'` on the output.
- **`\mat`, `\vec`, `\E`, `\var`, `\cov`, `\corr`, `\sd`, `\tr` are NOT defined** by the
  house preamble, which supplies only `\titlebanner`, `\housefig`, `\vocab`,
  `\CourseShort`, `\LectureTitle`, `\SessionNo`. Use `\mathbf{}` and `\operatorname{}`,
  as U2 does. 233 undefined control sequences and 67 unrendered EPUB formulas came from
  this alone.
- **`awk '/\\begin{document}/{exit}'` truncates at a COMMENT.** The scaffold's header
  comment mentions `\begin{document}` around line 30, so the preamble was cut to 40
  lines. The scaffold is exactly 269 lines ending in `\begin{document}`: use
  `head -269`, or match `^\\begin{document}` anchored.
- **A demo whose control does nothing is worse than no control.** The first centring
  demo offered a "shift the cloud" slider, but RBF depends only on distances, so
  nothing moved — and the narration had to admit it. Replaced with a γ slider, which
  shows a real relationship: the centring penalty runs 10.54× at γ=0.02 down to 1.10×
  at γ=2.0, because mean(K) falls from 0.832 to 0.070.
- **Sample size changes the number the narration quotes.** The lecture's centring demo
  at n=90 read 28.06/14.23 where the companion said 62.73/29.56 at n=200; the
  kernel-PCA demo at n=120 reported linear-PCA separation 0.345 where the truth is
  ~0.005, because the class-mean difference is ~1/√n of noise. Either match the sample
  size, or compute the quiet number on a bigger sample and say so.
- **JS and NumPy draw different random numbers.** A table labelled "measured on this
  same data" beside a live JS panel is false. Label it "an independent draw of the same
  construction, so expect agreement to about 2%".
- **A demo can start already at the answer.** FastICA from `w=(1,0)` gave correlations
  of 0.993/0.991 at ZERO iterations, making the narration "both are middling, drag the
  slider" a lie. Starting at 45° gives 0.62/0.78 at zero and 1.000/0.9999 at twelve.
- **Ask whether a failure is binary or a matter of degree.** LLE's short-circuiting was
  flagged whenever one bad edge existed, so k=8 (which scores 0.9987) got the collapse
  warning. The fraction is what matters: 0.5% at k=4, 3.0% at k=8, 6.6% at k=12,
  14.7% at k=20, 29% at k=40 — and LLE tolerates a few per cent.
- **`check(cond)` written as `cond is True` rejects every NumPy comparison**, because
  `np.float64(3) > 2` is `np.True_`, not `True`. 12 of 31 solved checks failed for this
  alone. Use `cond is not None and bool(cond)`.
- **A check that tests the harness rather than the student is a free PASS.** "Linear
  PCA separates these circles not at all" passed with every TODO empty, because it was
  computed with NumPy directly. Fold such facts into a comparison that consumes the
  student's function, or print them without checking.
- **Console errors tagged "(from an earlier page load)" are stale.** N6 and D3 appeared
  to have `runDemos is not defined` and `SWEEP before initialization`; loading each
  directly showed 0 errors and every canvas painted. Re-load the page before believing
  the buffer.
- **The slides' own abbreviation collides.** "CCA" is Canonical Correlation Analysis on
  the agenda and Curvilinear Component Analysis under "Limitations of PCA". Say which.

## Traps found in U4 (UDL: Autoencoders)

**A narration that asserts a conclusion will eventually contradict its own
number.** The "same subspace, different basis" panel printed
`|cos(AE col 1, PC1)| = 0.999213` directly above the sentence "it is MORE
ALIGNED WITH THE SECOND component". The prose had been hard-coded from the
NumPy run (0.664/0.748), which used different data; the JS run happened to land
near PC1. The fix was not to re-word it but to **change what the panel
measures**: five random restarts on the same data, showing |cos with PC1|
scattering from 0.293 to 0.993 while every principal angle stays at 1e-6
degrees. A claim that varies by seed must be *demonstrated as varying*, never
asserted from one draw. Any superlative in a narration ("more", "nearly",
"largest") must be computed from the array, not typed.

**`findIndex(x => x.p === lo)` for "nearly PC1" names the LEAST aligned run.**
Introduced while fixing the trap above. When min and max both appear in a
sentence, read the sentence back against which variable is which.

**The companion and the lab must use the same normalisation.** The lab's `mse`
was the *sum* of squared errors per sample averaged over samples; the
companion's verification used `.mean()` over all elements. For 20-dimensional
data that is a factor of **20**, so the lab printed 1.7306 where the companion
said 0.085275. Both were right and they looked like a contradiction. Fix the
lab to per-element and then **re-measure the companion from the lab's own run**
(0.086528 / 0.054415 / 0.003003, and 36% became 37%) -- the student runs the
lab, so the lab is the source of truth.

**A dict keyed by layer name silently drops a repeated layer.** Both pooling
layers are called `MaxPool((2,2))`, so `{s[0]: s[1] for s in sh}` kept only the
second and the check for "the first pool gives 14x14x32" failed against the
correct answer. Key architecture walks **by index**.

**A slider defaulted to the one value where it does nothing.** The denoising
panel opened at sigma=0, where the "plain" and "denoising" rows are the same
model by definition, so it opened showing two identical numbers. Default to a
value that shows the effect (0.6) -- the same lesson as U2's Lab 12.

**A lazily-filled table hides the point it exists to make.** The overcomplete
panel showed one measured row and seven "(drag to it)", so the trap -- perfect
reconstruction of pure noise -- was invisible until the reader happened to drag
far enough. Precompute the whole table on load (cheaper training steps if
needed) and mark the reader's position in it.

**A demo and the companion must describe the SAME object.** The helix panel
read 60.2% unexplained where the companion says 49%, because the demo used 1.5
turns and a doubled z-scale. Not a contradiction in fact, but the student sees
two numbers for "the helix". Match the parameterisation, then the panel reads
49.0% and agrees exactly.

**The slides' claim "a linear autoencoder is equivalent to PCA" needs a
qualifier, and the right tool for showing it is principal angles.** Same error
to 2.8e-17 and same subspace to 1e-6 degrees; non-orthogonal, unordered basis.
The reason is the symmetry `We Wd = (We A)(A^-1 Wd)`, which the loss cannot see.

**A figure contained two values I had invented rather than measured** (0.481,
0.268 for hidden=4, 6). Measured: 0.409417, 0.187773. Every number in a figure
goes through the same verification as every number in the prose.

## Traps found in U5 (UDL: Sparse Autoencoders and the KL Penalty)

**The biggest finding came from asking whether the method does what its name
implies.** The slides present the KL penalty as the sparse autoencoder's answer
to the overcomplete problem. Measured on 300 points of pure 8-D noise with a
16-unit code: mean activation falls from 0.4962 to 0.2000 exactly as promised,
but the **per-unit standard deviation stays at ~0.15 at every beta** and pure
noise is still reconstructed at 0.000439. Freezing every unit at its mean sends
the error to 1.000000 (the total variance), proving the units were fully in use.
A KL penalty on the mean activation **relocates where each sigmoid sits; it does
not close a channel**. A hard top-k constraint does: 0.277 at k=2 against
0.00179 for any beta. Always ask what a method constrains, then measure whether
that is the same as what you wanted constrained.

**A table labelled "step n" that reports the value BEFORE step n.** The
verification loop recorded `r = h.mean()` and *then* updated, so the companion's
convergence table read "step 1 -> 0.516611", which is the starting value. The
lecture, written later and independently, computed after-n-steps and read
0.513119. Two artefacts of the same unit disagreed. The lecture was right;
the companion was relabelled "after n steps" and its numbers replaced.
When a loop records and updates, say explicitly which side of the update the
record is on.

**KL produces no dead units and that is a measurable, teachable contrast.**
L1 at beta=3 left 13-15 of 24 units dead (mean activation under 0.02, never
recovering). KL left **zero**, even at beta=200 where the quietest unit still
sat at 0.1918. The cause is the `-rho/rho_hat` term, which diverges as
rho_hat -> 0, so KL punishes a unit for being too quiet as hard as for being
too loud. Finding this required running the comparison rather than repeating
the usual "both encourage sparsity".

**The EPUB linter wants tables of four columns or fewer.** Three tables needed
narrowing: merge two label columns into one (`KL, beta=0.5`), pair coordinates
(`(x1, x2)` instead of separate columns), or drop the column that was only
there for symmetry (the squared penalty's *value*, when the *gradient* was the
point). None lost information.

**A lecture panel running a smaller simulation than the companion must say so.**
The JS L1-vs-KL demo uses 200/10/20 where the companion used 600/16/24, so it
reads 13 dead units where the companion says 15. Same pattern, different
digits. Labelled explicitly -- the same fix U3 needed.

**`\S` is on the pandoc drop-list.** `\S14.2.1` in a reading list silently
risks vanishing from the EPUB. Write "section 14.2.1".

## Traps found in U6 (UDL: Likelihood-Based Models and Autoregressive Factorisation)

**The best finding came from asking what the method does NOT buy.** The slides
present the chain rule as the thing that makes high-dimensional density
estimation tractable. Counting the parameters shows it buys *nothing*:
unrestricted conditionals need `1+2+4+...+2^(D-1) = 2^D - 1`, exactly the size
of the full joint table. The chain rule is a reparameterisation; the saving
comes from restricting (first-order Markov, `2D-1`) or sharing (one network,
O(1) in D) the conditionals. Verify a claimed saving by counting, not by
assuming the slide's framing.

**A narration asserted a catastrophe the panel could not show.** The lecture's
mixture panel said "compare with the previous panel, where 16 bins already
scored +infinity". Measured on that panel's own data, 16 bins scored a *finite*
-0.3004 — one empty bin existed but no test point landed in it. 12 bins and
20 bins both scored +infinity. **Fixed by making the panel compute the
histogram comparison live** (9 bin settings, 6 of them infinite) instead of
asserting it, and by teaching the real behaviour in the histogram panel: an
empty bin is a loaded gun, and the catastrophe is near-certain rather than
triggered at a threshold. The honest version is the better teaching point.

**A check passed with every TODO still empty.** The lab's last check was
`check(..., 28*28 == 784)` — a constant, independent of student code, so the
unfilled lab scored 1/16 instead of 0/16. Replaced with ancestral sampling run
through the student's own `inverse_cdf_sample`, which reproduces the toy
model's joint to 0.0020. **Always run the unfilled lab and require zero
passes**; any check that passes is a check that tests nothing.

**`np.searchsorted` can index past the end.** `F[-1]` comes out a hair below
1.0 in floating point, so a uniform very close to 1 returns `len(p)`, and the
lab crashed with `IndexError` only on the *solution* path (40,000 draws).
Clip to `[0, len(p)-1]`, and say so in the docstring — it is a real detail, not
a nuisance.

**Figure orientation can invert a figure's meaning.** `invert_yaxis()` on an
NLL plot put "+infinity" at the TOP, where the eye reads "better". Removed the
inversion and sent the +infinity arrows upward off the top of the natural axis.

**An over-rich family is still worth showing.** The mixture panel at K=8 (23
parameters) scores 0.0127 from the floor against K=2's 0.0069 — worse, but
still finite everywhere. Together with the single Gaussian at -0.1143, that
makes the point properly: too simple fails, too rich costs, and neither fails
the way a histogram does.

**Splitting a session is sometimes the honest call.** Session 4-5 is 81 slides.
It became U6 (likelihood, MLE, the chain rule, RNNs) and U7 (masking-based
models), because the two halves answer different questions and one unit of 81
slides is not study-able.

## Traps found in U7 (UDL: Masking-Based Autoregressive Models)

**THE BIG ONE: flashcard diagram canvases are NOT 340x150.** The deck sizes
each canvas from the room left over after the card's text, so the same diagram
gets 188x83 on one card and 607x268 on another, and the size also moves with
the viewport. Diagrams drawn with hard-coded coordinates are silently clipped;
one (`jac`) came out **completely blank** because its drawing began at x=96 on
a canvas 145 wide. "Painted" is not the same as "fits".

The fix, applied to all nine U7 diagrams: author on a nominal 340x150 grid and
begin every diagram function with

```js
var _d=Math.max(1,window.devicePixelRatio||1),_s=Math.min(w/340,h/150);
g.setTransform(_d*_s,0,0,_d*_s,_d*(w-340*_s)/2,_d*(h-150*_s)/2);
w=340;h=150;
```

**`setTransform` wipes the dpr scale the template already applied.** The
template's `setupCanvas` does `ctx.setTransform(dpr,0,0,dpr,0,0)` and then calls
`drawFn(ctx, cssW, cssH)`. A plain `setTransform(_s,...)` destroys that, and
everything renders at half size on a retina display — ink filled only ~50% of
each canvas. Multiply the dpr back in, as above; the form is absolute, so it is
also safe against a `redraw` that does not reset the matrix.

**Verify geometry, not just non-blankness.** The check that caught all of this
scans the pixels for the ink's bounding box and compares it with the canvas:

```js
// flag if ink touches any edge (clipped) or fills <50% (too small)
```

**Check the cards at 375px, not just desktop.** Two cards overflowed
horizontally on a phone and neither did at 1280. The `lint.py` "long tokens"
warning points at raw LaTeX source and fires even when MathJax lays it out
fine — the browser measurement (`scrollWidth > clientWidth`) is the ground
truth. Naming a sub-expression (\(F_k(x)=\sigma((x-\mu_k)/s_k)\), then
\(P(v)=\sum_k\pi_k[F_k(v^+)-F_k(v^-)]\)) fixed the width and read better.

**A greedy fit is not a fit.** The mixture-of-logistics panel used greedy peak
picking with a subtract-and-repeat step; at K=3 it placed two components at
mu=104 and missed the third bump at 205 entirely, reporting KL 0.18. Replaced
with weighted EM over the histogram: K=3 now recovers 104.1, 157.6, 203.5 and
the KL falls 0.263 / 0.029 / 0.0088 / 0.0061 / 0.0016 for K = 1, 2, 3, 5, 10.
**If a panel claims to fit something, run a real fitting algorithm**, and state
the ground truth in the narration ("the data has three bumps, at 104, 158 and
205 -- check whether the fit found them") so the panel verifies itself.

**A logistic's SD is s*pi/sqrt(3), not s.** A figure overlaid a mixture of
logistics on a Gaussian-shaped histogram using the Gaussian sigmas as logistic
scales, drawing a curve ~1.8x too wide. Convert: `s = sigma*sqrt(3)/pi`.

**A simulation that leaks is a wrong simulation, not a wrong architecture.**
The first attempt at the two-stream reachable set reported 1, 3, 5, 9, 13
future pixels leaking in -- which would make Gated PixelCNN invalid. The bug
was mine (mutating the vertical set inside the loop over the horizontal set).
Rewritten as a direct set construction: 0 blind, 0 leaked, at every depth.
**Always measure leakage as well as coverage** -- it is the check that tells
you which of the two is broken.

**Separate "outside the receptive field" from "blind spot".** The first
blind-spot figure painted every unreached causal pixel amber, including the
whole border, which conflated a small field with a genuine hole. Restrict the
amber to the reachable set's own bounding box and use pale grey outside it.

**Another free-passing check.** `check(..., 28*28 == 784)` tests a constant;
the unfilled lab scored 1/21 rather than 0/21. Replaced with a check that runs
the student's own code. Run the unfilled lab every time and require **zero**.

**The shell safety check can block a heredoc that writes a file**, if the
command interpolates a shell variable it cannot resolve (`cat > $S/body.tex`).
Write the absolute path instead; nothing about the content was the problem.

## The flashcard diagram bug that was in EVERY unit (found after U7)

**`.flashcard.flipped .fc-back{display:flex}` is a DESCENDANT selector, and
the class `fc-back` names two different things**: the card's back FACE
(`<div class="fc-face fc-back" id="faceBack">`) and, inside it, the back's
CONTENT (`<div class="fc-back">` in each `<article class="fc-card">`). So the
rule hit the content div as well and made it a flex **row**. The answer's
paragraphs and the `.diagram` then sat side by side, and the diagram was
squeezed into whatever was left -- **32px of 469 on a D5 card**. Measured
canvases came out 23 to 130 CSS px wide instead of 340. This was true of
every deck, in all four subjects, from the first unit onward.

The fix, applied to all 22 units and to the skill's own
`templates/flashcards.html`, is to scope the three face rules to the face:

```css
.fc-face.fc-back{display:none;border-color:rgba(56,240,216,.35)}
.flashcard.flipped .fc-face.fc-front{display:none}
.flashcard.flipped .fc-face.fc-back{display:flex}
```

After it every diagram gets its full 340px and the whole corpus measures
clean: 0 blank, 0 clipped, 0 errors.

**How it stayed hidden.** The earlier "is the canvas blank?" check passes on
a diagram squeezed to 32px -- it has ink, so it is not blank. Only measuring
the canvas's SIZE alongside its ink exposed it. Check that a diagram is the
size it should be, not merely that something was drawn.

**Three wrong turns on the way, each worth not repeating:**

1. *A fixed-box fit.* Injecting a `setTransform` that scales a 340x150 design
   box into the real canvas. It helped, but it treats the symptom; and a
   plain `setTransform(_s,...)` **wipes the dpr scale the template already
   applied** in `setupCanvas`, so everything drew at half size on a retina
   display. Any transform you inject must multiply the dpr back in.
2. *An auto-fit that measures the ink.* Rendering each diagram once offscreen
   to find its true bounding box, then fitting that. More general, still the
   wrong layer, and it made a unit look worse because the real problem was
   upstream.
3. *Repainting on `requestAnimationFrame` after a flip.* The back face is
   rotated in 3D, so **`getBoundingClientRect()` returns its PROJECTED
   width** -- about zero mid-flip. Repainting then sized canvases at 1 to
   11px. Use `offsetWidth` or a `ResizeObserver`'s `contentRect`, which
   report the layout box and ignore transforms.

**Worth keeping anyway**, now that the layout is right: the decks repaint
through a `ResizeObserver` instead of once at render time, because
`setupCanvas` ran before `MathJax.typesetPromise` resolved -- and typesetting
changes the card's height, hence the room left for the canvas. A diagram
painted before typesetting is sized from a stale layout.

**Authored overflow is a separate bug from clipping.** Three diagrams drew
outside their own box: D5 `gpi` (slopes so steep the staircase left the top
-- `H - A(x)` went to -52), and D7 `vqstart` and `suffix` (text placed at
`H*1.04` and `H*1.0`, i.e. at or below the bottom edge). Grep new diagrams
for `H*1.`/`W*1.` and check that computed coordinates stay in range.

## Traps found in A2 (ACI: Intelligent Agents and Environments)

**A narration that promises a trend the simulation does not produce.** The
"two escapes" panel said "push the world size up and watch what happens to the
randomised agent" — and at the default 400 steps the randomised agent scored
10.000 out of 10 at every world size, exactly tying the model-based agent. The
prose promised a degradation the numbers refused to show.

The cause was a real piece of mathematics I had not thought through: a random
walk needs about `n·H(n)` steps to visit all n squares (the coupon-collector
number — 29.3 for n=10), while the model-based agent needs at most `2n`. With a
budget of 400 steps, luck has all the time it wants. The gap only appears when
the budget is **tight relative to the world size**.

The fix was not to delete the claim but to make the panel compute
`n·H(n)` itself and then say which regime it is in: gap showing, or "no gap,
and that is honest — 400 steps is far more than the 29 a random walk needs
here; to see the difference, set 10 squares and 30 steps." Verified in both
regimes: at 30 steps, 9.669 vs 10.000; at 400, 0.000 apart.

**Lesson: when a panel's prose promises a trend, make the panel test for the
trend and say so when it is absent.** A narration that is true only at settings
the reader has to guess is a narration that is wrong at the default.

**Two independent implementations of the same experiment will not match.** The
lab's bandit draws `rnd.random()` for the epsilon test on every step, including
when epsilon is 0; my earlier verification script skipped that draw for the
greedy arm. Same algorithm, different random stream, different answer (235.53
vs 236.21). The lab's version is the better design — both arms consume the
identical stream, so the comparison is fair — so the companion was corrected to
the lab's number, not the other way round. The lecture panel uses xorshift and
300 runs and gets different figures again; rather than hide that, the panel now
says so and points out that the GAP, not the exact figure, is the result.

**`new_unit.py` still leaves `lab/` empty and `figures/` without `_hdr.py`.**
Copy `_hdr.py` forward from the previous unit every time.

## Traps found in A4 (ACI: Informed Search, Heuristics and A*)

**The lecture-shell fragments carry their own wrappers.** `nav.html` must
include the opening `<nav class="toc" id="toc">` AND the closing `</nav>`;
`story.js` must include `const STORY=[` … `];`. The splice cuts from the
opening marker to the closing one inclusive, so a fragment without them
silently deletes the wrapper. Symptom: the page renders, every demo works,
and `document.querySelectorAll('#toc a').length` is 0. Step 4 of the splice
then fails outright with `ValueError: substring not found` on
`const STORY=[`, because step 3 removed it. Copy the previous unit's
fragments and edit them rather than writing them from scratch.

**Check a claimed break point by actually stepping over it.** Two panels in
A4 asserted where behaviour flips — "the break point is h(A) = 3" and "the
crossover is at h(3) = 40". Driving the sliders to both sides showed the
first exactly right and the second off by a tie: at h(3) = 40 the two nodes
tie on f and the tie breaks toward the node listed first, so the old answer
SURVIVES at 40 and flips just above. A tie is not a crossover. Say which
side the tie falls on, and name two settings the reader can type in.

**An inadmissibility demo needs the goal reachable two ways.** The first
attempt put the bad heuristic on a node that A* expanded anyway, so both
heuristics returned the optimum and the section contradicted itself. It only
bites when the inflated h is on the node ON the optimal path, and a worse
goal edge is directly available from the start: S→A→G at 1+1 against S→G at
3, with h(A) = 100. Then f(A) = 101 > f(G) = 3 and A* commits to the bad
edge — while expanding FEWER nodes, which is the honest statement of the
trade.

**Verify the slides against the definition, not only against each other.**
A4's slide 49 marks arc 5→1 inconsistent by writing "190 ≤ 155", dropping
the h(j) term from the rule printed one line below it. Recomputing by the
stated rule gives 190 ≤ 155 + 80 = 235, so the arc is consistent. Where a
worked row and the rule on the same slide disagree, follow the rule, put a
`watchout` in the companion, and give the lecture a panel that runs the
check both ways so the student sees the discrepancy rather than being told
about it.

## Traps found in ACI A6–A8 (local search, beam, genetic algorithms)

**A lecture panel that computes its own statistic must use a sample big
enough to match the companion, or say out loud that it is smaller.** A6's
success-rate panel defaulted to 400 random starts and printed 17.3% beside a
companion that says 14.6%. Raising the default to 800 made them agree
exactly — and the fix was not just the number: the panel now has a paragraph
on sampling noise, because the reader will drag the slider to 100 and see
something different again.

**Never let a figure carry a number that was not measured.** A8's
`f03_mutation_matters` right panel shipped with an invented diversity curve
that merely "looked right". It was replaced by a `trace.py` averaging ten
seeds. Write the measuring script even when you are confident.

**An arrow in a figure asserts a mapping — check the mapping is real.**
A8's `f02_slide_generation` drew one arrow per row from the population to
the children, implying B1 → child 1. The actual pairing was ⟨B4,B1⟩ and
⟨B1,B3⟩. Per-row arrows were replaced with pairing brackets, and kept only
for the mutation column, where the mapping genuinely is one-to-one.

**When a panel asserts a tendency, make it COUNT, not claim.** A7's beam
panel said "the pool often drops below k" while both its own columns read
"4 of 4". It now records `new Set(...).size` each step and prints
"steps where the pool held fewer than k distinct states: n of m".

**A measured 0% on a small sample is a claim about your sample.** A8 said
"with no mutation nothing is EVER solved" on the strength of 120 trials.
Six hundred trials found 1 in 600 — from a lucky *initial population*, not
from searching. The whole mutation section had to be rewritten around the
mechanism rather than the rate, and the same 600-trial run flattened a
"narrow useful band" that had been mostly noise. **Before writing "never"
or "always" from a simulation, re-run it with 5× the trials.**

**Read what the algorithm actually does, not only what the slides narrate.**
The biggest finding in A8 — that the textbook GA throws its best individual
away every generation, losing ground in 99.7% of runs, and that one line of
elitism takes 8-queens from 7.7% to 29.0% — is nowhere in the slides. It
surfaced from driving the unit's own live demo (p_mut = 0, run 200, then
raise p_mut) and noticing the best fitness *fall*. **Drive your own demo
like a student would and watch for numbers that move the wrong way.**

**And check the price of your own fix before recommending it.** Elitism also
costs diversity (16.9 → 13.9 distinct of 20 at generation 60, over 40
seeds). That was measured before the sentence was written.

## Traps caught in A9 and A10

- **A probe that reads a flashcard's back-face canvas must FLIP the card
  first.** The back canvas is painted on flip. A probe that only clicks
  `#nextBtn` reports every diagram blank — a bug in the probe, not the deck.
  A9's probe passed by luck of ordering; A10's did not.
- **Never reuse one RNG stream across the "seeds" of a live JS simulation.**
  A10's credit panel shared a single xorshift across 120 trials and reported
  a blueprint correlation of 0.629 against the companion's measured 0.735.
  Reseeding per trial gave 0.722. If a panel's number disagrees with the
  companion's by more than noise, suspect the panel.
- **Write the narration AFTER reading the table, never before.** A10's first
  comparison run concluded "the gap closes and reverses as the budget grows"
  while its own table showed the opposite at every row. The sentence had been
  written from expectation.
- **A ceiling that the data exceeds means you are plotting the wrong
  quantity.** A10 recorded the noisy *observation* of the best genome rather
  than its true fitness, so bars rose above the theoretical maximum.
- **Check whether your benchmark can even show the effect.** A10's first
  comparison used an additively separable fitness on 20,736 candidates — a
  space small enough to search exhaustively, so the decomposition had nothing
  to factorize and lost everywhere. Scaling to 10^14 and 10^27 produced the
  real finding.
- **Sweep the parameter your explanation depends on.** A10's "one blueprint
  but four modules" story predicted a gap; sweeping the node count showed the
  two correlations CROSS OVER (at 1 node the module is read better), which is
  a sharper and more correct statement of the same mechanism.
- **Disclose dropped runs.** A10's blueprint correlation excludes runs that
  never saw 3 distinct blueprints — the noisiest ones — so the figure
  flatters. Say so.
- **A9: the usual one-line explanation of evaporation is half wrong.**
  Measured over 200 iterations, rho=0 gives the FLATTEST pheromone ratio
  (1.83) not the sharpest, because every edge accumulates a common baseline.
  Check the direction of an effect before repeating the standard story.

## Traps caught in A11

**Drop an unsound experiment rather than ship a half-right one.** A11's
depth-vs-noise table was computed by a function that, at the cutoff depth,
called the *true* minimax of the whole remaining subtree and then added one
noise term — so "cutting off at depth d" was evaluating perfectly below the
cutoff. The numbers it produced were essentially flat across depth, and two
successive narrations of them (first "deeper search recovers the right
move", then "deeper search often increases regret") both overstated what a
broken measurement could support. The fix was not a better narration. It
was deleting the experiment and stating the depth-limit trade qualitatively,
as the slides do, with no invented measurement behind it. **A measurement
you cannot defend is worse than no measurement, because it reads as
evidence.**

**A toggle that mutates shared state will contaminate every table in the
panel.** A11's castle panel has an "inflate M2" button and, further down,
a 625-weighting sensitivity sweep. Both went through the same `solve()`,
which read the `inflate` flag from the enclosing scope — so turning the
toggle on silently changed the sweep from 76.5/14.3/9.1 to 85.5/8.5/6.0 and
the headline figure from 16.5% to 10.9%, contradicting the companion. The
browser probe caught it only because it happened to read the sweep *after*
clicking the toggle. **Pass the flag explicitly and pin it `false` for any
table that is about something else**, and when a panel has both a toggle and
a sweep, probe the sweep in both toggle states and assert the strings are
identical.

**Reconstruct, do not guess, when a slide's extraction is jumbled.** Slide
20's tree came out of the PPTX with its labels unordered. Counting the
backed-up values (15 = 8+4+2+1) fixed the shape, and matching the *multiset*
of those values against every MAX/MIN level assignment left exactly one fit.
That is a check, not an assumption — and it is worth doing, because the
alternating-levels convention is not actually forced by the notation.

**Find the exercise the slides set and never solve.** A11's castle battle
turns out to be a *tie* (two moves both guarantee 18) that the slides never
state. It also fails to test the lesson it follows: the biggest leaf sits
under one of the optimal moves, so a student chasing it gets the right
answer by the wrong route — the same structure as the +5 example two slides
earlier. And the answer is fragile: across 625 integer weightings the
slides' move is best in only 76.5%. **Solve every unsolved exercise, then
ask what it fails to test and whether its answer survives its own
assumptions.**

## The lecture-layout bug that was in EVERY unit (found while building ML M1)

**`.shell` is `grid-template-columns:288px 1fr` with default auto-flow, and
nothing pinned the children to columns.** So the grid filled column 1, then
column 2, then column 1 again: the sidebar took (row 1, col 1), the first
section took (row 1, col 2), and then **every second section landed in the
288px sidebar column**. With `section{padding:64px 56px}` that leaves 176px of
content, and `setupCanvas` sized those canvases to 176px instead of 640px.

Half the interactive panels in all 33 units were rendering at 27% width.

The fix, applied to all 34 lecture pages and to the skill's own
`templates/lecture.html`:

```css
.shell>.sidebar{grid-column:1}
.shell>section{grid-column:2}
```

**How it stayed hidden, and it is the same way as the flashcard bug.** Every
earlier browser check asked "did this canvas paint?" — and these canvases did
paint. They had ink. They were simply painted into a box a quarter of the
intended width. *Checking for ink does not check for size.* The probe that
finds it is one line:

```js
[...document.querySelectorAll('canvas')].filter(c=>c.getBoundingClientRect().width<560)
```

It also hid behind the preview pane being narrow: at a ~400px viewport every
canvas is small, so nothing looks anomalous. Verify lecture pages at a desktop
viewport (`resize_window` to 1280x900) before believing any width.

**The general lesson, now paid for twice:** when a layout bug makes something
*smaller* rather than *absent*, every presence check passes. Assert the
expected size, not merely that something is there.
