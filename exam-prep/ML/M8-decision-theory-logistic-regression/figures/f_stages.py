exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
C = PALETTE
fig, ax = plt.subplots(figsize=(11.6, 5.0))
ax.set_xlim(0, 100); ax.set_ylim(0, 52); ax.axis("off")
def box(x, y, w, h, title, lines, col, fs=8.2, lh=3.1):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.5",
                                fc="white", ec=col, lw=1.8, zorder=3))
    ax.text(x + w/2, y + h - 2.6, title, ha="center", va="top",
            fontsize=9.2, color=col, fontweight="bold", zorder=4)
    for i, ln in enumerate(lines):
        ax.text(x + w/2, y + h - 7.0 - i*lh, ln, ha="center", va="top",
                fontsize=fs, color=C["ink"], zorder=4)
box(1, 27, 21, 22, "TRAINING SET",
    ["CPGA   IQ   Job", "5.5   6.7    1", "5.0   7.0    0",
     "8.0   6.0    1", "9.0   7.0    1"], C["muted"], 7.6, 3.0)
box(27, 27, 24, 22, "1 \u00b7 INFERENCE",
    ["learn a model for", r"$p(x,\ C_k)$", "", "the deck calls this",
     "the CENTRAL problem"], C["blue"], 8.0, 3.2)
box(56, 27, 23, 22, "THE MODEL",
    [r"$p(C_k \mid x)$", "for every class", "", "a PROBABILITY,",
     "not a label"], C["green"], 8.0, 3.2)
box(1, 2, 21, 20, "TEST SET",
    ["CPGA   IQ   Job", "3.0   4.0    ?", "7.0   6.0    ?",
     "5.5   8.0    ?"], C["muted"], 7.6, 3.0)
box(27, 2, 24, 20, "2 \u00b7 DECISION",
    ["apply the model to", "find the optimal $t$", "", "assign to the class",
     r"with the largest $p(C_k \mid x)$"], C["amber"], 7.6, 3.0)
box(56, 2, 23, 20, "A LABEL",
    ["Job = 1   or   Job = 0", "", "the input space is", "carved into",
     r"DECISION REGIONS $R_k$"], C["red"], 7.6, 3.0)
for (x0, y0), (x1, y1) in (((22.6, 38), (26.4, 38)), ((51.6, 38), (55.4, 38)),
                           ((22.6, 12), (26.4, 12)), ((51.6, 12), (55.4, 12))):
    arrow(ax, (x0, y0), (x1, y1), C["ink"], lw=1.6)
arrow(ax, (67, 26.4), (67, 22.6), C["green"], lw=1.8)
ax.text(68.6, 24.5, "the same model", fontsize=7.8, color=C["green"], va="center")
ax.add_patch(FancyBboxPatch((83, 6), 16, 38, boxstyle="round,pad=0.5",
                            fc=C["fill"], ec=C["purple"], lw=1.6, zorder=3))
ax.text(91, 41.5, "WHY SPLIT THEM?", ha="center", va="top", fontsize=8.8,
        color=C["purple"], fontweight="bold", zorder=4)
for i, ln in enumerate(["The probabilities", "never change.", "",
                        "The DECISION does,", "the moment the two",
                        "mistakes cost", "different amounts.", "",
                        "Rejecting a good", "candidate and hiring", "a bad one are not",
                        "equally bad \u2014 but", "p(Job=1 | x) is the", "same either way."]):
    ax.text(91, 36.5 - i*2.4, ln, ha="center", va="top", fontsize=7.2,
            color=C["ink"], zorder=4)
ax.text(40, 50.6, "the two stages the deck names: INFERENCE, then DECISION",
        ha="center", fontsize=10.2, color=C["ink"])
fig.tight_layout()
save(fig, "stages")
