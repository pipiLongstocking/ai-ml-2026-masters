import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_hdr.py")).read())
fig, axes = plt.subplots(1, 2, figsize=(7.8, 3.9))
words = ["battle", "good", "fool", "wit"]
plays = ["As You\nLike It", "Twelfth\nNight", "Julius\nCaesar", "Henry V"]
M = np.array([[1,0,7,13],[114,80,62,89],[36,58,1,4],[20,15,2,3]])
ax = axes[0]
im = ax.imshow(np.log1p(M), cmap="Blues", aspect="auto")
ax.set_xticks(range(4)); ax.set_xticklabels(plays, fontsize=8)
ax.set_yticks(range(4)); ax.set_yticklabels(words, fontsize=9.5, fontweight="bold")
for i in range(4):
    for j in range(4):
        ax.text(j, i, M[i,j], ha="center", va="center", fontsize=11, fontweight="bold",
                color="white" if np.log1p(M[i,j])>3.2 else PALETTE["ink"])
ax.set_title("The term-document matrix", fontsize=10.5)
for s in ax.spines.values(): s.set_visible(False)
ax.tick_params(length=0)
ax = axes[1]
B, G, A, R = PALETTE["blue"], PALETTE["green"], PALETTE["amber"], PALETTE["red"]
pts = [("As You Like It", 1, 36, G), ("Twelfth Night", 0, 58, G),
       ("Julius Caesar", 7, 1, R), ("Henry V", 13, 4, R)]
for name, b, f, c in pts:
    ax.annotate("", xy=(b, f), xytext=(0, 0),
                arrowprops=dict(arrowstyle="-|>", color=c, lw=2.0, mutation_scale=14))
    ax.plot([b],[f], "o", ms=7, color=c)
    ax.annotate(name, (b, f), textcoords="offset points", xytext=(7, 5),
                fontsize=8.4, color=c, fontweight="bold")
ax.set_xlim(-1, 18); ax.set_ylim(-4, 70)
ax.set_xlabel("count of \"battle\""); ax.set_ylabel("count of \"fool\"")
ax.set_title("Each play is a point (2 of 4 dimensions)", fontsize=10.5)
ax.text(9, 48, "the two comedies\nland together", fontsize=8.6, color=G, style="italic", ha="center")
ax.text(13, 14, "the two histories\nland together", fontsize=8.6, color=R, style="italic", ha="center")
fig.suptitle("Documents as vectors: similar plays use similar words",
             fontsize=12, fontweight="bold", color=PALETTE["ink"], y=1.0)
save(fig, "f01_termdoc.png")
