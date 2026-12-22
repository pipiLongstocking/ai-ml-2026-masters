exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
C = PALETTE
import numpy as np
# the deck's own SORTED list -- the one its Q1/Q2/Q3 arithmetic actually uses
S = [10, 11, 11, 11, 12, 12, 13, 14, 14, 15, 17, 22]
Q1, Q2, Q3 = 11.0, 12.5, 14.5
IQR = Q3 - Q1
lo, hi = Q1 - 1.5*IQR, Q3 + 1.5*IQR

fig, (ax, bx) = plt.subplots(2, 1, figsize=(10.4, 4.0),
                             gridspec_kw={"height_ratios": [1.5, 1.0], "hspace": 0.45})

ax.set_xlim(0, 26); ax.set_ylim(-1.15, 2.05); ax.set_yticks([])
ax.axvspan(lo, hi, color=C["fill"], alpha=0.55, zorder=0)
for v in S:
    out = v < lo or v > hi
    ax.plot([v], [0], "o", ms=9, color=C["red"] if out else C["blue"],
            mec="white", mew=0.8, zorder=4)
ax.plot([Q1, Q3], [0.62, 0.62], lw=9, color=C["blue"], alpha=0.30, solid_capstyle="butt", zorder=2)
for q, lab, col, yl, ha in ((Q1, "Q1 = 11", C["blue"], 0.92, "right"),
                            (Q2, "Q2 = 12.5", C["ink"], 1.14, "center"),
                            (Q3, "Q3 = 14.5", C["blue"], 0.92, "left")):
    ax.plot([q, q], [0.45, 0.80], lw=1.8, color=col, zorder=3)
    ax.text(q + (0.3 if ha == "left" else (-0.3 if ha == "right" else 0)), yl,
            lab, ha=ha, fontsize=8.0, color=col)
ax.annotate("", xy=(Q1, 0.30), xytext=(Q3, 0.30),
            arrowprops=dict(arrowstyle="<->", color=C["ink"], lw=1.2))
ax.plot([Q1, Q3], [0.30, 0.30], lw=4, color="white", zorder=1)
ax.text((Q1+Q3)/2, 0.14, "IQR = 3.5", ha="center", fontsize=8.4, color=C["ink"])
for b, lab in ((lo, "lower fence\n5.75"), (hi, "upper fence\n19.75")):
    ax.plot([b, b], [-0.30, 0.30], lw=1.4, ls="--", color=C["amber"])
    ax.text(b, -0.38, lab, ha="center", va="top", fontsize=7.8, color=C["amber"])
ax.annotate("22  —  the outlier", xy=(22, 0.10), xytext=(22.1, 1.62),
            ha="center", fontsize=8.6, color=C["red"],
            arrowprops=dict(arrowstyle="->", color=C["red"], lw=1.3))
ax.plot([2], [0], marker="o", ms=10, markerfacecolor="none",
        markeredgecolor=C["red"], markeredgewidth=1.8, linestyle="none", zorder=5)
ax.annotate("", xy=(2.0, 0.17), xytext=(2.55, 0.90),
            arrowprops=dict(arrowstyle="->", color=C["red"], lw=1.1,
                            linestyle=(0, (2, 2))))
ax.text(1.55, 0.02, "2", ha="right", va="center", fontsize=8.6, color=C["red"])
ax.text(2.4, 0.99, "the 2 in the deck's raw line is missing\nfrom its sorted line. If it were real it\nwould be a SECOND outlier \u2014 it sits\nbelow the 5.75 fence.", ha="left", va="bottom", fontsize=7.2, color=C["red"])
ax.set_xlabel("value", fontsize=8.6)
ax.set_title("IQR rule on the deck's own sorted data: 10, 11, 11, 11, 12, 12, 13, 14, 14, 15, 17, 22",
             fontsize=9.2, color=C["ink"], pad=7)

bx.set_xlim(-4.6, 4.6); bx.set_ylim(0, 0.46); bx.axis("off")
x = np.linspace(-4.4, 4.4, 500)
y = np.exp(-x**2/2)/np.sqrt(2*np.pi)
bx.plot(x, y, color=C["green"], lw=1.6)
m = (x >= -3) & (x <= 3)
bx.fill_between(x[m], y[m], color=C["green"], alpha=0.16)
for s in (-3, 3):
    bx.plot([s, s], [0, 0.42], lw=1.4, ls="--", color=C["amber"])
bx.text(0, 0.20, "99.7% of a normal variable\nlies inside μ ± 3σ", ha="center",
        fontsize=8.2, color=C["ink"])
bx.text(-3, -0.012, "μ − 3σ", ha="center", va="top", fontsize=7.8, color=C["amber"])
bx.text(3, -0.012, "μ + 3σ", ha="center", va="top", fontsize=7.8, color=C["amber"])
bx.text(3.9, 0.30, "μ = 50, σ = 5\n→ keep 35 to 65", fontsize=7.8, color=C["muted"], ha="center")
bx.set_title("the 3-sigma rule: the same job, but it assumes the column is normal",
             fontsize=9.0, color=C["ink"], pad=4)
save(fig, "iqr")
