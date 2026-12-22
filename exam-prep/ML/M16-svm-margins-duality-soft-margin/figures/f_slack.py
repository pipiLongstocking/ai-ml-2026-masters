exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
C = PALETTE
import numpy as np
fig, axes = plt.subplots(1, 2, figsize=(11.0, 4.6),
                         gridspec_kw={"width_ratios":[1.25,1]})
# ---- left: the three zones -------------------------------------------
ax = axes[0]
xs = np.linspace(-0.3, 5.3, 40)
ax.fill_between(xs, 1.1, 2.9, color=C["fill"], alpha=0.55, zorder=1)
ax.plot(xs, [2.0]*40, color=C["ink"], lw=2.3, zorder=4)
ax.plot(xs, [2.9]*40, color=C["muted"], lw=1.2, ls="--", zorder=3)
ax.plot(xs, [1.1]*40, color=C["muted"], lw=1.2, ls="--", zorder=3)
good = np.array([[0.6,3.9],[1.5,4.3],[2.6,3.6],[3.8,4.1],[4.7,3.5]])
inside = np.array([[1.1,2.5],[3.3,2.3]])
wrong = np.array([[2.0,1.45],[4.2,0.55]])
ax.scatter(good[:,0], good[:,1], s=95, c=C["red"], marker="s",
           edgecolor="white", lw=1.2, zorder=6)
ax.scatter(inside[:,0], inside[:,1], s=95, c=C["red"], marker="s",
           edgecolor=C["amber"], lw=2.2, zorder=6)
ax.scatter(wrong[:,0], wrong[:,1], s=95, c=C["red"], marker="s",
           edgecolor=C["purple"], lw=2.4, zorder=6)
low = np.array([[0.5,0.3],[1.7,0.6],[3.0,0.2],[4.4,0.4]])
ax.scatter(low[:,0], low[:,1], s=95, c=C["blue"], edgecolor="white",
           lw=1.2, zorder=6)
for p, t, col in [(good[2],"$\\xi=0$",C["green"]),
                  (inside[1],"$0<\\xi<1$",C["amber"]),
                  (wrong[1],"$\\xi>1$",C["purple"])]:
    ax.annotate(t, xy=(p[0],p[1]), xytext=(p[0]+0.42,p[1]+0.62),
                color=col, fontsize=10.5, fontweight="bold",
                arrowprops=dict(arrowstyle="-|>", color=col, lw=1.6))
ax.text(0.0, 4.75, "correct, beyond the margin \u2014 no penalty",
        color=C["green"], fontsize=9.3, fontweight="bold")
ax.text(0.0, -0.45, "the only genuine MISTAKES are $\\xi>1$",
        color=C["purple"], fontsize=9.3, fontweight="bold")
ax.set_xlim(-0.3, 5.6); ax.set_ylim(-0.75, 5.1)
ax.set_xticks([]); ax.set_yticks([])
ax.set_title("three zones, not two", fontsize=11.5, fontweight="bold")
# ---- right: the hinge --------------------------------------------------
ax = axes[1]
m = np.linspace(-1.2, 3.0, 300)
ax.plot(m, np.maximum(0, 1-m), color=C["blue"], lw=2.6, zorder=4,
        label="hinge  $\\xi=\\max(0,1-yf)$")
ax.plot(m, (m < 0).astype(float), color=C["red"], lw=1.8, ls="--",
        zorder=3, label="0/1 loss (what we wish)")
ax.axvline(1, color=C["green"], lw=1.3, ls=":")
ax.axvline(0, color=C["grid"], lw=1)
ax.text(1.06, 0.30, "$yf=1$\nmargin edge", color=C["green"],
        fontsize=9.2, fontweight="bold", va="bottom")
ax.set_xlim(-1.2, 3.0); ax.set_ylim(-0.15, 2.35)
ax.set_xlabel("functional margin  $y\\,f(x)$", fontsize=10)
ax.set_ylabel("penalty", fontsize=10)
ax.legend(fontsize=8.8, loc="upper right", framealpha=0.95)
ax.set_title("the hinge is a convex stand-in", fontsize=11.5, fontweight="bold")
fig.text(0.5, -0.23,
  "A point can be on the CORRECT side and still be charged. The penalty starts at the\n"
  "margin edge ($yf=1$), not at the boundary ($yf=0$), so a correctly-classified point\n"
  "inside the band pays $0<\\xi<1$. Only $\\xi>1$ is genuinely misclassified. The right\n"
  "panel says why we use the hinge at all: the loss we actually want (dashed) is a step,\n"
  "flat everywhere, so gradient descent has nothing to follow. The hinge is the closest\n"
  "convex function sitting above it.",
  ha="center", fontsize=9.6, color=C["muted"], linespacing=1.6)
save(fig, "slack")
