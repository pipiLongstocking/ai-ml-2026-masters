exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE

fig, ax = plt.subplots(figsize=(6.6, 5.2))
R = ranked()

RINGS = [(3, C["green"]), (5, C["amber"]), (7, C["red"])]
for k, col in RINGS:
    d = vote(k)[3]
    ax.add_patch(plt.Circle(QP, d + 0.07, fill=False, ec=col, lw=2.0,
                            ls=(0, (5, 3)), zorder=1))

for n, p, c, d in R:
    col = C["green"] if c == 1 else C["red"]
    ax.scatter(*p, s=190, c=col, zorder=4, edgecolors="#0b1020", linewidths=1.4)
    ax.text(p[0], p[1] - 0.005, "+" if c == 1 else "\u2212", ha="center",
            va="center", fontsize=12, fontweight="bold", color="#0b1020", zorder=5)
    ax.text(p[0] - 0.26, p[1] + 0.20, n, fontsize=7.2, color=C["muted"], zorder=5)

ax.scatter(*QP, s=250, marker="*", c=C["amber"], zorder=6,
           edgecolors="#0b1020", linewidths=1.2)
ax.text(QP[0], QP[1] + 0.40, "query (1, 1)", fontsize=8.0, ha="center",
        fontweight="bold", color=C["amber"], zorder=6)

# The outermost ring reaches y = -1.07, and X4 sits at (1, -1), so the
# verdict strip goes BELOW all of it rather than into the corner.
for i, (k, col) in enumerate(RINGS):
    pos, neg, verdict, d = vote(k)
    y = -2.35 - i * 0.56
    ax.plot([-2.45, -2.05], [y, y], color=col, lw=2.2, ls=(0, (5, 3)))
    ax.text(-1.92, y, "k = %d    %d\u2009+   %d\u2009\u2212    \u2192  %s"
            % (k, pos, neg, "POSITIVE" if verdict else "NEGATIVE"),
            fontsize=8.4, fontweight="bold", color=col, va="center")

ax.set_xlim(-2.7, 3.6); ax.set_ylim(-4.25, 3.9)
ax.set_aspect("equal")
ax.set_xlabel("x\u2081\n\nThree Positives sit at distance 1, so small k\n"
              "is unanimous. Widen the ring to 2 and four\n"
              "Negatives arrive at once \u2014 so the verdict\n"
              "flips between k = 5 and k = 7.",
              fontsize=8.0, linespacing=1.5)
ax.set_ylabel("x\u2082", fontsize=8.6)
ax.grid(True, color=C["grid"], lw=0.5, alpha=0.5)
save(fig, "knn")
