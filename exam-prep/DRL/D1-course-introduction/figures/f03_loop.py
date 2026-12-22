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

fig, ax = plt.subplots(figsize=(7.6, 4.0)); ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 6)
def box(x, y, w, h, t, c):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.05,rounding_size=0.2", fc="white", ec=c, lw=2))
    ax.text(x + w / 2, y + h / 2, t, ha="center", va="center", fontsize=14, fontweight="bold", color=c)
box(3.6, 4.2, 2.8, 1.2, "Agent", PALETTE["blue"]); box(3.6, 0.6, 2.8, 1.2, "Environment", PALETTE["green"])
def path(pts, c, lw=2.4):
    xs, ys = zip(*pts)
    ax.plot(xs[:-1] if False else xs, ys, color=c, lw=lw, solid_capstyle="round")
    ax.annotate("", xy=pts[-1], xytext=pts[-2], arrowprops=dict(arrowstyle="-|>", color=c, lw=lw, mutation_scale=18))
path([(6.45, 4.8), (8.2, 4.8), (8.2, 1.2), (6.45, 1.2)], PALETTE["red"])      # action
path([(3.55, 1.0), (1.8, 1.0), (1.8, 4.95), (3.55, 4.95)], PALETTE["purple"])   # state
path([(3.55, 1.5), (3.0, 1.5), (3.0, 4.5), (3.55, 4.5)], PALETTE["amber"], lw=1.8)  # reward
ax.text(8.35, 3.0, r"action $A_t$", color=PALETTE["red"], fontsize=12, ha="left", fontweight="bold")
ax.text(1.65, 3.0, r"state $S_{t+1}$", color=PALETTE["purple"], fontsize=12, ha="right", fontweight="bold")
ax.text(3.15, 3.0, r"reward $R_{t+1}$", color=PALETTE["amber"], fontsize=12, ha="left", fontweight="bold")
ax.text(5.0, 5.7, r"the agent sees $S_t$, then picks $A_t$", ha="center", fontsize=9, color=PALETTE["muted"])
ax.text(5.0, 0.1, "the world reacts: a new state and a reward", ha="center", fontsize=9, color=PALETTE["muted"])
ax.set_title("The agent–environment loop")
fig.tight_layout(); save(fig, "f03_loop.png")
