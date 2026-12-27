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

fig, axes = plt.subplots(1, 2, figsize=(7.2, 2.7))

A = np.array([[2.0, 1.0], [0.0, 1.5]])      # det = 3
sq = np.array([[0, 0], [1, 0], [1, 1], [0, 1], [0, 0]], float)

ax = axes[0]
ax.add_patch(Polygon(sq[:4], closed=True, fc=PALETTE["blue"], alpha=0.22,
                     ec=PALETTE["blue"], lw=2.2))
ax.annotate("", xy=(1, 0), xytext=(0, 0),
            arrowprops=dict(arrowstyle="-|>", color=PALETTE["ink"], lw=1.6))
ax.annotate("", xy=(0, 1), xytext=(0, 0),
            arrowprops=dict(arrowstyle="-|>", color=PALETTE["ink"], lw=1.6))
ax.text(.5, -.28, r"$dz_1$", ha="center", fontsize=10, color=PALETTE["ink"])
ax.text(-.30, .5, r"$dz_2$", va="center", fontsize=10, color=PALETTE["ink"], rotation=90)
ax.text(.5, .5, "area\n$=1$", ha="center", va="center", fontsize=11,
        fontweight="bold", color=PALETTE["blue"])
ax.set_xlim(-.8, 3.6); ax.set_ylim(-1.0, 2.05); ax.set_aspect("equal")
ax.set_title("latent space:  a tiny cube $dz$", fontsize=10)
ax.set_xticks([]); ax.set_yticks([])

ax = axes[1]
tr = sq @ A.T
ax.add_patch(Polygon(tr[:4], closed=True, fc=PALETTE["red"], alpha=0.20,
                     ec=PALETTE["red"], lw=2.2))
ax.add_patch(Polygon(sq[:4], closed=True, fc="none", ec=PALETTE["muted"],
                     lw=1.3, ls=":"))
ax.annotate("", xy=tuple(A[:, 0]), xytext=(0, 0),
            arrowprops=dict(arrowstyle="-|>", color=PALETTE["ink"], lw=1.6))
ax.annotate("", xy=tuple(A[:, 1]), xytext=(0, 0),
            arrowprops=dict(arrowstyle="-|>", color=PALETTE["ink"], lw=1.6))
ax.text(1.85, 1.15, "area\n$=|\\det J|=3$", ha="center", va="center",
        fontsize=10.5, fontweight="bold", color=PALETTE["red"])
ax.text(2.05, -.62, "dotted: the original cube,\nsame size as on the left",
        fontsize=8, color=PALETTE["muted"], ha="center")
ax.set_xlim(-.8, 3.6); ax.set_ylim(-1.0, 2.05); ax.set_aspect("equal")
ax.set_title(r"data space:  $f^{-1}$ makes it a parallelepiped $dx$", fontsize=10)
ax.set_xticks([]); ax.set_yticks([])

for a in axes:
    for sp in a.spines.values(): sp.set_visible(False)

fig.text(0.5, 0.005,
         r"Same probability inside, $3\times$ the room $\Rightarrow$ the density must be $3\times$ lower:  "
         r"$p_X(x)=p_Z(z)\,/\,|\det J|$",
         ha="center", fontsize=9.5, color=PALETTE["ink"])
fig.tight_layout(rect=[0, 0.055, 1, 1])
save(fig, "f02_volume.png")
