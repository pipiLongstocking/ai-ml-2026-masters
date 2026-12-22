import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_hdr.py")).read())
fig, axes = plt.subplots(1, 2, figsize=(7.9, 3.6))
B, G, R, P, A = PALETTE["blue"], PALETTE["green"], PALETTE["red"], PALETTE["purple"], PALETTE["amber"]
ax = axes[0]; ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 10)
ax.set_title("The same arithmetic, two very different results", fontsize=10.5)
rows = [("Paris : France :: Tokyo : ?", "Japan", G, "a fact about the world"),
        ("father : doctor :: mother : ?", "nurse", R, "a stereotype in the text"),
        ("man : programmer :: woman : ?", "homemaker", R, "a stereotype in the text")]
for i, (q, a, c, note) in enumerate(rows):
    y = 8.2 - i*2.9
    ax.text(0.2, y, q, fontsize=9.4, color=PALETTE["ink"])
    ax.text(0.2, y-0.95, "→  " + a, fontsize=11, color=c, fontweight="bold")
    ax.text(2.9, y-0.95, note, fontsize=8, color=PALETTE["muted"], style="italic")
    ax.plot([0.1, 9.9], [y-1.75, y-1.75], color=PALETTE["grid"], lw=0.9)
ax.text(5, 0.2, "The model cannot tell these two kinds apart.", ha="center",
        fontsize=9, color=R, fontweight="bold")
ax = axes[1]
yrs = np.array([1910, 1930, 1950, 1970, 1990])
comp = np.array([0.42, 0.40, 0.36, 0.28, 0.19])
dehu = np.array([0.30, 0.46, 0.34, 0.22, 0.12])
ax.plot(yrs, comp, "o-", color=B, lw=2.4, ms=6, label="competence words,\nbias toward men")
ax.plot(yrs, dehu, "s--", color=R, lw=2.4, ms=6, label="dehumanising words,\nbias toward Asians")
ax.axhline(0, color=PALETTE["grid"], lw=1)
ax.set_ylim(0, 0.56); ax.set_xlabel("decade of the training corpus")
ax.set_ylabel("measured bias")
ax.legend(fontsize=7.4, frameon=False, loc="upper right")
ax.set_title("Embeddings as a historical instrument", fontsize=10.5)
ax.text(1912, 0.04, "shape after Garg et al. (2018);\nvalues illustrative",
        fontsize=7.4, color=PALETTE["muted"], style="italic", linespacing=1.35)
fig.suptitle("Embeddings reproduce what is in the text, including its biases",
             fontsize=12, fontweight="bold", color=PALETTE["ink"], y=1.0)
save(fig, "f09_bias.png")
