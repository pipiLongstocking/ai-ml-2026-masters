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
