# Exam Prep — Study Map

Four mid-semester exams, 27 study units, one guided coding lab per unit.

| Subject | Course code | Exam date | Units | Source sessions |
|---|---|---|---|---|
| **NLP** | — | **Fri 26 Dec 2026** | N1–N6 | Sessions 1–6 |
| **DRL** | AIMLCZG512 | **Sat 27 Dec 2026** | D1–D8 | Sessions 1–8 |
| **UDL** | AIMLCZG513/533 | **Fri 2 Jan 2027** | U1–U6 | Lectures 1–5 |
| **ACI** | AIMLCZG557 | **Sat 3 Jan 2027** | A1–A8 | Contact sessions 1–7 |

Today is **14 Dec 2026**. That is 12 days to NLP, 13 to DRL, 19 to UDL, 20 to ACI.

---

## How a unit works

Every unit is one sitting of roughly **2 to 2.5 hours**, split into three parts you
can take in separate chunks across the day:

| Part | Time | What it is | File |
|---|---|---|---|
| **Read** | 60–90 min | The companion — a full replacement for reading the slides | `companion.pdf` / `<CODE>.epub` |
| **Play** | 20–30 min | The interactive lecture — sliders and canvases that show the idea moving | `lecture.html` |
| **Build** | 30–45 min | The guided lab — a Python file with TODOs and a self-check | `lab/lab.py` |
| **Recall** | 10 min | Flashcards, same evening and again two days later | `flashcards.html` |

The coding lab is also written out, step by step, inside the companion and the EPUB,
so you can read the walkthrough on the Kindle and then type it on the laptop.

**Rule of thumb:** two units a day is a full 4–6 hour day. One unit a day is a light day.
Do not start a third — the recall slots from earlier units matter more than new material.

---

## NLP — exam Friday 26 December

| Unit | Title | From | Core content | Lab |
|---|---|---|---|---|
| **N1** | What NLP is, and why it is hard | S1 | Levels of language analysis, the six kinds of ambiguity, where NLP sits in CS, evaluation: contingency table, precision, recall, F-measure | Build a tiny tokeniser + compute P/R/F1 by hand in numpy |
| **N2** | Word meaning and sparse vectors | S2–3 (first half) | Lexical semantics, synonymy/relatedness/antonymy, semantic fields, affective meaning, term-document and word-word matrices, dot product, cosine similarity, TF-IDF, PMI | Build a word-word co-occurrence matrix and rank words by cosine |
| **N3** | Dense embeddings and word2vec | S2–3 (second half) | Why dense beats sparse, skip-gram with negative sampling, the logistic loss, the three gradient equations, the full "Ned Stark" numeric update, CBOW, GloVe, the parallelogram model, embedding bias | Hand-code one SGNS gradient step and check it against the slide's numbers |
| **N4** | N-gram language models | S4 | Chain rule, Markov assumption, MLE bigram estimation, Berkeley Restaurant counts, Laplace/add-k smoothing, reconstituted counts, backoff and interpolation, unknown words, perplexity and branching factor | Train a bigram LM on a small corpus, smooth it, compute perplexity |
| **N5** | Neural networks and neural LMs | S5 | The neural unit, sigmoid/tanh/ReLU, the XOR problem and why perceptrons fail, the hidden representation, feedforward nets, softmax, multi-layer notation, sentiment classification, neural LMs vs n-grams, transfer learning and fine-tuning | Solve XOR with a hand-built 2-layer net in numpy, no framework |
| **N6** | POS tagging and sequence models | S6 | Word classes, open vs closed, Penn Treebank tags, sequence labelling, Markov chains, HMMs, transition and emission probabilities, the full Viterbi walkthrough (ice cream + Janet/will/back/the/bill), backpointers, unknown words, MEMMs, greedy vs global decoding | Implement Viterbi from scratch and reproduce the slide's tag sequence |

## DRL — exam Saturday 27 December

Mid-semester scope per the handout is **sessions 1–8**. The slide decks you have stop at
session 6–7 (Monte Carlo); session 7–8 (Temporal-Difference learning) is covered in
`DRL - Lecture Notes - final.pdf`, lecture 9. Unit **D8** is built from those notes plus
Sutton & Barto ch. 6 — flagged because it is in the syllabus but not in your slides.

| Unit | Title | From | Core content | Lab |
|---|---|---|---|---|
| **D1** | Introduction to RL | S1 | *Already built — in `DRL/L1/`.* Agent-environment loop, policy/reward/value/model, RL vs supervised vs unsupervised, tic-tac-toe | (existing) |
| **D2** | Multi-armed bandits I | S2–3 | The k-armed bandit, true vs estimated action values, sample averages, greedy selection, ε-greedy, decaying ε, the incremental update rule, the 10-armed testbed, non-stationary problems and constant α | Build the 10-armed testbed and reproduce the ε-greedy comparison curves |
| **D3** | Multi-armed bandits II | S2–3, S6 | Optimistic initial values, UCB and the confidence term, softmax/Boltzmann selection, the gradient bandit as stochastic gradient ascent, preference updates, contextual bandits | Add UCB and gradient-bandit agents to your testbed and race all five |
| **D4** | Finite MDPs | S3–4 | Agent-environment interface, the dynamics `p(s',r|s,a)`, goals and rewards, returns, episodic vs continuing, discounting, policies, state- and action-value functions, both Bellman equations, optimality, the gridworld solution | Code the gridworld MDP and verify a Bellman equation numerically |
| **D5** | Dynamic programming | S4–5 | Iterative policy evaluation, policy improvement, policy iteration, value iteration, the k=0…k=100 gridworld sweep, generalised policy iteration, asynchronous DP, efficiency and the curse of dimensionality | Implement value iteration and policy iteration, compare sweep counts |
| **D6** | Monte Carlo methods — on-policy | S6–7 | What "Monte Carlo" means, first-visit vs every-visit prediction, MC for action values, the exploring-starts problem, MC control, ε-soft policies, GPI with MC | First-visit MC prediction on blackjack-style episodes |
| **D7** | Monte Carlo methods — off-policy | S6–7 | On-policy vs off-policy, coverage, trajectory probability, ordinary and weighted importance sampling (with the proof), the variance problem, off-policy MC control, the worked IS example | Implement ordinary vs weighted IS and watch the variance difference |
| **D8** | Temporal-Difference learning | Notes L9 | TD(0) and the TD error, TD vs MC vs DP, SARSA, Q-learning, Expected SARSA, on-policy vs off-policy control, n-step returns and TD(λ) in outline, the full RL taxonomy | Q-learning vs SARSA on a cliff-walking grid |

## UDL — exam Friday 2 January

| Unit | Title | From | Core content | Lab |
|---|---|---|---|---|
| **U1** | The map of unsupervised deep learning | L1 | What deep unsupervised learning is, why it matters, the taxonomy of generative models: autoregressive, normalizing flows, VAEs, GANs, diffusion; where each one fits and what it is good at | Sample from a 1-D density three ways and compare |
| **U2** | PCA from first principles | L2 (first half) | Centering, the sample mean, covariance, the variance-maximisation derivation, eigenvectors and eigenvalues, orthonormal bases, projection `h(x)`, reconstruction, explained variance, eigenfaces | Implement PCA with `numpy.linalg.eigh` and reproduce the slide's variance numbers |
| **U3** | Kernel PCA, ICA and CCA | L2 (second half) | Randomized and incremental PCA, the limits of PCA, the kernel trick, the KPCA recipe, why maximal variance is not always the goal, ICA and the cocktail-party problem, the ICA model, blind source separation, CCA | Separate two mixed signals with FastICA, then by hand |
| **U4** | Autoencoders | L3 | The encoder-hidden-decoder architecture, reconstruction loss, undercomplete AEs, the AE↔PCA equivalence proof, overcomplete AEs and why they fail, regularized AEs, denoising AEs and the corruption process, convolutional AEs, deep AEs, applications | Train a linear AE and show its weights span the PCA subspace |
| **U5** | Sparse autoencoders and the KL penalty | KL walkthrough + worked problems | Average activation ρ̂, the sparsity target ρ, the KL-divergence penalty and its derivative, the sparsity-only backward pass, encoder weight gradients, the full one-hidden-node numeric update; plus the PCA/AE/conv-AE/maxpool exam problems worked in full | Reproduce the one-node KL update by hand, then for a real layer |
| **U6** | Likelihood-based autoregressive models | L4–5 | Likelihood-based models and their desiderata, the high-dimensional failure, parameterized distributions, maximum likelihood and SGD, the chain-rule factorisation, toy autoregressive models, RNNs/LSTMs/GRUs, char-RNN, masking-based models, MADE, PixelCNN, WaveNet | Build a character-level autoregressive model and sample from it |

## ACI — exam Saturday 3 January

Contact sessions 2a–7a are re-runs of the previous session's "b" deck, so the 13 decks
carry 7 sessions of unique content. Units follow the content, not the deck count.

| Unit | Title | From | Core content | Lab |
|---|---|---|---|---|
| **A1** | What AI is | CS1 | The four definitions (thinking/acting × humanly/rationally), the Turing test and the skills it needs, cognitive science, Aristotle and rationality, the history of AI, both AI winters and what caused them, areas contributing to AI, the ethics slides | Score a system against the four AI definitions in code |
| **A2** | Intelligent agents | CS1, CS2b | Agents, percept sequences, the agent function, rationality defined properly, PEAS, the seven environment properties, the five agent architectures (simple reflex → model-based → goal-based → utility-based → learning), the role of learning | Build the vacuum-cleaner agent and measure its performance |
| **A3** | Problem solving and uninformed search | CS2b, CS3b | Problem-solving agents, what a state is, the five components of a problem, the 8-puzzle space, nodes vs states, search strategy, BFS, DFS, uniform-cost, depth-limited, iterative deepening, and the completeness/optimality/complexity table | Implement BFS, DFS, UCS and IDS on the 8-puzzle and count nodes |
| **A4** | Informed search and A* | CS3b | Informed vs uninformed, heuristic functions, greedy best-first search, A* and `f = g + h`, both worked A* examples, when A* is optimal, admissibility, consistency, dominance, effective branching factor | Implement A* with two heuristics on the 8-puzzle and compare expansions |
| **A5** | Designing heuristics, and local search | CS4b | Heuristics from relaxed problems, landmarks, pattern databases, learning heuristics from experience, neural networks as heuristics, how A* and GBFS use a learned h; then local search: the shift from path-to-goal to state-quality, hill climbing and its variants, local maxima, the 8-queens h=17 example | Hill-climb 8-queens from h=17 and plot where it gets stuck |
| **A6** | Beam search and genetic algorithms | CS5b, CS6b | Local beam search, stochastic beam search and premature convergence, genetic algorithms: representation, initial population, fitness, selection, crossover strategies, mutation, the full 8-queens GA walkthrough, online vs offline search | Solve 8-queens with a GA and compare it to hill climbing |
| **A7** | Ant colony optimisation and neuroevolution | CS6b | ACO: the pseudo-code, the steps, TSP with pheromone updates worked numerically, exploration vs exploitation, routing problems; then neuroevolution: the human bottleneck, DNA vs weights, NEAT and innovation numbers, speciation, DeepNEAT, CoDeepNEAT modules and blueprints, shared fitness | Run ACO on a 5-city TSP and watch the pheromone trail form |
| **A8** | Adversarial search | CS7b | Normal search vs adversarial search, formal game description, the game tree, minimax with both worked examples, why you cannot search the whole tree, static evaluation functions, designing evaluation values, the manual game-tree exercise | Implement minimax for tic-tac-toe, then add a depth limit + eval function |

---

## Where the files live

```
_exam-prep/
  STUDY-MAP.md          <- this file
  GEMINI-PROMPT.md      <- paste into Gemini to build your daily calendar
  _site/index.html      <- the website: every unit, every subject, one page
  NLP/N1-.../           companion.pdf  NLP-L01-....epub  lecture.html
                        flashcards.html  figures/  lab/
  DRL/ ...
  UDL/ ...
  ACI/ ...
```

## Not overwhelming yourself

- **One unit at a time, in order.** The units are built strictly simple → complex and
  each one assumes the ones before it. Skipping ahead costs more time than it saves.
- **The companion replaces the slides.** You are not meant to read both. Open the deck
  only if the companion tells you to look at a specific diagram.
- **The lab is 30–45 minutes, not an afternoon.** If a lab is running long, stop, read
  `solution.py`, and move on. Understanding beats finishing.
- **Flashcards are for later, not now.** Do a unit's deck the same evening and again two
  days later. Ten minutes, standing up, not at the desk.
- **The last two days before each exam are revision only.** No new units. Flashcards,
  the worked examples, and the past-paper style questions at the end of each companion.
