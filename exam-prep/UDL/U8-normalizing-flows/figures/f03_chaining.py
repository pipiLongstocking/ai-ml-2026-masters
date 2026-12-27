import os, sys
_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, "/Users/raviteja/Documents/MTech/sem-1-2/_exam-prep/_shared")
from figstyle import use_house_style, PALETTE  # noqa: E402
import numpy as np                             # noqa: E402
import matplotlib.pyplot as plt                # noqa: E402
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle, Circle, Polygon  # noqa: E402
use_house_style()
def save(fig, name):
    out = os.path.join(_HERE, name); fig.savefig(out); plt.close(fig); print("wrote", out)
def rbox(ax, x, y, w, h, t, c, fs=11, fc="white", bold=True):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.04,rounding_size=0.12",
                                fc=fc, ec=c, lw=1.8, zorder=2))
    ax.text(x + w/2, y + h/2, t, ha="center", va="center", fontsize=fs,
            fontweight="bold" if bold else "normal", color=c, zorder=3)
def arrow(ax, p0, p1, c, lw=1.8, style="-|>"):
    ax.annotate("", xy=p1, xytext=p0,
                arrowprops=dict(arrowstyle=style, color=c, lw=lw, mutation_scale=16), zorder=1)

fig, ax = plt.subplots(figsize=(7.3, 2.5))
ax.set_xlim(0, 10.6); ax.set_ylim(-0.25, 2.5); ax.axis("off")

t = np.linspace(-3.6, 3.6, 400)
def g(c, s, w): return w*np.exp(-0.5*((t-c)/s)**2)/(s*np.sqrt(2*np.pi))
shapes = [g(0,1,1),
          0.62*g(-1.1,.62,1)+0.38*g(1.3,.72,1),
          0.34*g(-1.9,.42,1)+0.30*g(0.0,.38,1)+0.36*g(1.8,.46,1)]
labels = [r"$z_0\sim p_0$", r"$z_1$", r"$z_K=x$"]
subs   = ["simple base\n(a Gaussian)", "already bumpier", "the data distribution"]

xs0 = [1.30, 5.10, 8.90]
for k, (x0, h_, lab, sub) in enumerate(zip(xs0, shapes, labels, subs)):
    col = [PALETTE["blue"], PALETTE["purple"], PALETTE["green"]][k]
    xx = x0 + (t/3.6)*1.05
    yy = 0.72 + h_*1.55
    ax.plot(xx, yy, color=col, lw=2.2)
    ax.fill_between(xx, 0.72, yy, color=col, alpha=0.16)
    ax.plot([x0-1.12, x0+1.12], [0.72, 0.72], color=PALETTE["muted"], lw=1.0)
    ax.text(x0, 2.18, lab, ha="center", fontsize=11, color=col, fontweight="bold")
    ax.text(x0, 0.38, sub, ha="center", fontsize=8.3, color=PALETTE["muted"])

for x0, lbl in ((3.20, r"$f_1$"), (7.00, r"$\cdots f_K$")):
    arrow(ax, (x0-0.70, 1.30), (x0+0.70, 1.30), PALETTE["ink"], lw=2.0)
    ax.text(x0, 1.52, lbl, ha="center", fontsize=11.5, color=PALETTE["ink"],
            fontweight="bold")

ax.text(5.3, -0.05,
        r"$\log|\det J_{\mathrm{total}}| \;=\; \sum_{k}\log|\det J_k|$"
        "        — each layer just ADDS its own term",
        ha="center", fontsize=10, color=PALETTE["ink"])
fig.tight_layout()
save(fig, "f03_chaining.png")
