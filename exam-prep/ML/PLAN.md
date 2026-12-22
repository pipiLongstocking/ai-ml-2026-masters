# ML — unit plan

Source: `/Users/raviteja/Documents/MTech/sem-1-1/Prereads ML`
(16 contact sessions, 11 modules, per the course handout AIMLCZG565).

23 units, each ~2–2.5 h. Chunked by *idea*, not by lecture: a 103-slide deck
becomes four units; two half-decks that teach one idea become one.

## Flow

**Part I — Foundations** (pre-midsem)
| unit | title | source |
|---|---|---|
| M1 | What Machine Learning Is, and When to Use It | CS-1 |
| M2 | The ML Workflow and the Role of Data | CS-1 tail + CS-2 (1st half) |
| M3 | Preprocessing, Sampling and Feature Engineering | CS-2 (2nd half) |

**Part II — Linear models** (pre-midsem)
| M4 | Linear Regression: Hypothesis, Cost and Least Squares | CS-3-4 |
| M5 | Gradient Descent and Its Variants | CS-3-4 + CS4 |
| M6 | Evaluating Regression, Basis Functions, Bias–Variance | CS-3-4 tail + CS5-LinReg |
| M7 | Regularization: Ridge, Lasso and Choosing Lambda | CS5-LinReg |
| M8 | Decision Theory and Logistic Regression | CS5-LogReg |
| M9 | Evaluating Classifiers: Confusion Matrix, ROC, Imbalance | CS6 |

**Part III — Trees and neighbours** (pre-midsem trees, post-midsem kNN)
| M10 | Decision Trees: Entropy, Information Gain, ID3 | CS7 |
| M11 | Trees in Practice: Continuous Splits, Pruning, Gain Ratio, MDL | CS8 |
| M12 | Instance-Based Learning: kNN for Classification and Regression | Module 6 CS9/10, slides 4-9, 23-32 |
| M13 | Measuring Distance: Minkowski, Mixed Types and the Curse of Dimensionality | Module 6 CS9/10, slides 10-22 |
| M14 | Locally Weighted Regression | Module 6 CS9/10, slides 33-46 |
| M15 | Model Selection: Train/Validation/Test and Cross-Validation | Module 6 CS9/10, slides 47-56 |

**Part IV -- Max margin** (post-midsem)
| M16 | Support Vector Machines I: Margins, the Dual and KKT | CS15-SVM |
| M17 | Support Vector Machines II: Soft Margin, Kernels, Mercer | CS15-SVM |

**Part V -- Probabilistic** (post-midsem)
| M18 | Maximum Likelihood Estimation: least squares and cross-entropy derived | CS10 |
| M19 | MAP, the Bayes Optimal Classifier and Gibbs | CS11 (4-13) |
| M20 | Naive Bayes, the zero-frequency problem and Laplace smoothing | CS11 (14-33) |
| M21 | Gaussian Naive Bayes and continuous features | CS11 (34-42) |

**Part VI -- Many models beat one** (post-midsem)
| M22 | Ensembles and Bagging: why averaging works, the bootstrap | CS12-Ensemble |
| M23 | Random Forests and AdaBoost | CS13-Ensemble (4-28) |
| M24 | Gradient Boosting and XGBoost | CS13-Ensemble (29-42) |

**Part VII -- Learning without labels** (post-midsem)
| M25 | k-Means Clustering | CS14 (4-32) |
| M26 | Mixture Models, GMM and the EM algorithm | CS14 (33-71) + GMM Numerical |

**Part VIII -- Text, and the generative/discriminative pair** (post-midsem)
| M27 | Text Classification: Multinomial Naive Bayes and Logistic Regression | CS12-Bayes-examples |

## Why Module 6 became four units, not two

The Module 6 deck (CS9 & CS10) is 56 slides and carries four genuinely separate
subjects: the kNN algorithm itself, the distance measures it depends on, locally
weighted regression, and model selection. The two dated copies of that deck in
the source folder are the same deck -- the later one has one extra blank slide
and nothing else -- so there is no second lecture's worth of material hiding in
it.

Distance in particular deserves its own unit. The deck spends thirteen slides on
nominal, binary, ordinal and mixed-type attributes, and then its own worked
example on slide 31 silently uses a *different* mixed-type scheme from the Gower
distance it taught on slide 21. Folding that into a kNN unit would have buried
it.

## Why the post-midsem numbering moved

The table above is the *built* numbering, which drifted from the first plan as
the decks were read properly. CS11 turned out to hold three separable subjects
rather than two (MAP/Gibbs, then naive Bayes with smoothing, then the Gaussian
case), and the two Ensemble decks split cleanly into three units rather than
two, because gradient boosting and XGBoost need a unit of their own once the
residual-fitting idea is developed honestly.

M27 came last rather than sitting beside the other naive Bayes units, and that
is deliberate. The `CS12 Bayes examples` deck looks at first like a worked-example
appendix to the naive Bayes lectures, but half of it is the Tom Mitchell
derivation showing that Gaussian naive Bayes with a shared variance *is* a
logistic model. That argument needs both naive Bayes (M20, M21) and logistic
regression (M8) already in place, so it reads far better as a closing unit that
ties the two halves of the course together than as a footnote in the middle.

## What the decks got wrong

Three arithmetic claims in the source slides could not be reproduced and are
flagged in the companions where they appear:

- **M21 (Gaussian NB)** -- the ddof convention is inconsistent between slides.
- **M26 (GMM)** -- the iteration-2 table is labelled "SDs" but holds *variances*,
  the slide's own rounded log-likelihood arithmetic gives -12.21 rather than the
  -12.16 printed, and the worked example actually **diverges**: the likelihood
  runs to +infinity as cluster 2's variance collapses to zero by iteration 3.
- **M27 (text NB)** -- the Not-Sports score is printed as 2.396e-5; it is
  5.72e-6, about 4.2x smaller. The verdict is unaffected, but the slide's figures
  make a confident call (P = 0.83) look like a coin toss (P = 0.54).
