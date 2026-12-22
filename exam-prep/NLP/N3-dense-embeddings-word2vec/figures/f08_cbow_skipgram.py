import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_hdr.py")).read())
fig, axes = plt.subplots(1, 2, figsize=(7.9, 4.0))
B, G, A, P = PALETTE["blue"], PALETTE["green"], PALETTE["amber"], PALETTE["purple"]
def diagram(ax, title, col, inward):
    ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 10)
    ax.set_title(title, fontsize=11.5, color=col, fontweight="bold", pad=10)
    ctxs = [("I", 8.6), ("am", 6.9), ("because", 3.3), ("I", 1.6)]
    for name, y in ctxs:
        rbox(ax, 0.3, y-0.55, 2.5, 1.1, name, col, fs=9.5)
    rbox(ax, 6.6, 4.45, 3.0, 1.1, "happy", A, fs=10.5)
    rbox(ax, 3.7, 4.45, 2.0, 1.1, "sum", P, fs=9) if inward else None
    for name, y in ctxs:
        if inward:
            arrow(ax, (2.9, y), (3.65, 5.0), col, 1.5)
        else:
            arrow(ax, (6.5, 5.0), (2.9, y), A, 1.5)
    if inward:
        arrow(ax, (5.75, 5.0), (6.55, 5.0), P, 1.9)
    ax.text(1.55, 9.9, "context", ha="center", fontsize=9, color=col, style="italic")
    ax.text(8.1, 9.9, "centre", ha="center", fontsize=9, color=A, style="italic")
diagram(axes[0], "CBOW", B, True)
diagram(axes[1], "Skip-gram", G, False)
axes[0].text(5, 0.1, "context  →  predict the centre word", ha="center",
             fontsize=9.5, color=B, fontweight="bold")
axes[1].text(5, 0.1, "centre word  →  predict the context", ha="center",
             fontsize=9.5, color=G, fontweight="bold")
fig.suptitle("Same corpus, opposite directions: \"I am ___ because I am learning\"",
             fontsize=12, fontweight="bold", color=PALETTE["ink"], y=0.99)
save(fig, "f08_cbow_skipgram.png")
