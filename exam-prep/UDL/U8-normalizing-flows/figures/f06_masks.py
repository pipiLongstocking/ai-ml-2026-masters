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

fig, axes = plt.subplots(1, 3, figsize=(7.4, 2.9))

def grid(ax, labels, mask, title, cellfs=10):
    k = len(labels)
    for i in range(k):
        for j in range(k):
            on = mask[i][j]
            ax.add_patch(Rectangle((j, k-1-i), 1, 1,
                                   fc=(PALETTE["ink"] if on else "white"),
                                   ec=PALETTE["ink"], lw=1.2))
            ax.text(j+.5, k-1-i+.5, str(labels[i][j]), ha="center", va="center",
                    fontsize=cellfs, fontweight="bold",
                    color=("white" if on else PALETTE["ink"]))
    ax.set_xlim(-0.15, k+0.15); ax.set_ylim(-0.15, k+0.15)
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_title(title, fontsize=9.4, pad=6)

# (a) checkerboard: b=1 where i+j is odd (1-indexed), as the slide says
lab = [[1,2,3,4],[5,6,7,8],[9,10,11,12],[13,14,15,16]]
msk = [[(i+j) % 2 == 1 for j in range(1,5)] for i in range(1,5)]
grid(axes[0], lab, msk, "(a) checkerboard mask\n$b=1$ where $i+j$ is odd", cellfs=9.5)
axes[0].text(2.0, -0.62, "8 black, 8 white", ha="center", fontsize=8.2,
             color=PALETTE["muted"])

# (b) squeeze: 4x4x1 -> 2x2x4, show the 2x2 spatial result
ax = axes[1]; ax.axis("off")
ax.set_xlim(-0.2, 5.6); ax.set_ylim(-0.9, 4.4)
for c in range(4):                        # four stacked 2x2 channel slices
    ox, oy = 0.42*c, 0.42*c
    for i in range(2):
        for j in range(2):
            ax.add_patch(Rectangle((ox + j*1.15, oy + (1-i)*1.15), 1.15, 1.15,
                                   fc="white", ec=PALETTE["ink"], lw=1.1,
                                   zorder=4-c, alpha=1.0))
ax.text(1.45, 3.95, "4 channels", fontsize=8.6, color=PALETTE["muted"])
for (i, j, v) in ((0,0,1),(0,1,3),(1,0,9),(1,1,11)):
    ax.text(0.57 + j*1.15, 0.57 + (1-i)*1.15, str(v), ha="center", va="center",
            fontsize=10, fontweight="bold", color=PALETTE["ink"], zorder=9)
ax.set_title("(b) squeeze\n" r"$4\times4\times1\ \to\ 2\times2\times4$", fontsize=9.4, pad=6)
ax.text(2.4, -0.68, "same 16 numbers,\nhalf the width and height", ha="center",
        fontsize=8.2, color=PALETTE["muted"])

# (c) channel mask after the squeeze -- four channels side by side
ax = axes[2]; ax.axis("off")
ax.set_xlim(-0.25, 4.5); ax.set_ylim(-1.5, 3.3)
for c in range(4):
    on = c < 2
    ax.add_patch(Rectangle((c*1.08, 0.55), 1.0, 1.9,
                           fc=(PALETTE["ink"] if on else "white"),
                           ec=PALETTE["ink"], lw=1.3))
    ax.text(c*1.08 + 0.5, 1.5, "ch%d" % (c+1), ha="center", va="center",
            fontsize=9.2, fontweight="bold", rotation=90,
            color=("white" if on else PALETTE["ink"]))
    ax.text(c*1.08 + 0.5, 0.18, "1" if on else "0", ha="center", va="center",
            fontsize=10, fontweight="bold",
            color=(PALETTE["ink"] if on else PALETTE["muted"]))
ax.text(1.08, 2.72, "$b=1$", ha="center", fontsize=9, color=PALETTE["ink"],
        fontweight="bold")
ax.text(3.24, 2.72, "$b=0$", ha="center", fontsize=9, color=PALETTE["muted"],
        fontweight="bold")
ax.set_title("(c) channel-wise mask\n$b=1$ on the first half", fontsize=9.4, pad=6)
ax.text(2.15, -1.02, "splits by CHANNEL, not by position \u2014\nso it mixes what (a) never could",
        ha="center", fontsize=8.2, color=PALETTE["muted"])

fig.tight_layout()
save(fig, "f06_masks.png")
