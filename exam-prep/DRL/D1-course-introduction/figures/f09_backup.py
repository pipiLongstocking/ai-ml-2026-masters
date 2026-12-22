import os, sys
_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.append(os.path.expanduser("~/.claude/skills/make-mini-lecture-kit/scripts"))
from figstyle import use_house_style, PALETTE  # noqa: E402
import numpy as np                             # noqa: E402
import matplotlib.pyplot as plt                # noqa: E402
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle  # noqa: E402
use_house_style()
def save(fig, name):
    out = os.path.join(_HERE, name)
    fig.savefig(out); plt.close(fig); print("wrote", out)

fig, ax = plt.subplots(figsize=(6.4, 5.2)); ax.axis("off"); ax.set_xlim(-2.3, 4.6); ax.set_ylim(-0.4, 8.6)
pts = {"a": (1.0, 8.0), "b": (1.0, 6.6), "c": (0.7, 5.2), "d": (0.7, 3.8), "e": (1.4, 2.6), "f": (1.4, 1.4), "g": (2.2, 0.2)}
order = ["a", "b", "c", "d", "e", "f", "g"]
for p, q in zip(order[:-1], order[1:]): ax.plot([pts[p][0], pts[q][0]], [pts[p][1], pts[q][1]], color="black", lw=1.6)
for n, (x, y) in pts.items():
    ax.plot(x, y, "o", color="black", ms=7); ax.text(x + 0.15, y + 0.12, n, fontsize=11)
for n in ("b", "d", "f"):
    x, y = pts[n]
    for dx in (-1.5, -0.9, -0.3, 0.9, 1.5):
        ax.plot([x, x + dx], [y, y - 0.9], color=PALETTE["muted"], lw=0.8, ls=":")
ax.plot(0.1, 2.9, "o", mfc="white", mec="black", ms=7); ax.text(0.0, 2.55, "e*", fontsize=11)
ax.text(0.9, 5.05, "c*", fontsize=11)
for y0, y1, t in [(8.0, 6.6, "opponent's move"), (6.6, 5.2, "our move"), (5.2, 3.8, "opponent's move"), (3.8, 2.6, "our move"), (2.6, 1.4, "opponent's move"), (1.4, 0.2, "our move")]:
    ax.text(-2.2, (y0 + y1) / 2, t, fontsize=8.5, va="center", color=PALETTE["muted"])
ax.add_patch(FancyArrowPatch((0.55, 5.2), (0.85, 7.9), arrowstyle="-|>", mutation_scale=14, color=PALETTE["red"], lw=1.8, connectionstyle="arc3,rad=-0.5"))
ax.add_patch(FancyArrowPatch((2.2, 0.35), (1.55, 2.5), arrowstyle="-|>", mutation_scale=14, color=PALETTE["red"], lw=1.8, connectionstyle="arc3,rad=-0.5"))
ax.text(-0.9, 6.7, "update a\ntoward c", color=PALETTE["red"], fontsize=8, ha="center")
ax.text(3.45, 1.5, "update e\ntoward g", color=PALETTE["red"], fontsize=8, ha="center")
ax.text(2.3, 3.1, "exploratory move:\nno update", fontsize=8, color=PALETTE["amber"], ha="left")
ax.set_title("One game as a path: red arrows are the value updates")
fig.tight_layout(); save(fig, "f09_backup.png")
