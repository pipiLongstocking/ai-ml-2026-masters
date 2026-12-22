exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE

fig, (axL, axR) = plt.subplots(1, 2, figsize=(10.4, 4.0))

# --- left: optimism grows with the number of candidates
Ns = [1, 2, 5, 10, 20, 50, 100, 300, 1000]
for n, col, mk in ((200, C["red"], "o"), (1000, C["blue"], "s")):
    ys = [winners_curse(N, n) for N in Ns]
    axL.plot(Ns, ys, marker=mk, color=col, lw=2, ms=5,
             label="test set of %d rows" % n)
axL.axhline(TRUE_ERR, color=C["ink"], ls="--", lw=1.6)
axL.text(1.4, TRUE_ERR + 0.004, "the true error of every model: 10%",
         fontsize=9, color=C["ink"])
axL.set_xscale("log")
axL.set_ylim(0.025, 0.115)
axL.set_ylabel("error of the model you pick, as measured")
axL.set_xlabel("number of candidate models tried\n\n"
               "Every candidate is EXACTLY as good as every other.\n"
               "All the apparent improvement is luck being selected for.",
               linespacing=1.5)
axL.legend(loc="lower left", fontsize=9)
axL.annotate("100 models, 200 rows\n$\\rightarrow$ looks like 5%",
             xy=(100, 0.0510), xytext=(3.0, 0.045),
             fontsize=9, color=C["red"],
             arrowprops=dict(arrowstyle="->", color=C["red"], lw=1.3))

# --- right: and the choice itself degrades
truth = np.array([0.06,0.07,0.08,0.08,0.09,0.09,0.10,0.10,0.10,0.11,
                  0.11,0.12,0.12,0.13,0.13,0.14,0.15,0.16,0.18,0.20])
rng = np.random.default_rng(3)
ns = [50, 100, 200, 500, 1000, 2000, 5000, 10000]
hits = []
for n in ns:
    h = 0
    for _ in range(3000):
        meas = rng.binomial(n, truth)/n
        h += (truth[int(meas.argmin())] == truth.min())
    hits.append(100*h/3000)
axR.plot(ns, hits, marker="o", color=C["green"], lw=2, ms=5)
axR.set_xscale("log")
axR.set_ylim(0, 105)
axR.axhline(100, color=C["muted"], ls=":", lw=1.2)
axR.set_ylabel("% of the time the truly best model is chosen")
axR.set_xlabel("rows in the set you select on\n\n"
               "20 candidates that genuinely differ.\n"
               "A small set does not merely report a\n"
               "noisy number \u2014 it makes the wrong choice.",
               linespacing=1.5)
for n, h in zip(ns, hits):
    if n in (50, 500, 10000):
        axR.annotate("%.0f%%" % h, xy=(n, h), xytext=(0, 9),
                     textcoords="offset points", ha="center",
                     fontsize=9, color=C["green"])

save(fig, "curse")
