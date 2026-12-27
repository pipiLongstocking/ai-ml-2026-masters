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

fig, axes = plt.subplots(1, 2, figsize=(7.3, 2.8))

# --- (a) what goes wrong: density spikes on the integers ---
ax = axes[0]
vals = [0, 1, 2, 3, 4, 5, 6, 7]
for v in vals:
    ax.annotate("", xy=(v, 2.55), xytext=(v, 0),
                arrowprops=dict(arrowstyle="-|>", color=PALETTE["red"], lw=2.0))
ax.plot(vals, [2.55]*8, ls="none", marker="^", ms=5, color=PALETTE["red"])
ax.text(3.5, 3.72, "spikes grow without limit", ha="center", fontsize=9.0,
        color=PALETTE["red"], fontweight="bold")
ax.text(3.5, 3.12, "nothing stops the model piling\ninfinite density on 8 points",
        ha="center", fontsize=8.2, color=PALETTE["muted"])
ax.set_xlim(-0.9, 7.9); ax.set_ylim(0, 4.3)
ax.set_xticks(vals); ax.tick_params(labelsize=8.5)
ax.set_yticks([])
ax.set_xlabel("3-bit pixel value", fontsize=9)
ax.set_title("(a) no dequantization: degeneracy", fontsize=9.8)

# --- (b) the fix: spread each value over its bin ---
ax = axes[1]
for v in vals:
    ax.add_patch(Rectangle((v, 0), 1.0, 0.125, fc=PALETTE["green"], alpha=0.30,
                           ec=PALETTE["green"], lw=1.6))
ax.plot([0, 8], [0.125, 0.125], color=PALETTE["green"], lw=0)
for v in (2,):
    ax.annotate(r"$x+u,\ u\sim U[0,1)$", xy=(v+0.5, 0.125),
                xytext=(v+0.1, 0.205), fontsize=8.8, color=PALETTE["green"],
                arrowprops=dict(arrowstyle="-|>", color=PALETTE["green"], lw=1.3))
ax.text(4.0, 0.052, "each bin holds the same mass\nthe discrete value had",
        ha="center", fontsize=8.3, color=PALETTE["ink"])
ax.set_xlim(-0.9, 8.9); ax.set_ylim(0, 0.255)
ax.set_xticks(vals); ax.tick_params(labelsize=8.5)
ax.set_yticks([0, 0.125]); ax.set_yticklabels(["0", "1/8"], fontsize=8.5)
ax.set_xlabel("dequantized value", fontsize=9)
ax.set_title("(b) with dequantization: a real density", fontsize=9.8)

fig.tight_layout()
save(fig, "f08_dequant.png")
