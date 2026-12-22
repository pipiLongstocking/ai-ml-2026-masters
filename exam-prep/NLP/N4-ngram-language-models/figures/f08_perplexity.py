import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_hdr.py")).read())
import matplotlib.pyplot as plt
import numpy as np
fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.6, 2.7))
orders = ["Unigram", "Bigram", "Trigram"]
pp = [962, 170, 109]
bars = a1.bar(orders, pp, 0.52, color=[PALETTE['red'], PALETTE['amber'], PALETTE['green']])
for b, v in zip(bars, pp):
    a1.text(b.get_x() + b.get_width()/2, v + 24, str(v), ha="center",
            fontsize=8.6, color=PALETTE['ink'], fontweight="bold")
a1.set_ylabel("perplexity  (lower is better)", fontsize=7.6)
a1.set_ylim(0, 1120)
a1.set_title("WSJ: 38M train / 1.5M test", fontsize=8.4,
             color=PALETTE['ink'], pad=6)
a1.tick_params(labelsize=7.4)
# branching factor
a2.axis("off"); a2.set_xlim(0, 1); a2.set_ylim(0, 1)
a2.set_title("Perplexity = weighted branching factor", fontsize=8.4,
             color=PALETTE['ink'], pad=6)
a2.add_patch(plt.Circle((0.16, 0.56), 0.055, fc=PALETTE['fill'],
             ec=PALETTE['blue'], lw=1.3))
a2.text(0.16, 0.56, "?", ha="center", va="center", fontsize=10,
        color=PALETTE['blue'], fontweight="bold")
for k in range(10):
    yy = 0.94 - k * 0.085
    a2.annotate("", xy=(0.58, yy), xytext=(0.22, 0.56),
                arrowprops=dict(arrowstyle="->", lw=0.7,
                                color=PALETTE['muted'], alpha=0.65))
    a2.text(0.615, yy, str(k), fontsize=6.6, color=PALETTE['ink'], va="center")
a2.text(0.80, 0.70, r"$P=\frac{1}{10}$" + "\neach", ha="center",
        fontsize=8.2, color=PALETTE['blue'])
a2.text(0.80, 0.33, r"$PP=10$", ha="center", fontsize=11,
        color=PALETTE['green'], fontweight="bold")
a2.text(0.80, 0.19, "ten equally likely\nchoices at every step",
        ha="center", fontsize=6.6, color=PALETTE['muted'], style="italic")
fig.suptitle("Lower perplexity = better model", fontsize=10,
             color=PALETTE['ink'], fontweight="bold", y=1.03)
save(fig, "f08_perplexity.png")
