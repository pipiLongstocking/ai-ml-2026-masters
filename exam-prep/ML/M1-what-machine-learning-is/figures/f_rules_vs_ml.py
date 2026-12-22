exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
fig, axes = plt.subplots(1, 2, figsize=(11.4, 4.3))
C = PALETTE
for ax in axes:
    ax.set_xlim(0, 10); ax.set_ylim(0, 7.4); ax.axis("off")

ax = axes[0]
ax.text(5, 7.0, "The rules-first way", ha="center", fontsize=13, fontweight="bold", color=C["ink"])
rbox(ax, 3.3, 5.6, 3.4, 0.85, "Study the problem", C["blue"], fs=10.5)
rbox(ax, 3.3, 4.2, 3.4, 0.85, "Write the rules", C["blue"], fs=10.5)
rbox(ax, 3.3, 2.8, 3.4, 0.85, "Evaluate", C["blue"], fs=10.5)
rbox(ax, 3.3, 1.4, 3.4, 0.85, "Ship it", C["purple"], fs=10.5)
for y0, y1 in [(5.6, 5.05), (4.2, 3.65), (2.8, 2.25)]:
    arrow(ax, (5.0, y0), (5.0, y1), C["muted"])
arrow(ax, (3.3, 3.22), (2.35, 3.22), C["red"])
arrow(ax, (2.35, 3.22), (2.35, 6.02), C["red"])
arrow(ax, (2.35, 6.02), (3.3, 6.02), C["red"])
ax.text(1.35, 4.62, "analyse the errors\nby hand", ha="center", va="center",
        fontsize=9, color=C["red"], rotation=90)
ax.text(8.45, 3.6, "the rule list\ngrows without\nend", ha="center", va="center",
        fontsize=9.5, color=C["red"], style="italic")

ax = axes[1]
ax.text(5, 7.0, "The machine-learning way", ha="center", fontsize=13, fontweight="bold", color=C["ink"])
rbox(ax, 3.3, 5.6, 3.4, 0.85, "Study the problem", C["green"], fs=10.5)
rbox(ax, 3.3, 4.2, 3.4, 0.85, "Train a model", C["green"], fs=10.5)
rbox(ax, 3.3, 2.8, 3.4, 0.85, "Evaluate", C["green"], fs=10.5)
rbox(ax, 3.3, 1.4, 3.4, 0.85, "Ship it", C["purple"], fs=10.5)
for y0, y1 in [(5.6, 5.05), (4.2, 3.65), (2.8, 2.25)]:
    arrow(ax, (5.0, y0), (5.0, y1), C["muted"])
arrow(ax, (3.3, 3.22), (2.35, 3.22), C["green"])
arrow(ax, (2.35, 3.22), (2.35, 4.62), C["green"])
arrow(ax, (2.35, 4.62), (3.3, 4.62), C["green"])
ax.text(1.35, 3.92, "more data,\nretrain", ha="center", va="center",
        fontsize=9, color=C["green"], rotation=90)
ax.text(8.45, 3.6, "the loop closes\non data, not\non you", ha="center", va="center",
        fontsize=9.5, color=C["green"], style="italic")
fig.tight_layout()
save(fig, "rules_vs_ml.png")
