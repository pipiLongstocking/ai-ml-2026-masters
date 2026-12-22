import os, sys
_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.append(os.path.expanduser("~/.claude/skills/make-mini-lecture-kit/scripts"))
from figstyle import use_house_style, PALETTE  # noqa: E402
import numpy as np                             # noqa: E402
import matplotlib.pyplot as plt                # noqa: E402

use_house_style()
rng = np.random.default_rng(7)
N, change = 400, 200
p = np.where(np.arange(N) < change, 0.7, 0.3)
x = (rng.random(N) < p).astype(float)


def run(sched):
    V, out = 0.5, []
    for n, o in enumerate(x, 1):
        V += sched(n) * (o - V)
        out.append(V)
    return np.array(out)


curves = [("constant alpha = 0.1", lambda n: 0.1, PALETTE["green"]),
          ("alpha_n = 1/(n+1)", lambda n: 1 / (n + 1), PALETTE["blue"]),
          ("alpha = 0 after game 50", lambda n: 0.2 if n <= 50 else 0.0, PALETTE["red"])]
fig, ax = plt.subplots(figsize=(8.4, 3.1))
for lab, f, c in curves:
    ax.plot(run(f), color=c, lw=1.5, label=lab)
ax.plot(p, color="black", ls="--", lw=1.0, label="true win probability")
ax.axvline(change, color=PALETTE["muted"], lw=0.8, ls=":")
ax.text(change + 4, 0.96, "opponent changes style", fontsize=8, color=PALETTE["muted"], va="top")
ax.set_ylim(0, 1); ax.set_xlabel("games played"); ax.set_ylabel("learned V(s)")
ax.legend(fontsize=7.5, ncol=3, loc="upper center", bbox_to_anchor=(0.5, -0.27), frameon=False)
ax.set_title("Step size trades noise (high alpha) against lag and freezing (low alpha)")
fig.tight_layout()
out = os.path.join(_HERE, "d2_alpha.png")
fig.savefig(out); plt.close(fig); print("wrote", out)
