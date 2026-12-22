import os, sys
_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.append(os.path.expanduser("~/.claude/skills/make-mini-lecture-kit/scripts"))
from figstyle import use_house_style, PALETTE  # noqa: E402
import matplotlib.pyplot as plt                # noqa: E402
from matplotlib.patches import FancyArrowPatch  # noqa: E402

use_house_style()
fig, ax = plt.subplots(figsize=(8.4, 2.5))
ax.axis("off"); ax.set_xlim(-0.6, 3.9); ax.set_ylim(-0.95, 1.3)

xs = [0.0, 1.2, 2.4, 3.5]
names = ["A", "B", "C", "W"]
vals = ["0.5", "0.8", "0.4", "1.0"]
cols = [PALETTE["blue"], PALETTE["blue"], PALETTE["blue"], PALETTE["green"]]
for x, n, v, c in zip(xs, names, vals, cols):
    ax.add_patch(plt.Circle((x, 0), 0.24, fc="white", ec=c, lw=2.2, zorder=3))
    ax.text(x, 0.0, n, ha="center", va="center", fontsize=13, fontweight="bold", color=c, zorder=4)
    ax.text(x, -0.48, f"V = {v}", ha="center", fontsize=9.5, color=PALETTE["ink"])
ax.text(3.5, -0.78, "(win: fixed)", ha="center", fontsize=8, color=PALETTE["muted"])

# the three moves
for (x0, x1, kind) in [(xs[0], xs[1], "greedy"), (xs[1], xs[2], "exploratory"), (xs[2], xs[3], "greedy")]:
    c = PALETTE["green"] if kind == "greedy" else PALETTE["amber"]
    ls = "-" if kind == "greedy" else (0, (4, 3))
    ax.add_patch(FancyArrowPatch((x0 + 0.26, 0), (x1 - 0.26, 0), arrowstyle="-|>", mutation_scale=14,
                                 color=c, lw=2.0, ls=ls, zorder=2))
    ax.text((x0 + x1) / 2, 0.12, kind, ha="center", fontsize=8.5, color=c, fontweight="bold")

# updates (red, curved back): only after greedy moves
for (xa, xb, lab) in [(xs[0], xs[1], "update A"), (xs[2], xs[3], "update C")]:
    ax.add_patch(FancyArrowPatch((xb - 0.05, 0.26), (xa + 0.05, 0.26), arrowstyle="-|>", mutation_scale=13,
                                 color=PALETTE["red"], lw=1.8, connectionstyle="arc3,rad=0.55", zorder=2))
    ax.text((xa + xb) / 2, 1.02, lab + " toward its successor", ha="center", fontsize=8.5, color=PALETTE["red"])
ax.text(1.8, 0.42 + 0.0, "", fontsize=1)
ax.set_title("Game 1: red arrows are the only value updates (none after the exploratory move)")
fig.tight_layout()
out = os.path.join(_HERE, "d1_chain.png")
fig.savefig(out); plt.close(fig); print("wrote", out)
