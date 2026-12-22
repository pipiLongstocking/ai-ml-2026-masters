exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE
import numpy as np
w, b = solve_wb()
al = solve_alpha()
fig, ax = plt.subplots(figsize=(7.4, 5.6))
ax.axhline(0, color=C["grid"], lw=1); ax.axvline(0, color=C["grid"], lw=1)
xs = np.linspace(-2.1, 2.1, 20)
ax.fill_between(xs, 1, 3, color=C["fill"], alpha=0.55, zorder=1)
ax.plot(xs, [2]*20, color=C["ink"], lw=2.4, zorder=4)
ax.plot(xs, [1]*20, color=C["muted"], lw=1.3, ls="--", zorder=3)
ax.plot(xs, [3]*20, color=C["muted"], lw=1.3, ls="--", zorder=3)
pos = PTS[LAB > 0]; neg = PTS[LAB < 0]
ax.scatter(pos[:,0], pos[:,1], s=105, c=C["red"], marker="s",
           edgecolor="white", lw=1.3, zorder=6, label="$y=+1$")
ax.scatter(neg[:,0], neg[:,1], s=105, c=C["blue"],
           edgecolor="white", lw=1.3, zorder=6, label="$y=-1$")
svs = [(0,1,"$x_1$", al[0]), (-1,3,"$x_2$", al[1]), (1,3,"$x_3$", al[2])]
for x, y, nm, a in svs:
    ax.scatter(x, y, s=330, facecolor="none", edgecolor=C["green"],
               lw=2.5, zorder=7)
    ax.text(x+0.17, y+0.20, "%s\n$\\alpha=%.2f$" % (nm, a), color=C["green"],
            fontsize=10, fontweight="bold", zorder=8)
ax.text(-2.0, 2.12, "boundary  $y=2$", color=C["ink"],
        fontsize=10.5, fontweight="bold")
ax.text(-2.05, 3.10, "$w\\cdot x+b=+1$", color=C["muted"], fontsize=9.3)
ax.text(-2.0, 0.72, "$w\\cdot x+b=-1$", color=C["muted"], fontsize=9.5)
ax.annotate("", xy=(1.72,3), xytext=(1.72,1),
            arrowprops=dict(arrowstyle="<|-|>", color=C["green"], lw=2))
ax.text(1.80, 2.0, "margin\n$=2$", color=C["green"], fontsize=10,
        fontweight="bold", va="center")
ax.annotate("", xy=(2.18,2.0), xytext=(2.18,1.1),
            arrowprops=dict(arrowstyle="-|>", color=C["purple"], lw=2))
ax.text(2.26, 1.05, "$w=[0,1]$", color=C["purple"],
        fontsize=9.8, fontweight="bold", va="center")
ax.set_xlim(-2.1, 3.1); ax.set_ylim(-1.5, 4.7)
ax.set_xticks([-1,0,1]); ax.set_yticks([-1,0,1,2,3,4])
ax.legend(loc="lower left", fontsize=9.5, framealpha=0.95)
ax.set_xlabel(
  "The deck's worked example, solved. Eight points; only the three\n"
  "circled ones have $\\alpha>0$. The other five sit strictly outside\n"
  "the shaded band, add nothing to $w$, and could be deleted without\n"
  "moving the line at all. The boundary lands at $y=2$ with margin $2$;\n"
  "a brute-force search confirms this is the true optimum.",
  fontsize=9.5, color=C["muted"], linespacing=1.6)
save(fig, "example")
