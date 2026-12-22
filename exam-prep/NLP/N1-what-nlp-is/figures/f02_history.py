import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_hdr.py")).read())
fig, ax = plt.subplots(figsize=(7.8, 3.9)); ax.axis("off")
ax.set_xlim(1948, 2028); ax.set_ylim(-3.1, 3.1)
ax.annotate("", xy=(2027, 0), xytext=(1949, 0),
            arrowprops=dict(arrowstyle="-|>", color=PALETTE["ink"], lw=2.0, mutation_scale=18))
events = [
    (1950, "1950\nTuring test", 1), (1954, "1954\nGeorgetown MT\nexperiment", -1),
    (1966, "1966\nELIZA;\nALPAC report", 1), (1970, "1970s\nRule systems,\nSHRDLU", -1),
    (1990, "1990s\nStatistical NLP,\nbig corpora", 1), (2003, "2003\nNeural\nlanguage models", -1),
    (2013, "2013\nword2vec", 1), (2017, "2017\nTransformers", -1), (2020, "2020+\nConversational\nagents, LLMs", 1),
]
cols = [PALETTE["blue"], PALETTE["amber"], PALETTE["red"], PALETTE["muted"], PALETTE["green"],
        PALETTE["purple"], PALETTE["green"], PALETTE["blue"], PALETTE["green"]]
for (yr, label, side), c in zip(events, cols):
    ax.plot([yr], [0], "o", ms=8, color=c, zorder=3)
    ax.plot([yr, yr], [0, side * 0.75], color=c, lw=1.4, zorder=1)
    ax.text(yr, side * 0.95, label, ha="center", va="bottom" if side > 0 else "top",
            fontsize=8.4, color=c, fontweight="bold", linespacing=1.35)
ax.axvspan(1966, 1990, color=PALETTE["red"], alpha=0.055, zorder=0)
ax.text(1978, -2.6, "the lean years: funding dried up after ALPAC", ha="center",
        fontsize=8.5, color=PALETTE["red"], style="italic")
ax.set_title("A brief history of NLP: rules, then statistics, then neural networks")
save(fig, "f02_history.png")
