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

fig, ax = plt.subplots(figsize=(8.4, 4.4)); ax.axis("off"); ax.set_xlim(0, 12); ax.set_ylim(0.3, 7)
def node(x, y, t, c, w=2.3, h=0.7, fs=8.5):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0.03,rounding_size=0.12", fc="white", ec=c, lw=1.5))
    ax.text(x, y, t, ha="center", va="center", fontsize=fs, color=PALETTE["ink"], fontweight="bold")
def line(x1, y1, x2, y2): ax.plot([x1, x1, x2, x2], [y1 - 0.35, (y1 + y2) / 2, (y1 + y2) / 2, y2 + 0.35], color=PALETTE["muted"], lw=1.2)
node(6, 6.4, "RL algorithms", PALETTE["ink"])
node(3, 4.9, "Model-free RL", PALETTE["blue"]); node(9, 4.9, "Model-based RL", PALETTE["green"])
line(6, 6.4, 3, 4.9); line(6, 6.4, 9, 4.9)
node(1.5, 3.4, "Policy optimization", PALETTE["blue"], w=2.5); node(4.5, 3.4, "Q-learning", PALETTE["blue"], w=2.2)
node(7.8, 3.4, "Learn the model", PALETTE["green"], w=2.4); node(10.6, 3.4, "Given the model", PALETTE["green"], w=2.4)
line(3, 4.9, 1.5, 3.4); line(3, 4.9, 4.5, 3.4); line(9, 4.9, 7.8, 3.4); line(9, 4.9, 10.6, 3.4)
for x, t in [(1.5, "Policy Gradient, A2C/A3C,\nPPO, TRPO"), (4.5, "DQN, C51,\nQR-DQN, HER"), (7.8, "World Models, I2A,\nMBMF, MBVE"), (10.6, "AlphaZero")]:
    ax.text(x, 2.2, t, ha="center", va="center", fontsize=8, color=PALETTE["ink"])
ax.text(3.0, 1.0, "DDPG, TD3, SAC sit between the two families\n(they learn a Q-function and a policy together)", ha="center", fontsize=8, color=PALETTE["muted"])
ax.set_title("A map of RL algorithms (from OpenAI Spinning Up, as on the slide)")
fig.tight_layout(); save(fig, "f07_taxonomy.png")
