exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE
fig, ax = plt.subplots(figsize=(11.4, 5.2))
ax.set_xlim(0, 100); ax.set_ylim(-2, 58); ax.axis("off")
steps = [("1", "Is every row in this node\nthe SAME class?",
          "then make it a LEAF\nlabelled that class", C["green"]),
         ("2", "Are there no attributes left,\nor no rows at all?",
          "then make it a LEAF\nlabelled with the\nMAJORITY class", C["amber"]),
         ("3", "Otherwise: score every\nremaining attribute by\nINFORMATION GAIN",
          "split on the winner,\nand recurse into each\nbranch with that\nattribute removed", C["blue"])]
for i, (n, q, a, col) in enumerate(steps):
    y = 42 - i*16
    ax.add_patch(FancyBboxPatch((4, y-6.2), 40, 12.4, boxstyle="round,pad=0.4",
                                fc="white", ec=col, lw=1.9, zorder=3))
    ax.add_patch(FancyBboxPatch((2.0, y-2.2), 4.6, 4.6, boxstyle="circle,pad=0.1",
                                fc=col, ec=col, lw=1.5, zorder=5))
    ax.text(4.3, y, n, ha="center", va="center", fontsize=10,
            color="white", fontweight="bold", zorder=6)
    ax.text(25, y, q, ha="center", va="center", fontsize=8.8,
            color=C["ink"], zorder=4)
    ax.annotate("", xy=(56, y), xytext=(45, y),
                arrowprops=dict(arrowstyle="-|>", color=col, lw=2.0))
    ax.add_patch(FancyBboxPatch((57, y-6.2), 38, 12.4, boxstyle="round,pad=0.4",
                                fc=col, ec=col, lw=1.6, alpha=0.14, zorder=3))
    ax.add_patch(FancyBboxPatch((57, y-6.2), 38, 12.4, boxstyle="round,pad=0.4",
                                fc="none", ec=col, lw=1.6, zorder=4))
    ax.text(76, y, a, ha="center", va="center", fontsize=8.8,
            color=col, zorder=5, fontweight="bold")
    if i < 2:
        ax.annotate("", xy=(24, y-9.8), xytext=(24, y-6.4),
                    arrowprops=dict(arrowstyle="-|>", color=C["muted"], lw=1.6))
        ax.text(26.5, y-8.1, "no", fontsize=7.8, color=C["muted"])
ax.annotate("", xy=(24, 50.4), xytext=(24, 55.4),
            arrowprops=dict(arrowstyle="-|>", color=C["muted"], lw=1.6))
ax.text(26, 56.2, "a node, holding some rows", fontsize=8.2, color=C["muted"], va="center")
ax.text(50, -0.6,
        "That is the whole of ID3. The only genuinely clever line is step 3, and even that is "
        "just \u201ctry every\nattribute, keep the one that reduces entropy most.\u201d It is GREEDY: "
        "it never reconsiders a split it has made.",
        ha="center", fontsize=8.6, color=C["ink"], style="italic")
fig.tight_layout()
save(fig, "hunt")
