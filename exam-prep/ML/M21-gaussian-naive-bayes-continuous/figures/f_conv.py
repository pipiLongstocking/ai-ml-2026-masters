exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE
import numpy as np
fig, axes = plt.subplots(1, 2, figsize=(11.4, 4.2))
# left: the four candidate readings of the Yes-class spread
ax = axes[0]
cands = [("sd, $/n$\n(sklearn)", sd(HUM["Yes"], 0), C["blue"]),
         ("sd, $/(n{-}1)$\n= 1.1547", sd(HUM["Yes"], 1), C["green"]),
         ("1.15 read\nas $\\sigma$", 1.15, C["amber"]),
         ("1.15 read\nas $\\sigma^2$", math.sqrt(1.15), C["red"])]
xs = np.arange(len(cands))
vals = [c[1] for c in cands]
ax.bar(xs, vals, color=[c[2] for c in cands], width=0.56)
for i, v in enumerate(vals):
    ax.text(i, v + 0.025, "%.4f" % v, ha="center", fontsize=10,
            fontweight="bold", color=cands[i][2])
ax.set_xticks(xs); ax.set_xticklabels([c[0] for c in cands], fontsize=8.8)
ax.set_ylim(0, 1.42)
ax.set_ylabel("standard deviation used", fontsize=10)
ax.set_title("four readings of the deck's \u201c$\\sigma^2 = 1.15$\u201d",
             fontsize=10.8, fontweight="bold")
ax.axhline(sd(HUM["Yes"], 1), color=C["green"], ls=":", lw=1.6)
# right: the density each reading produces, against the deck's printed figure
ax = axes[1]
dens = [gauss(QHUM, mean(HUM["Yes"]), c[1]) for c in cands]
logs = [math.log10(d) for d in dens]
ax.bar(xs, logs, color=[c[2] for c in cands], width=0.56)
for i, (d, l) in enumerate(zip(dens, logs)):
    ax.text(i, l - 7, "$10^{%d}$" % round(l), ha="center", va="top",
            fontsize=9.6, fontweight="bold", color=cands[i][2])
ax.axhline(math.log10(DECK_PRINTED_DENSITY), color=C["ink"], ls="--", lw=2.0)
ax.annotate("the deck prints\n$0.15\\times10^{-95}$",
            xy=(3.62, math.log10(DECK_PRINTED_DENSITY)), xytext=(3.62, 26),
            ha="center", fontsize=9.2, fontweight="bold", color=C["ink"],
            linespacing=1.4,
            arrowprops=dict(arrowstyle="->", color=C["ink"], lw=1.5))
ax.set_xticks(xs); ax.set_xticklabels([c[0] for c in cands], fontsize=8.8)
ax.set_ylim(-168, 48)
ax.set_xlim(-0.6, 4.1)
ax.set_ylabel("$\\log_{10}$ of the density at $x=60$", fontsize=10)
ax.set_title("none of them reproduces the printed value",
             fontsize=10.8, fontweight="bold")
fig.text(0.5, -0.33,
  "Slide 39 labels 1.15 and 17.08 as variances, but they are standard deviations computed with the $(n{-}1)$\n"
  "denominator \u2014 and slide 38, one slide earlier, used the $/n$ variance instead. The printed density needs\n"
  "$\\sigma=1.1612$, which is neither. The good news: the query is so far from the Yes mean that every reading\n"
  "classifies it the same way, so the slip changes the arithmetic without changing the answer.",
  ha="center", fontsize=9.2, color=C["muted"], linespacing=1.6)
save(fig, "conv")
