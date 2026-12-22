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

parts = [("Quizzes\n(best of 2)", 5, PALETTE["amber"]), ("Assignment 1\n(numerical + classic)", 10, PALETTE["blue"]),
         ("Assignment 2\n(deep RL)", 15, PALETTE["purple"]), ("Mid-term", 30, PALETTE["green"]),
         ("Comprehensive", 40, PALETTE["red"])]
fig, ax = plt.subplots(figsize=(8.2, 2.9))
left = 0
for name, w, c in parts:
    ax.barh(0, w, left=left, color=c, edgecolor="white", height=0.55, label=name.replace("\n", " "))
    ax.text(left + w / 2, 0, f"{w}%", ha="center", va="center", color="white", fontweight="bold", fontsize=11)
    left += w
ax.set_xlim(0, 100); ax.set_ylim(-0.5, 0.5); ax.set_yticks([])
ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.32), ncol=3, fontsize=8, frameon=False)
ax.set_xlabel("marks out of 100"); ax.set_title("Where the 100 marks come from")
ax.grid(False)
fig.tight_layout(); save(fig, "f01_grading.png")
