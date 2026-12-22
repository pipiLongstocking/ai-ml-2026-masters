exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE
import numpy as np
Cs = (0.01, 0.1, 1, 10, 100, 1000)
XA, YA = regime_a(); XB, YB = regime_b()
ra = sweep(XA, YA, Cs); rb = sweep(XB, YB, Cs)
fig, axes = plt.subplots(1, 3, figsize=(13.2, 4.3))
# -- panel 1 & 2: two boundaries on regime A ----------------------------
for ax, Ci in zip(axes[:2], (0.01, 1000)):
    r = [d for d in ra if d["C"] == Ci][0]
    w, b = r["w"], r["b"]
    pos = XA[YA > 0]; neg = XA[YA < 0]
    ax.scatter(neg[:,0], neg[:,1], s=34, c=C["blue"], alpha=0.8,
               edgecolor="none", zorder=4)
    ax.scatter(pos[:,0], pos[:,1], s=34, c=C["red"], marker="s",
               alpha=0.8, edgecolor="none", zorder=4)
    xs = np.linspace(-4.2, 4.2, 40)
    for off, st, cc in ((0,"-",C["ink"]), (1,"--",C["muted"]), (-1,"--",C["muted"])):
        ax.plot(xs, (off - b - w[0]*xs)/w[1], color=cc, lw=2.2 if off==0 else 1.1,
                ls=st, zorder=5)
    ax.fill_between(xs, (-1-b-w[0]*xs)/w[1], (1-b-w[0]*xs)/w[1],
                    color=C["fill"], alpha=0.45, zorder=1)
    ax.set_xlim(-4.2, 4.2); ax.set_ylim(-3.2, 3.2)
    ax.set_xticks([]); ax.set_yticks([])
    ax.set_title("$C=%g$:  margin %.2f,  %d SVs" % (Ci, r["margin"], r["nsv"]),
                 fontsize=11, fontweight="bold")
# -- panel 3: the sweep --------------------------------------------------
ax = axes[2]
x = np.arange(len(Cs))
ax.plot(x, [d["margin"] for d in ra], "o-", color=C["blue"], lw=2.2,
        ms=7, label="margin width")
ax2 = ax.twinx()
ax2.plot(x, [d["nsv"] for d in ra], "s--", color=C["amber"], lw=2.0,
         ms=6, label="support vectors")
ax2.plot(x, [d["err"] for d in ra], "^:", color=C["purple"], lw=2.2,
         ms=8, label="training errors (flat!)")
ax2.set_ylim(-1, max(d["nsv"] for d in ra)*1.35)
for xi, d in list(zip(x, ra))[::5]:
    ax2.annotate("%d" % d["err"], xy=(xi, d["err"]), xytext=(xi, d["err"]+3.2),
                 color=C["purple"], fontsize=9, fontweight="bold", ha="center")
ax.set_xticks(x); ax.set_xticklabels([("%g"%c) for c in Cs], fontsize=9)
ax.set_xlabel("$C$", fontsize=10)
ax.set_ylabel("margin width", color=C["blue"], fontsize=10)
ax2.set_ylabel("count", color=C["amber"], fontsize=10)
ax.tick_params(axis="y", labelcolor=C["blue"])
ax2.tick_params(axis="y", labelcolor=C["amber"])
h1, l1 = ax.get_legend_handles_labels(); h2, l2 = ax2.get_legend_handles_labels()
ax.legend(h1+h2, l1+l2, fontsize=8.6, loc="upper center", framealpha=0.95, ncol=1)
ax.set_title("raising $C$ buys margin, not accuracy", fontsize=11,
             fontweight="bold")
fig.text(0.5, -0.26,
  "Left and middle: the SAME 80 points at two values of $C$. Cheap violations ($C=0.01$)\n"
  "buy a wide band that swallows half the data; expensive ones ($C=1000$) pull it tight.\n"
  "Right: across the sweep the margin falls from %.1f to %.1f and the support vectors from\n"
  "%d to %d \u2014 but the training-error count never leaves %d. Those four points sit so deep in\n"
  "the wrong class that no straight line rescues them, so here $C$ cannot buy accuracy\n"
  "however high you push it. It only ever buys margin."
  % (ra[0]["margin"], ra[-1]["margin"], ra[0]["nsv"], ra[-1]["nsv"], ra[0]["err"]),
  ha="center", fontsize=9.6, color=C["muted"], linespacing=1.6)
save(fig, "cparam")
