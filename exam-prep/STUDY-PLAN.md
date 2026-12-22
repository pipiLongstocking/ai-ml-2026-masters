# Study plan — 15 Dec 2026 to 3 Jan 2027

Exams: **NLP 26 Dec · DRL 27 Dec · UDL 2 Jan · ACI 3 Jan**

Everything here is in your calendar. This file is the reference copy.

---

## The verdict first

| subject | units | content needed | hours allotted | verdict |
|---|---|---|---|---|
| NLP | 7 | 25.0 h | 32.4 h | fits; N7 now split over two days |
| DRL | 8 | 29.0 h | 30.8 h | fits |
| UDL | 7 | 18.5 h | 19.3 h | fits; U3 run as one pass |
| **ACI** | 11 | 16.25 h | 17.7 h | **fits; A9 and A10 get a real pass** |
| | **33** | **88.75 h** | **100.2 h** | |

The ~11 h of slack is deliberate padding for slow reading — each unit above is
already budgeted above the artifacts' own time estimates.

**ACI is the squeezed subject**, because it has 11 units and its exam shares a
weekend with UDL's. To make it fit I cut:

- ~~**A9 (Ant Colony Optimization)** → flashcards + exam panel only~~ — **restored**
  to a reduced pass (companion worked examples + lecture + deck) on 31 Dec
- ~~**A10 (Neural Architecture Search)** → flashcards + exam panel only~~ — **restored**
  likewise on 31 Dec
- **A5, A6, A7** → one reduced "search variants" block, no labs (they all build
  directly on A3 and A4, which you do in full)

Kept in full: **A3** (problem formulation + uninformed search), **A4**
(informed search and A\*), **A11** (adversarial search and minimax) — the three
most examinable, and A11 is self-contained.

**Rebalanced 14 Dec.** A9 and A10 now get a real reduced pass. The hour came
out of **UDL**, not NLP — NLP's study sits 15–20 Dec and ACI's sits 29 Dec–3 Jan,
and hours cannot cross a nine-day gap. UDL's U3 gave up its separate lecture
block (it runs as one pass on 28 Dec instead); that block became A3's companion
on 29 Dec, which cascaded A3's lecture to 31 Dec C and freed 31 Dec D for
A9 + A10.

NLP's own hours are unchanged at 32.4 — what changed there is internal: N5's
lecture and lab merged into one block so N7, the heaviest unit, reads across
two days instead of being crammed behind N6's lab. 20 Dec is no longer the
worst-balanced day in the plan.

---

## Daily shape

Two templates. Pomodoros throughout: **25 on, 5 off**, with a longer break
between blocks.

### Office day — study 4 h 55 m
*(Dec 15, 16, 17, 18, 22, 23, 24, and Jan 1)*

| time | what |
|---|---|
| 05:45 | wake, water |
| 06:00–06:45 | **Kriya (30) + Padmasadhana (15)** — empty stomach |
| 06:45–07:45 | **Workout** |
| 07:45–08:30 | breakfast, get ready |
| 08:30–09:55 | **STUDY A — 85 min** (25/5, 25/5, 20) — the day's heaviest reading |
| 10:00–15:00 | **OFFICE** |
| 15:00–15:45 | **Cognitive rest** — walk, no screens |
| 15:45–16:15 | **Meditation (30)** — empty stomach |
| 16:15–16:30 | tea |
| 16:30–18:05 | **STUDY B — 95 min** (25/5, 25/5, 25/5, 10) |
| 18:05–18:35 | **Break — free, talk to people** |
| 18:35–20:00 | **STUDY C — 85 min** — lab / coding, lighter on the head |
| 20:00–20:45 | dinner |
| 20:45–21:45 | **Free — people, rest** |
| 21:45–22:15 | **Spaced repetition — flashcards** |
| 22:30 | sleep → **7 h 15 m** |

### Free day — study 7 h
*(Dec 19, 20, 21, 25, 28, 29, 30, 31)*

| time | what |
|---|---|
| 06:30 | wake |
| 06:45–07:30 | **Kriya + Padmasadhana** — empty stomach |
| 07:30–08:30 | **Workout** |
| 08:30–09:15 | breakfast |
| 09:15–10:55 | **STUDY A — 100 min** (4 pomodoros) |
| 10:55–11:25 | **Break** |
| 11:25–13:05 | **STUDY B — 100 min** |
| 13:05–14:00 | lunch |
| 14:00–14:40 | **Cognitive rest / nap** |
| 14:40–15:10 | **Meditation** — empty stomach |
| 15:10–16:50 | **STUDY C — 100 min** |
| 16:50–17:30 | **Break — free, talk to people** |
| 17:30–19:00 | **STUDY D — 90 min** — lab / coding |
| 19:00–19:40 | walk — cognitive rest |
| 19:40–20:25 | dinner |
| 20:25–20:55 | **Spaced repetition — flashcards** |
| 20:55–22:30 | **Free — people, rest** |
| 22:30 | sleep → **8 h** |

### Exam day
Morning: practices, a light walk instead of the workout, breakfast, then
**2 h final revision** (flashcards + the lecture's exam-checklist panel), then
cognitive rest, then the exam. The exam is in your calendar as a **placeholder
at 14:00 — move it to your real slot.** Evening blocks start the next subject.

---

## Where everything lives

Base: `/Users/raviteja/Documents/MTech/sem-1-2/_exam-prep/`

Per unit, in `<SUBJ>/<unit-folder>/`:

| artifact | file | use |
|---|---|---|
| companion | `companion.pdf` | the read — replaces the slides |
| Kindle copy | `<SUBJ>-L<NN>-<slug>.epub` | same text, for the Paperwhite |
| interactive lecture | `lecture.html` | panels with live sliders |
| flashcards | `flashcards.html` | active recall |
| guided lab | `lab/lab.py` | the coding; `lab/solution.py` when stuck |

Serve the whole site:

```bash
cd /Users/raviteja/Documents/MTech/sem-1-2/_exam-prep && python3 -m http.server 8731
```

Run a lab:

```bash
cd /Users/raviteja/Documents/MTech/sem-1-2/_exam-prep && python3 NLP/N1-what-nlp-is/lab/lab.py
```

---

## Day by day

### NLP — 15 to 20 December

**Tue 15 Dec** (office)
- **A** N1 companion — *What NLP Is, and Why It Is Hard*, read it all
- **B** N1 interactive lecture, all panels
- **C** N1 `lab/lab.py` — fill the TODOs
- **SR** N1 deck, first pass

**Wed 16 Dec** (office)
- **A** N2 companion — *Word Meaning and Sparse Vectors*, part 1 (to TF-IDF)
- **B** N2 companion part 2 + N2 lecture
- **C** N2 lab
- **SR** N2 deck · **revisit N1** (1-day)

**Thu 17 Dec** (office) — heavy
- **A** N3 companion — *Dense Embeddings and word2vec*, part 1
- **B** N3 companion part 2 — skip-gram, negative sampling
- **C** N3 lecture
- **SR** N3 deck · **revisit N1** (2-day)

**Fri 18 Dec** (office)
- **A** N3 lab — the word2vec gradients
- **B** N4 companion — *N-gram Language Models*
- **C** N4 lecture + deck
- **SR** N4 deck · **revisit N2** (2-day)

**Sat 19 Dec** (free)
- **A** N4 lab — counts, smoothing, perplexity
- **B** N5 companion — *Neural Networks: Units, XOR and Feedforward Nets*
- **C** N5 lecture **+ lab** — XOR by hand (merged into one block)
- **D** N7 companion part 1 — *POS Tagging, HMMs* (pulled forward from 20 Dec)
- **SR** N5 deck · **revisit N3** (2-day), **N1** (4-day)

**Sun 20 Dec** (free)
- **A** N6 companion — *Neural Language Models and LLMs* + lecture
- **B** N6 lab (a full block to itself now)
- **C** N7 companion part 2 — the Viterbi worked example
- **D** N7 lecture + N7 lab
- **SR** N6, N7 decks · **revisit N4** (2-day)

### DRL — 21 to 25 December

**Mon 21 Dec** (leave — free day)
- **A** D1 companion — *Introduction to the Course*
- **B** D1 lecture + lab
- **C** D2 companion — *Multi-armed Bandits I*
- **D** D2 lecture + lab
- **SR** D1, D2 decks · **NLP sweep N1–N4**

**Tue 22 Dec** (office)
- **A** D3 companion — *Multi-armed Bandits II*
- **B** D3 lecture
- **C** D3 lab
- **SR** D3 deck · **NLP sweep N5–N7**

**Wed 23 Dec** (office) — heavy
- **A** D4 companion — *Finite Markov Decision Processes*, part 1
- **B** D4 companion part 2 + lecture
- **C** D4 lab
- **SR** D4 deck · **revisit D1, D2**

**Thu 24 Dec** (office)
- **A** D5 companion — *Dynamic Programming*
- **B** D5 lecture + lab
- **C** D6 companion part 1 — *Monte Carlo Methods: On-Policy*
- **SR** D5 deck · **full NLP deck skim**

**Fri 25 Dec** (shutdown — free day)
- **A** D6 companion part 2 + lecture
- **B** D6 lab + D7 companion part 1 — *Off-Policy Monte Carlo*
- **C** D7 companion part 2 + lecture
- **D** D8 companion part 1 — *Temporal-Difference Learning*
- **SR** D6, D7 decks

**Sat 26 Dec — NLP EXAM**
- 09:00–11:00 **NLP final revision** — all 7 decks + every exam-checklist panel
- 14:00 **EXAM** *(placeholder — move it)*
- 17:00–20:00 D8 companion part 2 + D8 lecture + D8 lab

**Sun 27 Dec — DRL EXAM**
- 09:00–11:00 **DRL final revision** — all 8 decks + checklists
- 14:00 **EXAM** *(placeholder — move it)*
- 17:00–20:00 U1 — *The Map of Unsupervised Deep Learning* (do this first; it
  makes the other six faster) + U2 companion part 1

### UDL and ACI — 28 December to 3 January

**Mon 28 Dec** (free)
- **A** U2 companion — *Principal Component Analysis*, part 2
- **B** U2 lecture + lab
- **C** U3 companion — *Kernel PCA, ICA, CCA and LLE*
- **D** U3 companion part 2 **+ lecture** (U3 runs as one pass)
- **SR** U1, U2, **U3** decks

**Tue 29 Dec** (free)
- **A** U4 companion — *Autoencoders*
- **B** U4 lecture + lab
- **C** **ACI A3** companion — *Problem Formulation and Uninformed Search* (FULL)
- **D** **ACI A1** — *What AI Is* (reduced: lecture + deck + worked examples)
- **SR** U4 deck + A1, A3

*UDL in the morning, ACI in the afternoon — grouped on purpose. Two subjects a
day is tolerable; alternating block by block is not.*

**Wed 30 Dec** (free)
- **A** U5 — *Sparse Autoencoders and the KL Penalty* (reduced: companion + lecture)
- **B** U6 companion part 1 — *Likelihood-Based Models and Autoregressive Factorisation*
- **C** U6 companion part 2 + lecture
- **D** U6 lab + **ACI A2** — *Intelligent Agents and Environments* (reduced)
- **SR** U5, U6 decks

**Thu 31 Dec** (free)
- **A** U7 — *Masking-Based Autoregressive Models* (reduced: companion + lecture)
- **B** **UDL revision** — all 7 decks + checklists
- **C** A3 lecture + lab
- **D** **ACI A9 + A10** — real reduced pass, not a deck skim
- **SR** U7, A3, A9, A10 decks

**Fri 1 Jan** (office — if you are off, you gain a block)
- **A** **ACI A4** companion — *Informed Search, Heuristics and A\** (FULL)
- **B** A4 lecture + lab
- **C** **ACI A5** — *Designing Heuristics* (reduced)
- **SR** A3, A4 decks · **UDL sweep**

**Sat 2 Jan — UDL EXAM**
- 09:00–11:00 **UDL final revision**
- 14:00 **EXAM** *(placeholder — move it)*
- 16:30–18:10 **ACI A6 + A7** — local search, hill climbing, beam and online
  search (reduced block; both build on A3/A4)
- 18:40–20:20 **ACI A11** companion — *Adversarial Search and Minimax* (FULL)

**Sun 3 Jan — ACI EXAM**
- 06:45–07:45 A11 lecture + deck — finish minimax
- 08:00–09:00 **ACI A8** — *Genetic Algorithms* (reduced)
- 09:15–10:00 **A9 + A10** decks as *recall* (they got a real pass on 31 Dec)
  · **full ACI card sweep**
- 14:00 **EXAM** *(placeholder — move it)*

---

## If you fall behind

Drop in this order, and do not feel bad about it:

1. **Labs first.** The coding is for understanding, not for the exam. Keep the
   lab only where the algorithm *is* the question — Viterbi (N7), value
   iteration (D5), A\* (A4), minimax (A11).
2. **Then companion sections you have already met in the lecture panel.** The
   panels carry the same numbers.
3. **Never drop the flashcards or the exam-checklist panels.** They are the
   cheapest marks per minute in the whole set.
4. **Never drop sleep, the workout or the practices.** A tired pass over three
   units retains less than a rested pass over two.

## Blank slots are deliberate

Every "Free — people, rest" block is intentionally empty. So is the gap after
dinner. Do not fill them with study. Cognitive rest is why the 7-hour days are
survivable at all.

---

## Pushed to Google Calendar

All of the above now exists as events on your primary Google Calendar (Asia/Kolkata),
15 Dec 2026 → 3 Jan 2027.

**Shape of what landed**

| Kind | How it is stored |
| --- | --- |
| Office-day routine (×8) | one recurring event each, base 15 Dec + RDATE 16, 17, 18, 22, 23, 24 Dec, 1 Jan |
| Free-day routine (×8) | one recurring event each, base 19 Dec + RDATE 20, 21, 25, 28, 29, 30, 31 Dec |
| Exam-day practices | base 26 Dec + RDATE 27 Dec, 2 Jan, 3 Jan |
| Study / revision blocks | one single event per block, named with subject, unit and what to do |

**Colours**

| | |
| --- | --- |
| Blueberry (9) | reading — companion or lecture |
| Peacock (7) | coding — a lab |
| Tangerine (6) | spaced repetition |
| Basil (10) | practices — kriya, padmasadhana, meditation |
| Grape (3) | ACI reduced passes |
| Graphite (8) | routine — office, meals, wind-down |
| Sage (2) | workout |
| Banana (5) | breaks and cognitive rest |
| Tomato (11) | the four exams |

**Two things you have to do yourself**

1. **Move the four `★ EXAM ★` placeholders.** They sit at 14:00–17:00 because I do
   not know your real slots. Drag each one; the revision block before it and the
   study block after it still work wherever it lands.
2. **1 Jan is planned as an office day** (4.6 h). Your shutdown is stated as
   ending 31 Dec. If you are in fact off, you gain a whole block — put A6 or A7
   there and 2 Jan gets easier.

Every `AVAILABILITY_FREE` slot is deliberately empty. Those are the people slots;
do not let them silently become study.
