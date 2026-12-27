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

fig = plt.figure(figsize=(7.4, 3.2))
gs  = fig.add_gridspec(1, 2, width_ratios=[1.62, 1.0], wspace=0.22)

# ---------------- left: the coupling block ----------------
ax = fig.add_subplot(gs[0]); ax.axis("off")
ax.set_xlim(0, 10.4); ax.set_ylim(-0.1, 6.2)

Y_TOP, Y_BOT, Y_NN = 4.70, 0.75, 2.45
rbox(ax, 0.25, Y_TOP, 1.75, 0.92, r"$z_{1:d}$", PALETTE["blue"], fs=11)
rbox(ax, 0.25, Y_BOT, 1.75, 0.92, r"$z_{d+1:n}$", PALETTE["purple"], fs=11)
rbox(ax, 8.30, Y_TOP, 1.80, 0.92, r"$x_{1:d}$", PALETTE["blue"], fs=11)
rbox(ax, 8.30, Y_BOT, 1.80, 0.92, r"$x_{d+1:n}$", PALETTE["purple"], fs=11)

# identity path: one clean straight arrow, nothing in its way
yc = Y_TOP + 0.46
ax.annotate("", xy=(8.25, yc), xytext=(2.05, yc),
            arrowprops=dict(arrowstyle="-|>", color=PALETTE["blue"], lw=2.4))
ax.text(5.15, yc + 0.26, "copied unchanged  (identity)", ha="center",
        fontsize=9, color=PALETTE["blue"])

# the conditioner, sitting BELOW the identity line
rbox(ax, 3.95, Y_NN, 2.45, 1.05, "any NN\n" + r"$\to\ \alpha_\theta,\ \mu_\theta$",
     PALETTE["amber"], fs=10)
ax.add_patch(Circle((3.20, yc), 0.095, fc=PALETTE["blue"], ec="none", zorder=6))
ax.plot([3.20, 3.20], [Y_NN + 0.52, yc], color=PALETTE["amber"], lw=1.9, zorder=1)
ax.annotate("", xy=(3.90, Y_NN + 0.52), xytext=(3.20, Y_NN + 0.52),
            arrowprops=dict(arrowstyle="-|>", color=PALETTE["amber"], lw=1.9))

# scale-and-shift on the lower path
rbox(ax, 3.95, Y_BOT - 0.05, 2.45, 1.02, r"$\odot\,e^{\alpha_\theta}\ +\ \mu_\theta$",
     PALETTE["purple"], fs=10.5)
yb = Y_BOT + 0.46
arrow(ax, (2.05, yb), (3.90, yb), PALETTE["purple"], lw=2.2)
arrow(ax, (6.45, yb), (8.25, yb), PALETTE["purple"], lw=2.2)
ax.annotate("", xy=(5.18, yb + 0.56), xytext=(5.18, Y_NN),
            arrowprops=dict(arrowstyle="-|>", color=PALETTE["amber"], lw=1.9))
ax.text(5.46, (Y_NN + yb) / 2 + 0.22, r"$\alpha_\theta,\ \mu_\theta$", fontsize=10,
        color=PALETTE["amber"], fontweight="bold", va="center")
ax.set_title("one affine coupling layer (RealNVP)", fontsize=10.5, pad=4)

# ---------------- right: the Jacobian ----------------
ax = fig.add_subplot(gs[1])
n, d = 8, 4
M = np.zeros((n, n))
rng = np.random.default_rng(3)
for i in range(d): M[i, i] = 0.92
for i in range(d, n): M[i, i] = 0.80 + 0.2 * rng.random()
M[d:, :d] = 0.18 + 0.30 * rng.random((d, d))
ax.imshow(M, cmap="Blues", vmin=0, vmax=1.30)
ax.set_xticks([]); ax.set_yticks([])
ax.axhline(d - 0.5, color=PALETTE["ink"], lw=1.2)
ax.axvline(d - 0.5, color=PALETTE["ink"], lw=1.2)
ax.text(2.6, 0.7, "$I$", ha="center", va="center", fontsize=13, color=PALETTE["ink"])
ax.text(5.5, 1.5, "$0$", ha="center", va="center", fontsize=13, color=PALETTE["ink"])
ax.text(1.5, 5.3, "whatever\nthe NN does", ha="center", va="center",
        fontsize=7.6, color=PALETTE["ink"])
ax.text(5.15, 6.85, r"diag($e^{\alpha}$)", ha="center", va="center",
        fontsize=8.6, color=PALETTE["ink"], fontweight="bold")
ax.set_title(r"$\partial x/\partial z$: lower triangular", fontsize=9.8, pad=5)

fig.text(0.5, 0.015,
         "Only the two diagonal blocks reach the determinant — the bottom-left block, "
         "however wild, never does.",
         ha="center", fontsize=8.8, color=PALETTE["muted"])
fig.subplots_adjust(left=0.02, right=0.98, top=0.88, bottom=0.14)
save(fig, "f05_coupling.png")
