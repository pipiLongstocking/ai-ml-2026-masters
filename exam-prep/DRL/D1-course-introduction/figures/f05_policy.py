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

states = ["[A, Dirty]", "[A, Clean]", "[B, Clean]"]
acts = ["Suck", "Right", "Left"]
P = np.array([[0.80, 0.15, 0.05], [0.05, 0.90, 0.05], [0.05, 0.05, 0.90]])
colors = [PALETTE["green"], PALETTE["blue"], PALETTE["amber"]]
fig, ax = plt.subplots(figsize=(7.4, 3.2)); w = 0.26
for j, (a, c) in enumerate(zip(acts, colors)):
    b = ax.bar(np.arange(3) + (j - 1) * w, P[:, j], w, color=c, label=a)
    for xi, v in zip(np.arange(3) + (j - 1) * w, P[:, j]): ax.text(xi, v + 0.02, f"{v:.2f}", ha="center", fontsize=8)
ax.set_xticks(range(3)); ax.set_xticklabels(states); ax.set_ylim(0, 1.3)
ax.set_ylabel(r"$\pi(a\mid s)$"); ax.legend(title="action a", fontsize=8, ncol=3, loc="upper center")
ax.set_title("A stochastic policy for the vacuum agent: each state's bars sum to 1")
fig.tight_layout(); save(fig, "f05_policy.png")
