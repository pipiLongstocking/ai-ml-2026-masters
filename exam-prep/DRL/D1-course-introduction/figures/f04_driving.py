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

items = [("Hit a person", -1000), ("Run a stop sign", -5), ("Erratic driving", -3), ("Drive off road", -10),
         ("Drive at speed limit", 2), ("Align with lane", 4)]
fig, (a1, a2) = plt.subplots(1, 2, figsize=(8.4, 3.4), gridspec_kw={"width_ratios": [1.15, 1]})
names = [n for n, _ in items]; vals = [max(v, -12) for _, v in items]
cols = [PALETTE["red"] if v < 0 else PALETTE["green"] for _, v in items]
a1.barh(names[::-1], vals[::-1], color=cols[::-1]); a1.axvline(0, color=PALETTE["muted"], lw=1)
a1.text(-11.8, 5, "-1000 (bar cut off)", va="center", ha="left", fontsize=8, color="white", fontweight="bold")
a1.set_xlim(-12.5, 6); a1.set_xlabel("reward"); a1.set_title("Reward table from the slide", fontsize=10)
steps = [1, 2, 3, 4, 5]; r = [6, 6, -1, -3, 6]; cum = np.cumsum(r)
a2.bar(steps, r, color=[PALETTE["green"] if x > 0 else PALETTE["red"] for x in r], alpha=0.85, label="reward at step t")
a2.plot(steps, cum, color=PALETTE["ink"], marker="o", label="running total")
for s, c in zip(steps, cum): a2.text(s, c + 1.0, str(c), ha="center", fontsize=8, color=PALETTE["ink"])
a2.axhline(0, color=PALETTE["muted"], lw=1); a2.set_xlabel("time step t"); a2.set_ylim(-6, 20)
a2.set_title("A 5-step drive: total = 14", fontsize=10); a2.legend(fontsize=7.5, loc="upper left")
fig.suptitle("Autonomous driving: rewards add up", fontweight="bold", color=PALETTE["ink"], x=0.02, ha="left")
fig.tight_layout(); save(fig, "f04_driving.png")
