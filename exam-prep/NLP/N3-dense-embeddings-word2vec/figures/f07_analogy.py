import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_hdr.py")).read())
fig, ax = plt.subplots(figsize=(7.0, 4.2))
B, G, R, P, A = PALETTE["blue"], PALETTE["green"], PALETTE["red"], PALETTE["purple"], PALETTE["amber"]
man, woman = np.array([1.0, 1.0]), np.array([1.0, 2.6])
king = np.array([3.3, 1.2]); queen = king + (woman - man)
for v, n, c in [(man,"man",B),(woman,"woman",P),(king,"king",A)]:
    ax.annotate("", xy=v, xytext=(0,0), arrowprops=dict(arrowstyle="-|>", color=c, lw=2.2, mutation_scale=14))
    ax.plot(*v, "o", ms=8, color=c)
    ax.annotate(n, v, textcoords="offset points", xytext=(9, -4), fontsize=11, color=c, fontweight="bold")
ax.plot(*queen, "o", ms=11, mfc="none", mec=G, mew=2.6)
ax.annotate("queen", queen, textcoords="offset points", xytext=(11, -2),
            fontsize=11, color=G, fontweight="bold")
for p0, p1, c in [(man, woman, P), (king, queen, G)]:
    ax.annotate("", xy=p1, xytext=p0,
                arrowprops=dict(arrowstyle="-|>", color=c, lw=2.2, ls="--", mutation_scale=13))
mid1 = (man + woman)/2; mid2 = (king + queen)/2
ax.text(mid1[0]-0.12, mid1[1], "the same\noffset", fontsize=8.6, color=P, ha="right",
        fontweight="bold", linespacing=1.35)
ax.text(mid2[0]+0.14, mid2[1], "the same\noffset", fontsize=8.6, color=G, ha="left",
        fontweight="bold", linespacing=1.35)
for p0, p1 in [(man, king), (woman, queen)]:
    ax.plot([p0[0], p1[0]], [p0[1], p1[1]], color=PALETTE["grid"], lw=1.2, ls=":")
ax.set_xlim(0, 5.4); ax.set_ylim(0, 3.5)
ax.set_xticks([]); ax.set_yticks([])
ax.text(0.15, 3.25, r"$\mathbf{king}-\mathbf{man}+\mathbf{woman}\;\approx\;\mathbf{queen}$",
        fontsize=13, color=PALETTE["ink"], va="top")
ax.text(0.15, 2.88, r"Paris $-$ France $+$ Italy $\approx$ Rome", fontsize=10,
        color=PALETTE["muted"], va="top")
ax.set_title("The parallelogram model: a relation becomes a direction in the space")
save(fig, "f07_analogy.png")
