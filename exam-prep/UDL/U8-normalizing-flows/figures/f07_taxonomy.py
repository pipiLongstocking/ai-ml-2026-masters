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

fig, axes = plt.subplots(1, 4, figsize=(7.4, 2.7))
rng = np.random.default_rng(11)
n = 10

def lower():                       # 1. autoregressive
    M = np.zeros((n, n))
    for i in range(n):
        for j in range(i+1): M[i, j] = 0.30 + 0.65*rng.random()
    return M

def coupling():                    # 2. block coupling
    d = n//2
    M = np.zeros((n, n))
    for i in range(n): M[i, i] = 0.85
    M[d:, :d] = 0.20 + 0.55*rng.random((d, d))
    return M

def lowrank():                     # 3. det identity (planar/radial)
    u = rng.random((n, 1)); v = rng.random((1, n))
    M = u @ v
    M = 0.22 + 0.7*(M - M.min())/(M.max()-M.min())
    np.fill_diagonal(M, 0.95)
    return M

def arbitrary():                   # 4. stochastic estimation
    return 0.12 + 0.8*rng.random((n, n))

specs = [("1. autoregressive", "IAF / MAF / NAF", "lower triangular", lower()),
         ("2. block coupling", "NICE / RealNVP / Glow", "triangular + structured", coupling()),
         ("3. det identity", "planar / radial / Sylvester", "low rank", lowrank()),
         ("4. stochastic est.", "Residual Flow / FFJORD", "arbitrary", arbitrary())]

for ax, (t, models, shape, M) in zip(axes, specs):
    ax.imshow(M, cmap="Blues", vmin=0, vmax=1.15)
    ax.set_xticks([]); ax.set_yticks([])
    for sp in ax.spines.values(): sp.set_edgecolor(PALETTE["muted"]); sp.set_linewidth(0.9)
    ax.set_title(t, fontsize=9.2, pad=5)
    ax.set_xlabel(models + "\n" + r"$\bf{" + shape.replace(" ", r"\ ") + r"}$",
                  fontsize=7.6, labelpad=6, color=PALETTE["muted"])

fig.text(0.5, 0.015,
         "Left to right: more freedom for the network, costlier determinant — "
         "every flow family sits somewhere on this one axis.",
         ha="center", fontsize=8.8, color=PALETTE["ink"])
fig.tight_layout(rect=[0, 0.06, 1, 1])
save(fig, "f07_taxonomy.png")
