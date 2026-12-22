exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE

fig, (axT, axB) = plt.subplots(2, 1, figsize=(11.2, 6.0),
                               gridspec_kw={"height_ratios": [1.05, 1.5]})

# ---------- top: the three-way split and what each part is FOR ----------
axT.set_xlim(0, 10); axT.set_ylim(0, 2.3); axT.axis("off")
segs = [(0.0, 6.0, C["blue"],  "TRAINING SET",   "fit the models"),
        (6.0, 8.0, C["amber"], "VALIDATION",     "choose between them"),
        (8.0, 10.0, C["red"],  "TEST",           "report the final number")]
for x0, x1, col, name, job in segs:
    axT.add_patch(FancyBboxPatch((x0 + 0.06, 1.05), x1 - x0 - 0.12, 0.62,
                  boxstyle="round,pad=0.02", facecolor=col,
                  edgecolor="white", lw=1.6))
    axT.text((x0 + x1)/2, 1.36, name, ha="center", va="center",
             fontsize=10.5, color="white", fontweight="bold")
    axT.text((x0 + x1)/2, 0.82, job, ha="center", va="center",
             fontsize=8.8, color=C["ink"])
    axT.text((x0 + x1)/2, 1.84, "%d%%" % round((x1 - x0)*10), ha="center",
             fontsize=9, color=C["muted"])
axT.text(5.0, 0.20,
         "Three jobs, three sets. The test set answers one question, once, "
         "at the end.\nLook at it twice and it has quietly become a "
         "validation set.",
         ha="center", fontsize=9.5, color=C["ink"], linespacing=1.5)

# ---------- bottom: the size trade-off, with and without the retrain ----------
rng = np.random.default_rng(7)
vs = [12, 24, 36, 48, 60, 72, 84, 96, 102]
hit, keep, retr = [], [], []
for v in vs:
    h = 0; a = []; b = []
    for rep in range(260):
        d1, m1 = holdout_trial(v, rep, rng, retrain=True)
        d2, m2 = holdout_trial(v, rep, np.random.default_rng(1000+rep), retrain=False)
        h += (d1 == TRUE_DEG); a.append(m1); b.append(m2)
    hit.append(100*h/260); retr.append(np.mean(a)); keep.append(np.mean(b))

ax2 = axB.twinx()
axB.plot(vs, hit, marker="o", color=C["green"], lw=2, ms=5,
         label="picks the right model (left axis)")
ax2.plot(vs, retr, marker="s", color=C["blue"], lw=2, ms=5,
         label="final error, retrained on all 120")
ax2.plot(vs, keep, marker="^", color=C["red"], lw=2, ms=5, ls="--",
         label="final error, keeping the reduced-set model")
axB.set_ylabel("% right", color=C["green"])
ax2.set_ylabel("test MSE of the final model")
axB.set_xlabel("rows held out for validation (of 120)\n\n"
               "A bigger validation set chooses better. It also starves "
               "training \u2014 but only if you\nskip step 3. Retrain on "
               "everything at the end and most of that cost comes back.",
               linespacing=1.5)
h1, l1 = axB.get_legend_handles_labels(); h2, l2 = ax2.get_legend_handles_labels()
axB.legend(h1 + h2, l1 + l2, loc="upper left", fontsize=8.5, framealpha=0.92)

save(fig, "split")
