import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_hdr.py")).read())
fig, ax = plt.subplots(figsize=(7.8, 4.0)); ax.axis("off")
ax.set_xlim(0, 10); ax.set_ylim(0, 6.6)
cols = [PALETTE["ink"], PALETTE["blue"], PALETTE["green"], PALETTE["amber"], PALETTE["purple"], PALETTE["red"]]
steps = [
    ("raw text", "\"The cats weren't running, were they?\""),
    ("remove punctuation", "The cats werent running were they"),
    ("tokenization", "[The] [cats] [werent] [running] [were] [they]"),
    ("lowercase", "[the] [cats] [werent] [running] [were] [they]"),
    ("remove stop words", "[cats] [werent] [running]"),
    ("lemmatize / stem", "[cat] [be+not] [run]"),
]
for i, ((name, val), c) in enumerate(zip(steps, cols)):
    y = 5.55 - i * 0.95
    ax.add_patch(FancyBboxPatch((0.15, y - 0.3), 2.5, 0.62, boxstyle="round,pad=0.03,rounding_size=0.1",
                                fc=c, ec=c, lw=0, zorder=2))
    ax.text(1.4, y + 0.01, name, ha="center", va="center", fontsize=8.8, color="white", fontweight="bold", zorder=3)
    ax.text(2.95, y + 0.01, val, ha="left", va="center", fontsize=9.2, color=PALETTE["ink"], family="monospace")
    if i < len(steps) - 1:
        arrow(ax, (1.4, y - 0.33), (1.4, y - 0.62), PALETTE["grid"], 1.6)
ax.text(5.0, 0.18, "Each step throws information away. Throwing away the wrong thing\n(\"not\", in sentiment analysis) quietly ruins the model downstream.",
        ha="center", fontsize=8.6, color=PALETTE["muted"], style="italic")
ax.set_title("The standard pre-processing pipeline")
save(fig, "f09_preprocess.png")
