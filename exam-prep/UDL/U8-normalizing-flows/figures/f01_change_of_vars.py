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

# --- (a) linear stretch: x~U[0,1], y = 2x+1 ---
ax = axes[0]
ax.plot([0, 0, 1, 1], [0, 1, 1, 0], color=PALETTE["blue"], lw=2.2, label=r"$p_X$")
ax.fill_between([0, 1], 0, 1, color=PALETTE["blue"], alpha=0.16)
ax.plot([1, 1, 3, 3], [0, .5, .5, 0], color=PALETTE["red"], lw=2.2, ls="--", label=r"$p_Y$")
ax.fill_between([1, 3], 0, .5, color=PALETTE["red"], alpha=0.14, hatch="//",
                edgecolor=PALETTE["red"], lw=0)
ax.set_xlim(-.4, 3.5); ax.set_ylim(0, 1.3)
ax.set_title("(a)  $y=2x+1$:  twice as wide,\nso half as tall", fontsize=9.5)
ax.set_xlabel("value"); ax.legend(fontsize=8, loc="upper right", frameon=False)
ax.text(.5, 1.08, "area 1", ha="center", fontsize=8, color=PALETTE["blue"])
ax.text(2.0, .58, "area 1", ha="center", fontsize=8, color=PALETTE["red"])

# --- (b) the map itself, showing dx -> dy ---
ax = axes[1]
xs = np.linspace(0, 1, 100)
ax.plot(xs, 2*xs+1, color=PALETTE["ink"], lw=2.4, zorder=4)
x0, w = 0.30, 0.22
y0, y1 = 2*x0+1, 2*(x0+w)+1
# projection lines from the x-interval up to the curve and across to the y-axis
for xv, yv in ((x0, y0), (x0+w, y1)):
    ax.plot([xv, xv], [0, yv], color=PALETTE["muted"], lw=1.0, ls=":", zorder=1)
    ax.plot([0, xv], [yv, yv], color=PALETTE["muted"], lw=1.0, ls=":", zorder=1)
ax.add_patch(Rectangle((x0, 0), w, y1, fc=PALETTE["fill"], ec="none", zorder=0))
# the two intervals, drawn ON their own axes
ax.plot([x0, x0+w], [0.07, 0.07], color=PALETTE["blue"], lw=5, solid_capstyle="butt", zorder=5)
ax.plot([0.012, 0.012], [y0, y1], color=PALETTE["red"], lw=5, solid_capstyle="butt", zorder=5)
ax.annotate("", xy=(0.012, y0), xytext=(0.012, y1),
            arrowprops=dict(arrowstyle="<->", color=PALETTE["red"], lw=1.2), zorder=6)
ax.text(x0+w/2, 0.26, r"$dx$", color=PALETTE["blue"], fontsize=11,
        fontweight="bold", ha="center")
ax.text(0.055, (y0+y1)/2, r"$dy$", color=PALETTE["red"], fontsize=11,
        fontweight="bold", va="center", ha="left")
ax.text(0.70, 1.75, "slope 2", color=PALETTE["ink"], fontsize=9.5,
        fontweight="bold", rotation=31)
ax.set_xlim(-.02, 1.05); ax.set_ylim(0, 3.35)
ax.set_xlabel("$x$"); ax.set_ylabel("$y$")
ax.set_title("(b)  slope 2 $\\Rightarrow$ $dy=2\\,dx$:\nthe slope IS the stretch", fontsize=9.5)

# --- (c) nonlinear: z = x^2 on U[0,1] ---
ax = axes[2]
zs = np.linspace(0.004, 1, 400)
ax.plot(zs, 1/(2*np.sqrt(zs)), color=PALETTE["green"], lw=2.4)
ax.fill_between(zs, 0, 1/(2*np.sqrt(zs)), color=PALETTE["green"], alpha=0.15)
ax.axhline(1.0, color=PALETTE["muted"], lw=1.4, ls=":")
ax.text(0.52, 1.12, "flat $p_X$ before", fontsize=8, color=PALETTE["muted"])
ax.annotate(r"$p_Z(z)=\dfrac{1}{2\sqrt{z}}$", xy=(0.30, 0.95), xytext=(0.40, 2.6),
            fontsize=9.5, color=PALETTE["green"],
            arrowprops=dict(arrowstyle="-|>", color=PALETTE["green"], lw=1.4))
ax.set_xlim(0, 1.02); ax.set_ylim(0, 4.0)
ax.set_xlabel("$z$"); ax.set_title("(c)  $z=x^2$ squeezes near 0,\nso density piles up there", fontsize=9.5)

for a in axes: a.tick_params(labelsize=8.5)
fig.tight_layout()
save(fig, "f01_change_of_vars.png")
