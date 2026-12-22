exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE
import itertools

pairs = list(itertools.combinations(PPL, 2))
rows = sorted(pairs, key=lambda p: gpair(*p)[1])

fig, ax = plt.subplots(figsize=(7.8, 3.9))
ax.set_xlim(0, 5.9); ax.set_ylim(-1.15, len(rows))
ax.set_yticks([])
LBL = ["income", "profession", "tongue", "native place"]
COL = [C["blue"], C["purple"], C["amber"], C["green"]]

for i, (a, b) in enumerate(rows):
    parts, tot, g = gpair(a, b)
    y = len(rows) - 1 - i
    left = 0.0
    for j, p in enumerate(parts):
        if p > 1e-9:
            ax.barh(y, p, left=left, height=0.5, color=COL[j], alpha=0.8,
                    edgecolor="#0b1020", linewidth=0.8)
            if p > 0.28:
                ax.text(left + p / 2, y, "%.2f" % p, ha="center", va="center",
                        fontsize=7.2, color="#0b1020", fontweight="bold")
        left += p
    ax.text(-0.06, y, "%s \u2013 %s" % (a, b), ha="right", va="center",
            fontsize=8.4, color=C["ink"])
    ax.text(tot + 0.07, y + 0.13, "sum %.4f" % tot, va="center",
            fontsize=7.6, color=C["ink"])
    ax.text(tot + 0.07, y - 0.17, "Gower %.4f" % g, va="center",
            fontsize=7.6, color=C["muted"])

lo, hi = rows[0], rows[-1]
ax.text(5.0, len(rows) - 1, "\u2605 most\n   similar", va="center",
        fontsize=8.0, color=C["green"], fontweight="bold", linespacing=1.4)
ax.text(5.0, 0, "\u2605 most\n   dissimilar", va="center",
        fontsize=8.0, color=C["red"], fontweight="bold", linespacing=1.4)

for j, (lab, col) in enumerate(zip(LBL, COL)):
    ax.add_patch(plt.Rectangle((0.42 + j * 0.92, -1.02), 0.16, 0.2,
                               color=col, alpha=0.85, clip_on=False))
    ax.text(0.63 + j * 0.92, -0.92, lab, fontsize=7.8, color=col, va="center")

ax.set_xlabel("sum of the four per-attribute distances   "
              "(Gower divides this by 4)\n\n"
              "Every bar is built from four numbers, each already squeezed "
              "into $[0,1]$: a normalised income gap,\n"
              "two 0-or-1 category mismatches, and a rank gap over its range. "
              "That is the whole of Gower \u2014 put every\n"
              "attribute on the same footing first, then average.",
              fontsize=8.0, linespacing=1.5)
ax.grid(True, axis="x", color=C["grid"], lw=0.5, alpha=0.5)
save(fig, "gower")
