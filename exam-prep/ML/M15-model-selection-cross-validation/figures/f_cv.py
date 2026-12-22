exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE

fig, (axA, axB) = plt.subplots(1, 2, figsize=(10.6, 4.3),
                               gridspec_kw={"width_ratios": [1.25, 1.0]})

# ---------- left: how k-fold lays the data out ----------
axA.set_xlim(-0.6, 10.4); axA.set_ylim(-0.4, 5.9); axA.axis("off")
K = 5
for r in range(K):
    y = 4.9 - r*1.02
    for f in range(K):
        held = (f == r)
        axA.add_patch(FancyBboxPatch((f*2.0 + 0.05, y), 1.9, 0.62,
                      boxstyle="round,pad=0.015",
                      facecolor=C["amber"] if held else C["blue"],
                      edgecolor="white", lw=1.4))
        axA.text(f*2.0 + 1.0, y + 0.31, "fold %d" % (f+1), ha="center",
                 va="center", fontsize=8.2, color="white",
                 fontweight="bold" if held else "normal")
    axA.text(-0.35, y + 0.31, "run %d" % (r+1), ha="right", va="center",
             fontsize=9, color=C["ink"])
axA.text(5.0, -0.12,
         "Amber = held out and scored.  Blue = trained on.\n"
         "Every row is validated exactly once and trained on k\u22121 times.",
         ha="center", fontsize=9.3, color=C["ink"], linespacing=1.5)
axA.text(5.0, 5.66, "5-fold cross-validation", ha="center",
         fontsize=10.5, color=C["ink"], fontweight="bold")

# ---------- right: does it actually choose better? ----------
rng = np.random.default_rng(7)
methods = []
h = 0
for rep in range(200):
    d, _ = holdout_trial(24, rep, rng)
    h += (d == TRUE_DEG)
methods.append(("holdout\n(v=24)", 100*h/200, C["red"]))
for k, lab in ((5, "5-fold"), (10, "10-fold"), (120, "LOOCV\n(k=n)")):
    h = 0
    for rep in range(200):
        d, _ = kfold_trial(k, rep, rng)
        h += (d == TRUE_DEG)
    methods.append((lab, 100*h/200, C["green"] if k < 120 else C["purple"]))

names = [m[0] for m in methods]; vals = [m[1] for m in methods]
cols = [m[2] for m in methods]
bars = axB.bar(range(len(methods)), vals, color=cols, width=0.62)
for i, v in enumerate(vals):
    axB.text(i, v + 1.6, "%.0f%%" % v, ha="center", fontsize=9.5,
             color=C["ink"], fontweight="bold")
axB.set_xticks(range(len(methods))); axB.set_xticklabels(names, fontsize=9)
axB.set_ylim(0, 92)
axB.set_ylabel("% of trials that pick the right model")
axB.set_xlabel("\nSame 120 rows, same candidates.\n"
               "Cross-validation roughly doubles\n"
               "the chance of choosing correctly \u2014\n"
               "it does not compromise between the\n"
               "two bad ends, it escapes them.",
               linespacing=1.5)

save(fig, "cv")
