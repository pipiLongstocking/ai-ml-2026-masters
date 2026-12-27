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

fig, axes = plt.subplots(1, 2, figsize=(7.4, 3.3))
n = 4

def panel(ax, title, dep_on_x, fast_dir, slow_dir):
    ax.set_xlim(-0.6, 5.0); ax.set_ylim(-1.35, 4.05); ax.axis("off")
    ax.set_title(title, fontsize=10.5, pad=6)
    for i in range(n):
        x = 0.55 + i*1.15
        rbox(ax, x-0.30, 2.30, 0.60, 0.52, r"$z_%d$" % (i+1), PALETTE["blue"], fs=10)
        rbox(ax, x-0.30, 0.95, 0.60, 0.52, r"$x_%d$" % (i+1), PALETTE["green"], fs=10)
        arrow(ax, (x, 2.28), (x, 1.49), PALETTE["muted"], lw=1.4)
    # the conditioning arcs: which earlier variable feeds mu_i, alpha_i
    src_y, lab = (0.95, "$x$") if dep_on_x else (2.30, "$z$")
    for i in range(1, n):
        x_to = 0.55 + i*1.15
        x_fr = 0.55 + (i-1)*1.15
        yy = src_y + (0.0 if dep_on_x else 0.52)
        off = -0.62 if dep_on_x else 0.62
        ax.annotate("", xy=(x_to-0.22, yy+off*0.55), xytext=(x_fr+0.22, yy+off*0.55),
                    arrowprops=dict(arrowstyle="-|>", color=PALETTE["amber"], lw=1.7,
                                    connectionstyle="arc3,rad=%.2f" % (0.42 if dep_on_x else -0.42)))
    ax.text(2.45, (0.08 if dep_on_x else 3.62),
            r"$\mu_i,\alpha_i$ depend on %s" % ("$x_{<i}$" if dep_on_x else "$z_{<i}$"),
            ha="center", fontsize=9.5, color=PALETTE["amber"], fontweight="bold")
    ax.text(2.2, -0.62, fast_dir, ha="center", fontsize=9.3, color=PALETTE["green"],
            fontweight="bold")
    ax.text(2.2, -1.08, slow_dir, ha="center", fontsize=9.3, color=PALETTE["red"],
            fontweight="bold")

panel(axes[0], "MAF  (masked autoregressive flow)", True,
      "FAST  $x\\rightarrow z$: all $\\mu_i,\\alpha_i$ at once (training)",
      "SLOW  $z\\rightarrow x$: one at a time (sampling)")
panel(axes[1], "IAF  (inverse autoregressive flow)", False,
      "FAST  $z\\rightarrow x$: all at once (sampling)",
      "SLOW  $x\\rightarrow z$: one at a time (density of new $x$)")

fig.text(0.5, 0.012, "Swap the roles of $z$ and $x$ and one becomes the other. "
         "That single swap is the whole difference.",
         ha="center", fontsize=9.3, color=PALETTE["ink"])
fig.tight_layout(rect=[0, 0.05, 1, 1])
save(fig, "f04_maf_iaf.png")
