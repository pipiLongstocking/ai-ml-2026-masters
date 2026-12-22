exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE
import numpy as np
fig, axes = plt.subplots(1, 2, figsize=(11.0, 4.6))
# -- left: the raw data, hopeless for a line --------------------------
ax = axes[0]
B = np.array(BLUE, float); R = np.array(RED, float)
ax.axhline(0, color=C["grid"], lw=1); ax.axvline(0, color=C["grid"], lw=1)
ax.scatter(B[:,0], B[:,1], s=110, c=C["blue"], edgecolor="white",
           lw=1.3, zorder=5, label="$y=-1$")
ax.scatter(R[:,0], R[:,1], s=110, c=C["red"], marker="s",
           edgecolor="white", lw=1.3, zorder=5, label="$y=+1$")
th = np.linspace(0, 2*np.pi, 200)
ax.plot(1.7*np.cos(th), 1.7*np.sin(th), color=C["green"], lw=2, ls="--", zorder=4)
ax.text(0, 2.75, "a CIRCLE separates them easily\n\u2014 but no straight line does",
        color=C["green"], fontsize=10, fontweight="bold", ha="center")
ax.set_xlim(-3.2, 3.2); ax.set_ylim(-3.1, 3.6)
ax.set_xticks([-2,-1,0,1,2]); ax.set_yticks([-2,-1,0,1,2])
ax.set_title("original space", fontsize=11.5, fontweight="bold")
ax.legend(loc="lower right", fontsize=9, framealpha=0.95)
# -- right: after the mapping ------------------------------------------
ax = axes[1]
PB = np.array([Phi(p) for p in BLUE], float)
PR = np.array([Phi(p) for p in RED], float)
w, b = ex1_wb()
xs = np.linspace(-2.6, 13.5, 40)
ax.plot(xs, (-b - w[0]*xs)/w[1], color=C["ink"], lw=2.4, zorder=4)
ax.plot(xs, (1-b - w[0]*xs)/w[1], color=C["muted"], lw=1.2, ls="--", zorder=3)
ax.plot(xs, (-1-b - w[0]*xs)/w[1], color=C["muted"], lw=1.2, ls="--", zorder=3)
ax.fill_between(xs, (-1-b-w[0]*xs)/w[1], (1-b-w[0]*xs)/w[1],
                color=C["fill"], alpha=0.28, zorder=1)
ax.scatter(PB[:,0], PB[:,1], s=110, c=C["blue"], edgecolor="white",
           lw=1.3, zorder=6)
ax.scatter(PR[:,0], PR[:,1], s=110, c=C["red"], marker="s",
           edgecolor="white", lw=1.3, zorder=6)
for s, nm in zip(SV, ["$S_1$", "$S_2$", "$S_3$"]):
    ax.scatter(s[0], s[1], s=330, facecolor="none", edgecolor=C["green"],
               lw=2.4, zorder=7)
    ax.text(s[0]+0.5, s[1]+0.55, nm, color=C["green"], fontsize=11,
            fontweight="bold", zorder=8)
ax.text(-2.2, 12.3, "$w=(\\frac{1}{8},\\frac{1}{8})$,  $b=-\\frac{5}{4}$",
        color=C["ink"], fontsize=10, fontweight="bold")
ax.set_xlim(-2.6, 13.5); ax.set_ylim(-2.6, 14.0)
ax.set_title("after $\\Phi$ \u2014 now a line works", fontsize=11.5,
             fontweight="bold", color=C["green"])
fig.text(0.5, -0.20,
  "The inner square sits inside the outer diamond, so no line can split them. The deck's $\\Phi$\n"
  "leaves every point with $\\|x\\| < 2$ exactly where it is and throws the four outer points far\n"
  "up and to the right. In the new space a straight line separates them with room to spare, and\n"
  "three points (circled) pin the margin. That line, pulled back, is a curve in the original space.",
  ha="center", fontsize=9.6, color=C["muted"], linespacing=1.6)
save(fig, "lift")
