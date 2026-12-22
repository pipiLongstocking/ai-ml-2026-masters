exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
C = PALETTE
fig, ax = plt.subplots(figsize=(11.4, 3.9))
ax.set_xlim(0, 12); ax.set_ylim(0, 5.4); ax.axis("off")
ax.text(6, 5.05, "Tens of thousands of ML algorithms, hundreds more every year — and every one of them is these three parts",
        ha="center", fontsize=10.8, color=C["ink"], fontweight="bold")
P = [("Data\nrepresentation", C["blue"], "how the objects and\nattributes become numbers\nthe algorithm can touch", "M2, M3"),
     ("Parameter\noptimization", C["green"], "the search for the\nparameters that score best\non the objective", "M4, M5"),
     ("Model evaluation\nand selection", C["amber"], "how you decide this model\nis better than that one,\nhonestly", "M6, M9, M13")]
for i, (name, col, desc, where) in enumerate(P):
    x = 0.5 + i*3.85
    ax.add_patch(FancyBboxPatch((x, 1.25), 3.4, 2.95,
                                boxstyle="round,pad=0.05,rounding_size=0.16",
                                fc="white", ec=col, lw=2.1, zorder=2))
    ax.text(x + 1.7, 3.72, name, ha="center", va="center", fontsize=11.5,
            color=col, fontweight="bold", zorder=3)
    ax.text(x + 1.7, 2.62, desc, ha="center", va="center", fontsize=9, color=C["ink"], zorder=3)
    ax.text(x + 1.7, 1.6, where, ha="center", va="center", fontsize=9,
            color=col, family="monospace", fontweight="bold", zorder=3)
    if i < 2:
        ax.text(x + 3.63, 2.7, "+", ha="center", va="center", fontsize=17, color=C["muted"])
ax.text(6, 0.6, "Choosing an algorithm is really three choices. Most of this course is about making them one at a time.",
        ha="center", fontsize=9.6, color=C["muted"], style="italic")
fig.tight_layout(); save(fig, "nutshell.png")
