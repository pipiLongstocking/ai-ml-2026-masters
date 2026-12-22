import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_hdr.py")).read())
import matplotlib.pyplot as plt
fig, ax = plt.subplots(figsize=(6.4, 2.5))
ax.axis("off")
words = ["its", "water", "is", "so", "transparent", "that"]
n = len(words)
for i, w in enumerate(words):
    x = i / n + 0.5 / n
    ax.add_patch(plt.Rectangle((i/n + 0.012, 0.62), 1/n - 0.024, 0.20,
                 fc=PALETTE['fill'], ec=PALETTE['blue'], lw=1.2, zorder=2))
    ax.text(x, 0.72, w, ha="center", va="center", fontsize=9.5,
            color=PALETTE['ink'], fontweight="bold", zorder=3)
    # conditioning bracket: everything to the left
    if i > 0:
        ax.annotate("", xy=(x - 0.5/n + 0.012, 0.60), xytext=(0.012, 0.60),
                    arrowprops=dict(arrowstyle="-", lw=1.0,
                                    color=PALETTE['muted'], alpha=0.5))
terms = [r"$P(its)$", r"$P(water\,|\,its)$", r"$P(is\,|\,its\ water)$",
         r"$P(so\,|\,its\ water\ is)$", r"$\ldots$", r"$\ldots$"]
for i, t in enumerate(terms[:4]):
    ax.text(i/n + 0.5/n, 0.40 - (i % 2) * 0.13, t, ha="center", va="center",
            fontsize=7.6, color=PALETTE['blue'])
ax.text(0.5, 0.06, r"$P(w_1 \ldots w_n)=P(w_1)P(w_2|w_1)P(w_3|w_1 w_2)\cdots P(w_n|w_1 \ldots w_{n-1})$",
        ha="center", va="center", fontsize=9, color=PALETTE['ink'])
ax.text(0.5, 0.93, "The chain rule: each word conditioned on EVERYTHING before it",
        ha="center", fontsize=9.5, color=PALETTE['ink'], fontweight="bold")
ax.set_xlim(0, 1); ax.set_ylim(0, 1)
save(fig, "f01_chainrule.png")
