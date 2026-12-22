exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE
import numpy as np
KS = (1, 2, 4, 5, 10, 30)
A = dup_experiment(ks=KS, p_dup=0.75, p_riv=0.60)   # duplicate the STRONGER
B = dup_experiment(ks=KS, p_dup=0.60, p_riv=0.85)   # duplicate the WEAKER
fig, axes = plt.subplots(1, 2, figsize=(11.4, 4.1))
for ax, R, ttl, sub in (
        (axes[0], A, "duplicating the STRONGER feature",
         "the decisions are untouched"),
        (axes[1], B, "duplicating the WEAKER feature",
         "the decisions collapse")):
    ks = [r[0] for r in R]; acc = [r[1] for r in R]; conf = [r[2] for r in R]
    ax.plot(ks, acc, "o-", lw=2.8, ms=8, color=C["green"], label="accuracy")
    ax.plot(ks, conf, "s--", lw=2.4, ms=6, color=C["red"],
            label="mean confidence")
    ax.set_xscale("log"); ax.set_xticks(ks)
    ax.set_xticklabels([str(k) for k in ks])
    ax.set_ylim(0.45, 1.09)
    ax.set_xlabel("identical copies $k$", fontsize=10)
    ax.set_title("%s\n%s" % (ttl, sub), fontsize=10.6, fontweight="bold")
    ax.legend(fontsize=8.8, loc="lower left")
axes[0].annotate("accuracy %.4f at every $k$" % A[0][1],
                 xy=(KS[2], A[2][1]), xytext=(1.15, 0.555),
                 fontsize=9.2, fontweight="bold", color=C["green"])
axes[1].annotate("%.3f" % B[0][1], xy=(KS[0], B[0][1]), xytext=(1.05, 0.90),
                 fontsize=9.4, fontweight="bold", color=C["green"])
axes[1].annotate("%.3f" % B[-1][1], xy=(KS[-1], B[-1][1]), xytext=(12.0, 0.515),
                 fontsize=9.4, fontweight="bold", color=C["green"])
axes[1].axvspan(4.15, 5.25, color=C["amber"], alpha=0.16)
axes[1].text(4.68, 1.045, "the copies\noutvote it", ha="center", fontsize=9.0,
             fontweight="bold", color=C["amber"], linespacing=1.4)
fig.text(0.5, -0.33,
  "Same experiment, one change: which feature gets duplicated. On the left the duplicated feature was already\n"
  "the better one, so its copies only widen a gap that had already decided every case -- accuracy does not move\n"
  "by a single prediction. On the right the duplicated feature is the WEAKER one, and somewhere between four\n"
  "copies and five its votes outnumber the good feature's single vote. Confidence rises in both panels regardless.",
  ha="center", fontsize=9.2, color=C["muted"], linespacing=1.6)
save(fig, "robust")
