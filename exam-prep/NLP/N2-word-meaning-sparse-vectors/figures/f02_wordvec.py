import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_hdr.py")).read())
fig, axes = plt.subplots(1, 2, figsize=(7.8, 3.9))
B, G, R, P = PALETTE["blue"], PALETTE["green"], PALETTE["red"], PALETTE["purple"]
ax = axes[0]
rows = ["cherry", "strawberry", "digital", "information"]
cols = ["pie", "sugar", "data", "computer"]
M = np.array([[442, 25, 8, 2],[60, 19, 1, 0],[5, 4, 1683, 1670],[5, 13, 3982, 3325]])
im = ax.imshow(np.log1p(M), cmap="Purples", aspect="auto")
ax.set_xticks(range(4)); ax.set_xticklabels(cols, fontsize=9)
ax.set_yticks(range(4)); ax.set_yticklabels(rows, fontsize=9.5, fontweight="bold")
for i in range(4):
    for j in range(4):
        ax.text(j, i, M[i,j], ha="center", va="center", fontsize=9.5, fontweight="bold",
                color="white" if np.log1p(M[i,j])>5.5 else PALETTE["ink"])
ax.set_title("The word-word (term-context) matrix", fontsize=10.5)
for s in ax.spines.values(): s.set_visible(False)
ax.tick_params(length=0)
ax.text(1.5, 3.95, "cell = times the column word appeared in a window around the row word",
        ha="center", fontsize=7.6, color=PALETTE["muted"], transform=ax.transData)
ax = axes[1]
pts = [("cherry", 2, 442, R), ("digital", 1670, 5, B), ("information", 3325, 5, G)]
for name, x, y, c in pts:
    ax.annotate("", xy=(x, y), xytext=(0, 0),
                arrowprops=dict(arrowstyle="-|>", color=c, lw=2.2, mutation_scale=14))
    ax.annotate(name, (x, y), textcoords="offset points", xytext=(8, 6),
                fontsize=9, color=c, fontweight="bold")
ax.set_xlim(-150, 3900); ax.set_ylim(-20, 520)
ax.set_xlabel("count of \"computer\" nearby"); ax.set_ylabel("count of \"pie\" nearby")
ax.set_title("Each word is a point too", fontsize=10.5)
ax.text(1900, 300, "digital and information point\nalmost the same way;\ncherry points elsewhere",
        fontsize=8.4, color=PALETTE["muted"], style="italic", ha="center")
fig.suptitle("Words as vectors: similar words keep similar company",
             fontsize=12, fontweight="bold", color=PALETTE["ink"], y=1.0)
save(fig, "f02_wordvec.png")
