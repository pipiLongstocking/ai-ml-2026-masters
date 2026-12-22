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

fig, ax = plt.subplots(figsize=(7.2, 3.3))
ax.bar(["q(s, Left)", "q(s, Right)"], [6.8, 5.0], color=[PALETTE["blue"], PALETTE["amber"]], width=0.5)
for i, v in enumerate([6.8, 5.0]): ax.text(i, v + 0.2, f"{v}", ha="center", fontweight="bold", color=PALETTE["ink"])
ax.axhline(5.9, color=PALETTE["purple"], ls="--", lw=2)
ax.text(0.5, 8.1, r"dashed line: $v_\pi(s)=0.5\cdot6.8+0.5\cdot5.0=5.9$", color=PALETTE["purple"], ha="center", fontsize=10, fontweight="bold")
ax.set_ylim(0, 9); ax.set_ylabel("expected total reward")
ax.set_title("Action values q and the state value v for one state")
fig.tight_layout(); save(fig, "f06_values.png")
