import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_hdr.py")).read())
fig, ax = plt.subplots(figsize=(7.6, 3.9)); ax.axis("off")
ax.set_xlim(0, 100); ax.set_ylim(0, 48)
B, G, A, P, R = PALETTE["blue"], PALETTE["green"], PALETTE["amber"], PALETTE["purple"], PALETTE["red"]
def mat(x0, y0, w, h, title, col, rowlab):
    ax.add_patch(FancyBboxPatch((x0, y0), w, h, boxstyle="round,pad=0.2,rounding_size=0.5",
                                fc=PALETTE["fill"], ec=col, lw=2.0))
    ax.text(x0+w/2, y0+h+4.0, title, ha="center", fontsize=11, color=col, fontweight="bold")
    for i in range(5):
        yy = y0+h-3.4-i*(h-6)/4.4
        ax.plot([x0+3, x0+w-3], [yy, yy], color=col, lw=0.8, alpha=.35)
    ax.text(x0-2.5, y0+h/2, rowlab, ha="right", va="center", fontsize=8.6,
            color=PALETTE["muted"], rotation=90)
    ax.text(x0+w/2, y0-3.4, "d dimensions", ha="center", fontsize=8.6, color=PALETTE["muted"])
mat(16, 12, 24, 26, "W  (target)", B, "|V| words")
mat(58, 12, 24, 26, "C  (context)", G, "|V| words")
ax.text(49, 25, "+", ha="center", va="center", fontsize=22, color=PALETTE["ink"], fontweight="bold")
ax.text(50, 44.5, "Skip-gram learns TWO embeddings for every word",
        ha="center", fontsize=11.5, color=PALETTE["ink"], fontweight="bold")
ax.add_patch(FancyBboxPatch((26, 1.2), 48, 7.2, boxstyle="round,pad=0.2,rounding_size=0.5",
                            fc="white", ec=P, lw=1.8))
ax.text(50, 4.8, r"one vector per word:  $\mathbf{w}_i + \mathbf{c}_i$",
        ha="center", va="center", fontsize=11, color=P, fontweight="bold")
arrow(ax, (28, 11.4), (38, 8.8), B, 1.7)
arrow(ax, (70, 11.4), (62, 8.8), G, 1.7)
ax.text(28, 20, "the word\nas a target", ha="center", fontsize=8.4, color=B, linespacing=1.4)
ax.text(70, 20, "the word\nas a context", ha="center", fontsize=8.4, color=G, linespacing=1.4)
ax.set_title("The two parameter matrices, and how they are combined at the end")
save(fig, "f04_two_matrices.png")
