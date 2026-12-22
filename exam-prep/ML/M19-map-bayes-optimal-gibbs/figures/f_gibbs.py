exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE
import numpy as np
rows = gibbs_sweep(ntrains=(1, 2, 3, 4, 6, 8), trials=40000)
ns = [r[0] for r in rows]
eg = [r[1] for r in rows]
eb = [r[2] for r in rows]
rt = [r[3] for r in rows]
fig, axes = plt.subplots(1, 2, figsize=(11.4, 4.0))
# ---- left: the two error curves --------------------------------------
ax = axes[0]
ax.plot(ns, eg, "o-", lw=2.6, ms=7, color=C["amber"], label="Gibbs")
ax.plot(ns, eb, "s-", lw=2.6, ms=6, color=C["blue"], label="Bayes optimal")
ax.plot(ns, [2*v for v in eb], "--", lw=2.0, color=C["red"],
        label="twice Bayes optimal (the bound)")
ax.fill_between(ns, eb, [2*v for v in eb], color=C["red"], alpha=0.08)
ax.set_xlabel("training points seen", fontsize=10)
ax.set_ylabel("expected error on a held-out point", fontsize=10)
ax.set_title("Gibbs sits between the two lines, always",
             fontsize=11, fontweight="bold")
ax.legend(fontsize=8.6, loc="upper right")
# ---- right: the ratio, against the bound -----------------------------
ax = axes[1]
ax.plot(ns, rt, "o-", lw=2.8, ms=8, color=C["purple"])
ax.axhline(2.0, color=C["red"], ls="--", lw=2.2)
ax.axhline(1.0, color=C["green"], ls=":", lw=1.8)
ax.text(ns[-1]*0.52, 2.04, "the theorem's bound: 2", fontsize=9.5,
        fontweight="bold", color=C["red"])
ax.text(ns[0]+0.1, 0.94, "as good as Bayes optimal", fontsize=9.5,
        color=C["green"])
for n, r in zip(ns, rt):
    ax.annotate("%.2f" % r, xy=(n, r), xytext=(n, r + 0.07),
                ha="center", fontsize=8.6, color=C["purple"])
ax.set_ylim(0.86, 2.3)
ax.set_xlabel("training points seen", fontsize=10)
ax.set_ylabel("$E[\\mathrm{err}_{Gibbs}]\\,/\\,E[\\mathrm{err}_{Bayes}]$", fontsize=10)
ax.set_title("the ratio never reaches 2 here", fontsize=11, fontweight="bold")
fig.text(0.5, -0.33,
  "40 hypotheses, a correct uniform prior, noise-free data, 40,000 trials per point. Gibbs picks ONE\n"
  "hypothesis at random from the version space; Bayes optimal takes the weighted vote of all of them.\n"
  "Gibbs is always worse, never more than twice as bad, and in practice much closer to 1 than to 2.",
  ha="center", fontsize=9.3, color=C["muted"], linespacing=1.6)
save(fig, "gibbs")
