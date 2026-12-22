exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE

fig, ax = plt.subplots(figsize=(9.4, 3.7))

for x, y in zip(X, Y):
    ax.plot([x], [0], "o", ms=15,
            color=C["green"] if y == 1 else C["red"], zorder=4)
    ax.text(x, 0, "+" if y == 1 else "\u2212", ha="center", va="center",
            fontsize=12, color="white", fontweight="bold", zorder=5)

k, lc, rc = BEST_STUMP[1]
ax.axvline(k, color=C["ink"], lw=2.2, ls="--", zorder=2)
ax.text(k, 0.40, "the best any single stump can do:\n$x \\leq %.2f$" % k,
        ha="center", fontsize=10, color=C["ink"], fontweight="bold")
row = stump_row(k, lc, rc)
for j, (x, p) in enumerate(zip(X, row)):
    if p != Y[j]:
        ax.plot([x], [-0.30], "x", ms=13, mew=3.0, color=C["red"], zorder=5)
ax.text(0.90, -0.46, "3 wrong", ha="center", fontsize=10,
        color=C["red"], fontweight="bold")

ax.axhline(0, color=C["grid"], lw=1.2, zorder=1)
ax.set_xlim(0.02, 1.08)
ax.set_ylim(-0.62, 0.72)
ax.set_yticks([])
ax.set_xticks(X)
ax.set_xticklabels(["%.1f" % x for x in X], fontsize=9.5)
for s in ("top", "right", "left"):
    ax.spines[s].set_visible(False)
ax.set_title("one threshold cannot carve out a middle block",
             fontsize=12.5, fontweight="bold", color=C["ink"])
ax.set_xlabel("x\n\n"
  "The labels run + + + \u2212 \u2212 \u2212 \u2212 + + +. A decision stump splits the line "
  "once, so it can only say\n\u201cpositive on the left, negative on the right\u201d "
  "or the reverse. Either way at least three points\nare wrong: 7/10 is the "
  "ceiling for EVERY member of the ensemble. The vote still gets 10/10.",
  fontsize=9.7, color=C["muted"], linespacing=1.55, labelpad=10)

save(fig, "stump")
