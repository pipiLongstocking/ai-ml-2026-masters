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

fig, ax = plt.subplots(figsize=(8.2, 3.6)); ax.axis("off"); ax.set_xlim(0, 3); ax.set_ylim(0, 1)
cols = [("Supervised", r"$p_\theta(y\mid x)$", "predict a label y from input x", "classification, regression", PALETTE["blue"]),
        ("Unsupervised", r"$p_\theta(x)$", "model the structure of the data x", "clustering, generation", PALETTE["green"]),
        ("Reinforcement", r"$\pi_\theta(a\mid s)$", "choose an action a in state s", "prediction and control", PALETTE["amber"])]
for i, (nm, f, what, app, c) in enumerate(cols):
    x0 = i + 0.05
    ax.add_patch(FancyBboxPatch((x0, 0.06), 0.9, 0.86, boxstyle="round,pad=0.01,rounding_size=0.04", fc="white", ec=c, lw=1.6))
    ax.add_patch(FancyBboxPatch((x0, 0.76), 0.9, 0.16, boxstyle="round,pad=0.01,rounding_size=0.04", fc=c, ec=c))
    ax.text(x0 + 0.45, 0.84, nm, ha="center", va="center", color="white", fontweight="bold", fontsize=11)
    ax.text(x0 + 0.45, 0.58, f, ha="center", va="center", fontsize=18, color=PALETTE["ink"])
    ax.text(x0 + 0.45, 0.36, what, ha="center", va="center", fontsize=8.5, color=PALETTE["muted"])
    ax.text(x0 + 0.45, 0.18, "Used for: " + app, ha="center", va="center", fontsize=8.5, color=PALETTE["ink"])
ax.set_title("What each kind of learning models (the 'Objective' row of the slide)")
fig.tight_layout(); save(fig, "f02_paradigms.png")
