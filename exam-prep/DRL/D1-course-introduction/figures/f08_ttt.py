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

def board(ax, cells, ox, oy, s=0.9):
    for k in (1, 2):
        ax.plot([ox + k * s / 3, ox + k * s / 3], [oy, oy + s], color=PALETTE["ink"], lw=1.6)
        ax.plot([ox, ox + s], [oy + k * s / 3, oy + k * s / 3], color=PALETTE["ink"], lw=1.6)
    for i, ch in enumerate(cells):
        if ch != ".":
            r, c = divmod(i, 3)
            ax.text(ox + (c + 0.5) * s / 3, oy + s - (r + 0.5) * s / 3, ch, ha="center", va="center", fontsize=15, fontweight="bold",
                    color=PALETTE["blue"] if ch == "X" else PALETTE["red"])
fig, ax = plt.subplots(figsize=(8.4, 2.9)); ax.axis("off"); ax.set_xlim(0, 4.4); ax.set_ylim(0, 1.7)
items = [("X........", "0.5", "undecided"), ("XOO.X....", "0.5", "undecided"), ("XOOOXX..X", "1.0", "three X in a row: win"), ("XXOXO.O..", "0", "three O in a row: loss")]
items[3] = ("XXOXO.O..", "0", "three O in a row: loss")
for i, (cells, v, note) in enumerate(items):
    ox = 0.1 + i * 1.08
    board(ax, cells, ox, 0.55)
    ax.text(ox + 0.45, 0.35, f"V = {v}", ha="center", fontsize=11, fontweight="bold", color=PALETTE["ink"])
    ax.text(ox + 0.45, 0.12, note, ha="center", fontsize=7.5, color=PALETTE["muted"])
ax.set_title("The value table starts out simple: 1 for wins, 0 for losses, 0.5 for the rest")
fig.tight_layout(); save(fig, "f08_ttt.png")
