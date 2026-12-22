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

rng = np.random.default_rng(7); N = 400; change = 200
p = np.where(np.arange(N) < change, 0.7, 0.3); x = (rng.random(N) < p).astype(float)
def run(sched, outcomes):
    V = 0.5; out = []
    for n, o in enumerate(outcomes, 1):
        a = sched(n); V = V + a * (o - V); out.append(V)
    return np.array(out)
sched = {"alpha shrinks to exactly 0 (at game 100)": lambda n: max(0.0, 0.2 * (1 - n / 100)),
         "alpha shrinks but never reaches 0 (1/(n+1))": lambda n: 1 / (n + 1),
         "alpha constant (0.1)": lambda n: 0.1}
cols = [PALETTE["red"], PALETTE["blue"], PALETTE["green"]]
fig, (a1, a2) = plt.subplots(1, 2, figsize=(9.0, 3.5), sharey=True)
for ax, outcomes, ttl in [(a1, x[:change], "Opponent never changes (true P(win) = 0.7)"), (a2, x, "Opponent changes style at game 200 (0.7 to 0.3)")]:
    for (k, f), c in zip(sched.items(), cols): ax.plot(run(f, outcomes), color=c, lw=1.6, label=k)
    ax.plot(np.where(np.arange(len(outcomes)) < change, 0.7, 0.3), color="black", ls="--", lw=1, label="true win probability")
    ax.set_xlabel("games played"); ax.set_title(ttl, fontsize=9); ax.set_ylim(0, 1)
a1.set_ylabel("learned V(s)"); a1.legend(fontsize=6.5, loc="lower right")
fig.suptitle("What the step size does to learning", fontweight="bold", color=PALETTE["ink"], x=0.02, ha="left")
fig.tight_layout(); save(fig, "f10_alpha.png")
