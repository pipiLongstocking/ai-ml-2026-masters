import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_hdr.py")).read())
fig, ax = plt.subplots(figsize=(7.8, 4.3)); ax.axis("off")
ax.set_xlim(0, 12); ax.set_ylim(0, 7)
B, G, A, R, P = PALETTE["blue"], PALETTE["green"], PALETTE["amber"], PALETTE["red"], PALETTE["purple"]
ax.text(3.0, 6.55, "Natural Language UNDERSTANDING", ha="center", fontsize=9.8, color=B, fontweight="bold")
ax.text(9.0, 6.55, "Natural Language GENERATION", ha="center", fontsize=9.8, color=A, fontweight="bold")
und = [("Raw text\nor speech", 0.25), ("Morph. +\nlexical", 1.85), ("Syntactic\nparse", 3.45)]
for t, x in und: rbox(ax, x, 5.0, 1.5, 1.1, t, B, 8.3)
rbox(ax, 5.05, 5.0, 1.5, 1.1, "Semantic\nanalysis", B, 8.3)
rbox(ax, 4.6, 2.7, 2.8, 1.3, "MEANING\nREPRESENTATION", P, 10)
rbox(ax, 0.25, 2.7, 2.6, 1.3, "World knowledge,\ncontext, discourse\nhistory", PALETTE["muted"], 8.2)
gen = [("Content\nselection", 6.9), ("Sentence\nplanning", 8.5), ("Surface\nrealisation", 10.1)]
for t, x in gen: rbox(ax, x, 5.0, 1.5, 1.1, t, A, 8.3)
rbox(ax, 9.3, 2.7, 2.4, 1.3, "Output text\nor speech", G, 9.5)
for x0, x1 in [(1.75, 1.85), (3.35, 3.45), (4.95, 5.05)]:
    arrow(ax, (x0, 5.55), (x1, 5.55), B, 1.6)
arrow(ax, (5.8, 4.95), (5.9, 4.05), B, 1.6)
arrow(ax, (6.3, 3.35), (6.9, 4.95), A, 1.6)
for x0, x1 in [(8.4, 8.5), (10.0, 10.1)]:
    arrow(ax, (x0, 5.55), (x1, 5.55), A, 1.6)
arrow(ax, (10.85, 4.95), (10.6, 4.05), A, 1.6)
arrow(ax, (2.9, 3.35), (4.55, 3.35), PALETTE["muted"], 1.4)
ax.plot([6.2, 6.2], [0.6, 6.9], ls=":", color=PALETTE["grid"], lw=1.6)
ax.text(6.0, 1.5, "text in", ha="right", fontsize=8.5, color=B, style="italic")
ax.text(6.4, 1.5, "text out", ha="left", fontsize=8.5, color=A, style="italic")
ax.text(6.0, 0.25, "Both halves meet in the middle: understanding produces a meaning representation,\ngeneration consumes one.",
        ha="center", fontsize=8.6, color=PALETTE["muted"], style="italic")
ax.set_title("How an NLP system is organised")
save(fig, "f06_pipeline.png")
