exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE

fig, (axL, axR) = plt.subplots(1, 2, figsize=(10.2, 4.0))

plain = fold_positives(False)
strat = fold_positives(True)

bins = np.arange(-0.5, 9.5, 1)
axL.hist(plain, bins=bins, color=C["red"], alpha=0.85, label="plain k-fold")
axL.hist(strat, bins=bins, color=C["green"], alpha=0.85, label="stratified")
axL.axvline(2.0, color=C["ink"], ls="--", lw=1.6)
axL.annotate("what every fold\nshould contain: 2",
             xy=(2.0, axL.get_ylim()[1]*0.52), xytext=(4.5, axL.get_ylim()[1]*0.62),
             fontsize=9, color=C["ink"], linespacing=1.4,
             arrowprops=dict(arrowstyle="->", color=C["ink"], lw=1.2))
axL.set_xlabel("positives in a fold\n\n"
               "200 rows, 20 positives (10%), in 10 folds of 20.\n"
               "Stratified lands on 2 every single time;\n"
               "plain scatters anywhere from 0 to 8.",
               linespacing=1.5)
axL.set_ylabel("folds (out of 20,000)")
axL.legend(fontsize=9)

# right: the consequence -- folds you cannot score at all
labels = ["plain\nk-fold", "stratified\nk-fold"]
zero = [100*(plain == 0).mean(), 100*(strat == 0).mean()]
bars = axR.bar(labels, zero, color=[C["red"], C["green"]], width=0.5)
for i, v in enumerate(zero):
    axR.text(i, v + 0.32, "%.2f%%" % v, ha="center", fontsize=11,
             color=C["ink"], fontweight="bold")
axR.set_ylim(0, 13.5)
axR.set_ylabel("% of folds containing NO positive at all")
axR.set_xlabel("\nA fold with no positives has no\n"
               "recall to measure. The metric comes\n"
               "back undefined, or silently zero \u2014 and\n"
               "the average is then quietly wrong,\n"
               "with nothing at all to warn you.",
               linespacing=1.5)

save(fig, "strat")
