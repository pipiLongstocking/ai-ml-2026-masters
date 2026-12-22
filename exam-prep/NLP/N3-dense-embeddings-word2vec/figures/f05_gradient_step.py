import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_hdr.py")).read())
fig, axes = plt.subplots(1, 2, figsize=(7.9, 3.8))
B, G, R, A, P = PALETTE["blue"], PALETTE["green"], PALETTE["red"], PALETTE["amber"], PALETTE["purple"]
for ax, phase in zip(axes, ["before one SGD step", "after one SGD step"]):
    ax.set_xlim(-1.15, 1.15); ax.set_ylim(-1.15, 1.15); ax.set_aspect("equal")
    ax.axhline(0, color=PALETTE["grid"], lw=0.9); ax.axvline(0, color=PALETTE["grid"], lw=0.9)
    ax.set_xticks([]); ax.set_yticks([])
    ax.set_title(phase, fontsize=10.5, color=PALETTE["ink"])
    for s in ax.spines.values(): s.set_color(PALETTE["grid"])
shift = 0.20
pts = [("apricot", 0.10, 0.52, A, 0, 0),
       ("jam", 0.76, 0.58, G, -shift*0.55, -shift*0.10),
       ("Tolstoy", -0.72, 0.38, R, -shift*0.42, shift*0.26),
       ("matrix", -0.48, -0.66, R, -shift*0.30, -shift*0.40)]
for k, ax in enumerate(axes):
    for n, x, y, c, dx, dy in pts:
        xx, yy = (x, y) if k == 0 else (x+dx, y+dy)
        if n == "apricot" and k == 1:
            xx, yy = x + shift*0.52, y + shift*0.10
        ax.annotate("", xy=(xx, yy), xytext=(0, 0),
                    arrowprops=dict(arrowstyle="-|>", color=c, lw=2.4, mutation_scale=14))
        ax.plot([xx], [yy], "o", ms=6, color=c)
        ax.annotate(n, (xx, yy), textcoords="offset points",
                    xytext=(8 if xx > -0.2 else -8, 6),
                    ha="left" if xx > -0.2 else "right",
                    fontsize=9, color=c, fontweight="bold")
    if k == 1:
        ax.annotate("", xy=(0.46, 0.60), xytext=(0.22, 0.56),
                    arrowprops=dict(arrowstyle="-|>", color=G, lw=1.6,
                                    linestyle=(0,(3,2)), mutation_scale=11))
        ax.text(0.33, 0.78, "pulled\ntogether", fontsize=8, color=G,
                ha="center", fontweight="bold", linespacing=1.3)
        ax.text(-0.72, 0.78, "pushed\napart", fontsize=8, color=R,
                ha="center", fontweight="bold", linespacing=1.3)
fig.suptitle("One gradient step: closer to the word that was really there, further from the noise",
             fontsize=11.5, fontweight="bold", color=PALETTE["ink"], y=1.0)
save(fig, "f05_gradient_step.png")
