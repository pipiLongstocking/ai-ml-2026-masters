# Calendar context — MTech exam prep, 15 Dec 2026 → 3 Jan 2027

Paste this into Duet. It is everything needed to manage the prep calendar and
nothing else. The events already exist; this is for keeping them true as days
slip.

## The fixed facts

- Exams: **NLP Sat 26 Dec · DRL Sun 27 Dec · UDL Sat 2 Jan · ACI Sun 3 Jan.**
  All four are on the calendar as `★ EXAM ★` placeholders at 14:00–17:00.
  **The real slots are unknown — I move them myself. Never assume 14:00 is real.**
- Timezone Asia/Kolkata. Window is 15 Dec → 3 Jan; nothing outside it is prep.
- **Office days** (work 10:00–15:00 maximum): 15, 16, 17, 18, 22, 23, 24 Dec and
  1 Jan. Study capacity those days: **4 h 55 m**.
- **Free days** (leave or office shutdown): 19, 20, 21, 25, 28, 29, 30, 31 Dec.
  Study capacity: **7 h**.
- 1 Jan is planned as an office day. If I turn out to be off, it becomes a free
  day and gains one block.

## Non-negotiables — never move these to make study fit

| | when |
|---|---|
| Sleep 7–8 h | asleep by 22:30, up 05:45 (office) / 06:30 (free) |
| Kriya 30 + Padmasadhana 15 | first thing, **empty stomach** |
| Meditation 30 | afternoon, **empty stomach** — may be split, may move, never deleted |
| Workout 1 h | mornings; on exam days it becomes a light walk |
| Cognitive rest | the 45 min after office, the nap on free days |
| "Free — people, rest" blocks | **deliberately empty.** Never fill with study. |

If a day is overfull, the study block gets shorter. Not the sleep, not the
practices, not the workout, not the free slots.

## The two day shapes

**Office day** — A 08:30–09:55 · OFFICE 10:00–15:00 · rest 15:00–15:45 ·
meditation 15:45–16:15 · B 16:30–18:05 · break 18:05–18:35 · C 18:35–20:00 ·
dinner 20:00–20:45 · free 20:45–21:45 · **SR 21:45–22:15**.

**Free day** — A 09:15–10:55 · break · B 11:25–13:05 · lunch · nap 14:00–14:40 ·
meditation 14:40–15:10 · C 15:10–16:50 · break 16:50–17:30 · D 17:30–19:00 ·
walk 19:00–19:40 · dinner · **SR 20:25–20:55**.

Everything inside a study block runs as pomodoros: **25 on, 5 off.** Block A is
the heaviest reading of the day; the last block of the day is the lab or the
lighter material. **SR is spaced repetition and is the last thing before free
time — it is never the block you cut.**

**Exam day** — practices, light walk, breakfast → 09:00–11:00 final revision
(flashcards + exam-checklist panels) → cognitive rest → exam → evening blocks
start the *next* subject.

## What each block studies

Subjects run in exam order and do not interleave except where noted.

| days | subject | units |
|---|---|---|
| 15–20 Dec | **NLP** | N1 … N7 |
| 21–25 Dec, + evening of 26 Dec | **DRL** | D1 … D8 |
| 27 Dec evening – 31 Dec | **UDL** | U1 … U8 |
| 29 Dec afternoons – 3 Jan | **ACI** | A1 … A11 |

Each event's title already names the subject, the unit and the artifact
(companion / lecture / lab / deck). Keep that convention for anything new.

- 29 Dec is deliberately **UDL in the morning, ACI in the afternoon.** Two
  subjects in a day is fine; alternating block by block is not. Preserve that
  grouping if the day is rebuilt.
- 27 Dec evening starts **U1 first** — it is the map of the subject and makes
  the other six units faster. Do not reorder it behind U2.

## How the events are stored (matters when editing)

- The routine blocks are **recurring events**: one per routine slot, with an
  RDATE list, not a daily rule. Office set: base 15 Dec + RDATE 16, 17, 18, 22,
  23, 24 Dec, 1 Jan. Free set: base 19 Dec + RDATE 20, 21, 25, 28, 29, 30, 31
  Dec. Exam-day practices: base 26 Dec + RDATE 27 Dec, 2 Jan, 3 Jan.
  **Editing one instance must not rewrite the series** — change the single
  instance, or the whole series moves.
- Every **study, revision and SR block is a standalone single event.** Move,
  retitle and reschedule those freely.
- Colour ids in use: **9** Blueberry = reading · **7** Peacock = lab · **6**
  Tangerine = spaced repetition · **10** Basil = practices · **3** Grape = ACI
  reduced passes · **2** Sage = workout · **8** Graphite = routine and office ·
  **5** Banana = breaks and rest · **11** Tomato = exams. Match these.
- The free/break blocks are set to **`transparency: transparent`** (shows as
  free time). Keep that — it is how people-time stays bookable.

## When I fall behind (the usual request)

Do not extend the day. Drop in this order:

1. **The lab.** Except Viterbi (N7), value iteration (D5), A\* (A4), minimax
   (A11) — there the algorithm *is* the exam question.
2. **Companion sections already covered by a lecture panel** — the panels carry
   the same numbers.
3. Nothing else. **Flashcards and exam-checklist panels are never dropped** —
   cheapest marks per minute in the set. Neither are sleep, workout, practices.

If a whole day is lost, push that day's reading into the slack rather than
compressing the next day: the blocks are already over-allocated for a slow
reader, so most days finish early. **Spare time goes to the lecture panels of
the unit just read, not to pulling the next unit forward.**

## Material, for block titles

Base: `~/Documents/MTech/sem-1-2/_exam-prep/<SUBJ>/<unit-folder>/`
— `companion.pdf` (the read), the `.epub` (same text, Kindle),
`lecture.html` (interactive panels), `flashcards.html` (recall),
`lab/lab.py` (the coding).

The minimum per unit is **companion + flashcards**. Everything else is depth.
