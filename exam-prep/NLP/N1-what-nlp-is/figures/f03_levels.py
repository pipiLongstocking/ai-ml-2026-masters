import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_hdr.py")).read())
fig, ax = plt.subplots(figsize=(7.8, 5.0)); ax.axis("off")
ax.set_xlim(0, 12.2); ax.set_ylim(0, 6.8)
rows = [
    ("Discourse",    "how the previous sentence changes this one", "\"Chetana finished her PhD. She is now a Professor.\"", PALETTE["purple"]),
    ("Pragmatic",    "how the situation of use changes meaning",   "\"She cuts a banana with a pen.\" - no useful use", PALETTE["red"]),
    ("Semantic",     "what words mean, combined into sentence meaning", "\"Green ideas have large noses.\" - meaningless", PALETTE["amber"]),
    ("Syntactic",    "how words combine into well-formed sentences", "\"Large have green ideas nose.\" - ungrammatical", PALETTE["green"]),
    ("Lexical",      "which words exist, and their categories",      "\"friendful\", \"beautyship\" - not words", PALETTE["blue"]),
    ("Morphological","how words are built from morphemes",           "friend + -ly  ->  friendly  (noun -> adjective)", PALETTE["ink"]),
]
for i, (name, what, ex, c) in enumerate(reversed(rows)):
    y = 0.35 + i * 1.03
    w = 3.1 + i * 0.0
    ax.add_patch(FancyBboxPatch((0.3, y), 2.9, 0.84, boxstyle="round,pad=0.03,rounding_size=0.1",
                                fc=c, ec=c, lw=0, zorder=2))
    ax.text(1.75, y + 0.42, name, ha="center", va="center", fontsize=10.5,
            color="white", fontweight="bold", zorder=3)
    ax.text(3.45, y + 0.58, what, ha="left", va="center", fontsize=9, color=PALETTE["ink"])
    ax.text(3.45, y + 0.24, ex, ha="left", va="center", fontsize=8.3, color=PALETTE["muted"], style="italic")
ax.annotate("", xy=(0.12, 6.35), xytext=(0.12, 0.3),
            arrowprops=dict(arrowstyle="-|>", color=PALETTE["muted"], lw=1.6, mutation_scale=15))
ax.text(0.02, 3.3, "more context needed", rotation=90, ha="right", va="center",
        fontsize=8.6, color=PALETTE["muted"])
ax.text(6.0, 6.5, "Each level can be correct while the one above it fails.",
        ha="center", fontsize=9.2, color=PALETTE["ink"], fontweight="bold")
ax.set_title("The six levels of language analysis")
save(fig, "f03_levels.png")
