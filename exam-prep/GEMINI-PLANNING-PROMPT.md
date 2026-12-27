# Prompt to paste into Gemini (or any assistant) to build the daily calendar

Everything Gemini needs is in the block below. Copy from `---BEGIN---` to
`---END---` and paste it as a single message.

---BEGIN---

You are helping me build a day-by-day study calendar for four university
exams. Produce a schedule, not a pep talk. Be concrete and realistic, and
tell me plainly if what I am asking for does not fit in the time available.

## My situation

- **Today is 14 December 2026.**
- I work a full-time job alongside this masters. Work is light at the
  moment, so I can give study **4–6 hours a day**, but I need it **broken
  into chunks across the day** — roughly: an early block before work, one or
  two blocks during the working day, and an evening block. No single
  4-hour sitting.
- I want to be prepared, not overwhelmed. If the plan is impossible, say so
  and tell me what to cut.

## The exams, in order

| Exam | Date | Days from today |
|---|---|---|
| NLP | 26 December 2026 | 12 |
| DRL | 27 December 2026 | 13 |
| UDL | 2 January 2027 | 19 |
| ACI | 3 January 2027 | 20 |

Note that the exams come in two tight pairs: NLP and DRL on consecutive
days, then UDL and ACI on consecutive days a week later. Plan around those
pairs — the day between NLP and DRL is almost worthless for new DRL
material, so DRL has to be ready *before* 26 December.

## The study material I already have

I have a complete set of self-made study units — **33 units in total**.
Each unit is self-contained and has four artifacts:

1. **A companion PDF / Kindle EPUB** — a full written replacement for
   reading the lecture slides, with every example worked out. Reading one
   carefully takes **60–90 minutes**.
2. **An interactive lecture web page** — 8–9 panels with live sliders,
   buttons and simulations that recompute the unit's numbers. Working
   through one takes **30–45 minutes**.
3. **A flashcard deck** — about 30 active-recall cards with diagrams.
   A first pass takes **15 minutes**; a revision pass takes **5–8**.
4. **A guided coding lab** (`lab/lab.py`) — a Python file with functions
   stubbed out as TODOs and a self-checking test report. Filling one in
   takes **30–60 minutes**. Running `python3 lab.py` tells me what still
   fails; `python3 lab.py --solution` shows the answers.

**So a full first pass at one unit is roughly 2.5–3.5 hours.**

### The units, in the order I should study them

**NLP — 7 units** (exam 26 Dec)
1. What NLP Is, and Why It Is Hard
2. Word Meaning and Sparse Vectors
3. Dense Embeddings and word2vec
4. N-gram Language Models
5. Neural Networks: Units, XOR and Feedforward Nets
6. Neural Language Models and LLMs
7. POS Tagging, HMMs and Viterbi

**DRL — 8 units** (exam 27 Dec)
1. Introduction to the Course
2. Multi-armed Bandits I
3. Multi-armed Bandits II
4. Finite Markov Decision Processes
5. Dynamic Programming
6. Monte Carlo Methods: On-Policy
7. Off-Policy Monte Carlo Methods
8. Temporal-Difference Learning

**UDL — 8 units** (exam 2 Jan)
1. The Map of Unsupervised Deep Learning
2. Principal Component Analysis
3. Kernel PCA, ICA, CCA and LLE
4. Autoencoders
5. Sparse Autoencoders and the KL Penalty
6. Likelihood-Based Models and Autoregressive Factorisation
7. Masking-Based Autoregressive Models
8. Normalizing Flows: Change of Variables, NICE and RealNVP

**ACI — 11 units** (exam 3 Jan)
1. What AI Is, and What It Is For
2. Intelligent Agents and Environments
3. Problem Formulation and Uninformed Search
4. Informed Search, Heuristics and A*
5. Designing Heuristics
6. Local Search and Hill Climbing
7. Beam Search and Online Search
8. Genetic Algorithms
9. Ant Colony Optimization
10. Neural Architecture Search and CoDeepNEAT
11. Adversarial Search and Minimax

### Units that are heavier than average

Budget extra time for these — they are the longest and most technical:

- NLP: *Dense Embeddings and word2vec*, *POS Tagging, HMMs and Viterbi*
- DRL: *Finite Markov Decision Processes*, *Off-Policy Monte Carlo Methods*,
  *Temporal-Difference Learning*
- UDL: *Kernel PCA, ICA, CCA and LLE*, *Likelihood-Based Models and
  Autoregressive Factorisation*
- ACI: *Informed Search, Heuristics and A\**, *Genetic Algorithms*,
  *Neural Architecture Search and CoDeepNEAT*

### Units that are quick

- ACI *What AI Is* and *Intelligent Agents and Environments* are short and
  largely definitional — half a unit's time each.
- DRL *Introduction to the Course* is mostly orientation.
- UDL *The Map of Unsupervised Deep Learning* is an overview and is worth
  doing first precisely because it makes the other six faster.

## What I want you to produce

1. **A day-by-day calendar from 15 December 2026 to 3 January 2027**, with
   each day broken into named time blocks. For every block say the exact
   unit and which of the four artifacts I am doing (read / interactive /
   lab / flashcards). Do not write vague entries like "study NLP".

2. **Coding every single day.** I want at least one lab block daily, even a
   short one — practice is the point, and it is how the material sticks.
   Never schedule a day of pure reading.

3. **Spaced revision built in.** Flashcard decks from earlier units should
   reappear on later days — roughly 1 day, 3 days and 7 days after I first
   do a unit. These revision passes are short (5–8 minutes each) so several
   can share one block.

4. **A hard rule about the exam pairs.** All NLP *and* all DRL first passes
   must be finished by the evening of 25 December. The 26th is NLP exam day
   and whatever is left of it goes to DRL revision only. Same structure for
   UDL and ACI around 2–3 January.

5. **A realistic verdict up front.** Before the calendar, tell me in three
   or four sentences whether 33 units genuinely fit into 4–6 hours a day
   over these 20 days. Do the arithmetic and show it. If it does not fit,
   say exactly which units to downgrade from "full pass" to
   "flashcards + skim the companion's worked examples only", and why those
   ones.

6. **A one-line daily checklist format** I can paste into a calendar app,
   after the detailed plan.

## Constraints and preferences

- Mornings are my best hours; put the heaviest reading there.
- Keep any single block to 90 minutes or less.
- Build in one genuinely lighter day per week so the plan survives contact
  with a bad day at work.
- Assume 25 December and 1 January may be disrupted by family things — plan
  them light and do not put anything critical on them.
- If I fall behind, I want a stated **catch-up rule** (what to drop first)
  rather than a plan that silently assumes I never slip.

Ask me nothing. Produce the verdict, then the calendar, then the checklist.

---END---
