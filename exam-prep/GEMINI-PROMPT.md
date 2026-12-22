# Prompt for Gemini — build my daily study calendar

Copy everything below the line into Gemini. It is self-contained; Gemini does not need
any of my files. If you want it to write into Google Calendar, say so at the end —
otherwise it will give you a day-by-day table you can paste in yourself.

---

You are my study planner. Build me a day-by-day calendar for four university exams.
Do not teach me the subjects — the study material is already written. Your only job is
scheduling: deciding what I do, on which day, in which time block.

## The exams

Today is **Monday 14 December 2026**.

| Subject | Exam | Day of week |
|---|---|---|
| NLP — Natural Language Processing | 26 Dec 2026 | Saturday |
| DRL — Deep Reinforcement Learning | 27 Dec 2026 | Sunday |
| UDL — Unsupervised Deep Learning | 2 Jan 2027 | Saturday |
| ACI — Artificial & Computational Intelligence | 3 Jan 2027 | Sunday |

All four are mid-semester exams. NLP and DRL are back-to-back; so are UDL and ACI.

## My constraints

- I work a full-time job alongside this masters. Work is light right now, so I can give
  **4 to 6 hours a day** to study, including weekends.
- **I cannot sit for 4 hours straight.** Break every day into **chunks of 45–90 minutes**
  with real gaps between them. A typical day should have 3–5 chunks, not 2 long ones.
- I want **some coding every single day**, even on light days. It can be small — 30 minutes
  is fine — but it should not be skipped, because that is where the ideas actually land.
- I am prone to being overwhelmed. Protect me from that: no day should have more than
  **two new study units**, and the plan must include genuinely lighter days.
- Assume I sleep properly. Do not schedule anything after 22:30 or before 07:00.

## The material — 27 study units

Each unit is one sitting of about **2 to 2.5 hours**, made of four parts that can be split
across separate chunks in the same day:

- **Read** (60–90 min) — a written companion that replaces reading the lecture slides
- **Play** (20–30 min) — an interactive web page with sliders and visualisations
- **Build** (30–45 min) — a guided Python coding lab with TODOs and a self-check
- **Recall** (10 min) — a flashcard deck

Units must be done **in order within a subject**; each one builds on the previous ones.

**NLP (6 units)**
1. N1 — What NLP is, and why it is hard (levels of language, ambiguity, precision/recall/F1)
2. N2 — Word meaning and sparse vectors (co-occurrence matrices, cosine similarity, TF-IDF, PMI)
3. N3 — Dense embeddings and word2vec (skip-gram with negative sampling, gradients, CBOW, GloVe)
4. N4 — N-gram language models (Markov assumption, smoothing, backoff, perplexity)
5. N5 — Neural networks and neural language models (XOR, feedforward nets, softmax, transfer learning)
6. N6 — POS tagging and sequence models (HMMs, Viterbi, MEMMs) — **hardest NLP unit**

**DRL (8 units, but D1 is already done)**
1. D1 — Introduction to RL — **already completed, schedule as revision only**
2. D2 — Multi-armed bandits I (ε-greedy, incremental updates, the 10-armed testbed)
3. D3 — Multi-armed bandits II (optimistic initialisation, UCB, gradient bandits)
4. D4 — Finite MDPs (returns, discounting, value functions, Bellman equations) — **foundational, do not rush**
5. D5 — Dynamic programming (policy iteration, value iteration, GPI)
6. D6 — Monte Carlo methods, on-policy (first-visit prediction, exploring starts, ε-soft control)
7. D7 — Monte Carlo methods, off-policy (importance sampling, ordinary vs weighted) — **hardest DRL unit**
8. D8 — Temporal-Difference learning (TD(0), SARSA, Q-learning, Expected SARSA)

**UDL (6 units)**
1. U1 — The map of unsupervised deep learning (taxonomy of generative models) — **light unit**
2. U2 — PCA from first principles (covariance, eigenvectors, projection, reconstruction)
3. U3 — Kernel PCA, ICA and CCA (the kernel trick, blind source separation)
4. U4 — Autoencoders (undercomplete, the AE↔PCA equivalence, denoising, convolutional, deep)
5. U5 — Sparse autoencoders and the KL penalty (numeric walkthrough + exam-style problems) — **very exam-relevant**
6. U6 — Likelihood-based autoregressive models (RNN/LSTM/GRU, MADE, PixelCNN, WaveNet) — **heaviest UDL unit**

**ACI (8 units)**
1. A1 — What AI is (the four definitions, the Turing test, AI winters) — **light unit**
2. A2 — Intelligent agents (rationality, PEAS, environment types, the five architectures)
3. A3 — Problem solving and uninformed search (problem formulation, BFS, DFS, UCS, IDS)
4. A4 — Informed search and A* (heuristics, greedy best-first, admissibility, consistency) — **very exam-relevant**
5. A5 — Designing heuristics, and local search (relaxed problems, learned heuristics, hill climbing)
6. A6 — Beam search and genetic algorithms (the 8-queens GA walkthrough)
7. A7 — Ant colony optimisation and neuroevolution (TSP pheromones, NEAT, CoDeepNEAT)
8. A8 — Adversarial search (game trees, minimax, static evaluation functions)

## Scheduling rules I want you to follow

1. **Exam order drives everything.** NLP and DRL finish first, so they come first. But UDL
   and ACI cannot be left entirely to the last week — there are 14 units between them and
   only 6 days between the DRL exam (27 Dec) and the UDL exam (2 Jan). Front-load some
   UDL and ACI reading into the 14–25 Dec window, interleaved as lighter sessions.
2. **The two days before an exam are revision only** — no new units. Flashcards, re-working
   the solved examples, and the practice questions.
3. **The evening before a back-to-back pair** (25 Dec, 1 Jan) is light: one subject's
   flashcards and an early night. Both exams in a pair need a fresh head.
4. **Spaced recall.** After finishing a unit, schedule its 10-minute flashcard review
   that same evening, again 2 days later, and again 7 days later. These are tiny — stack
   several into one 20-minute chunk where they fall on the same day.
5. **Pair hard units with light ones.** Never put two units marked "hardest" or "heaviest"
   on the same day. N6, D4, D7, U5, U6 and A4 deserve a full day each or a light partner.
6. **Coding every day.** If a day has no new unit (revision day), schedule a 30-minute
   re-run of an earlier lab instead — pick the one for the concept I am weakest on.
7. **26 and 27 Dec, and 2 and 3 Jan are exam days.** Schedule only a short morning review
   on those, nothing new.
8. **Build in two slack half-days** across the three weeks for the days when work gets busy
   or I fall behind. Say explicitly which days those are.

## What I want back

1. A **day-by-day table** from 14 Dec to 3 Jan. Columns: Date · Day · Time block · Duration ·
   What I am doing · Subject · Unit. Use concrete clock times (e.g. 07:30–09:00), and assume
   my working day eats roughly 10:00–18:00 on weekdays — fit study around it, with the
   biggest block in the early morning or after dinner.
2. A short **"why this shape"** note — 5 or 6 bullets explaining the key scheduling decisions
   you made, especially how you handled the 6-day squeeze between DRL and UDL.
3. A **risk list**: which 3 or 4 days are the most fragile, and what to drop first if I fall
   behind. Be specific about what is droppable and what is not.
4. A **one-line daily summary** version of the same plan that I can read on my phone each
   morning without opening the full table.

Ask me any question you need answered before you start — but only if the answer would
genuinely change the plan. Otherwise just build it.
