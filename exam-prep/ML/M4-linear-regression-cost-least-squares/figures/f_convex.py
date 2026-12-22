exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
C = PALETTE
import numpy as np
fig, (ax, bx) = plt.subplots(1, 2, figsize=(11.0, 4.0))
x = np.linspace(-2.4, 2.4, 400)

ax.plot(x, x**2 + 0.4, color=C["green"], lw=2.2)
p0, p1 = -1.8, 1.5
ax.plot([p0, p1], [p0**2+0.4, p1**2+0.4], color=C["blue"], lw=1.8, ls="--")
ax.plot([p0, p1], [p0**2+0.4, p1**2+0.4], "o", ms=7, color=C["blue"], zorder=5)
ax.fill_between([p0, p1],
                [p0**2+0.4, p1**2+0.4],
                [p0**2+0.4, p1**2+0.4], color=C["blue"], alpha=0)
xx = np.linspace(p0, p1, 60)
chord = (p0**2+0.4) + (xx-p0)*((p1**2+0.4)-(p0**2+0.4))/(p1-p0)
ax.fill_between(xx, xx**2+0.4, chord, color=C["blue"], alpha=0.14)
ax.plot([0], [0.4], "o", ms=9, color=C["red"], zorder=6)
ax.annotate("the one minimum", xy=(0, 0.4), xytext=(0.15, 2.6), fontsize=8.6,
            color=C["red"], arrowprops=dict(arrowstyle="->", color=C["red"], lw=1.2))
ax.set_title("CONVEX  —  the chord lies above the graph", fontsize=9.8,
             color=C["green"], pad=7)

ax.set_ylim(-0.6, 6.4); ax.set_xticks([]); ax.set_yticks([])

g = 0.55*x**4 - 2.2*x**2 + 0.35*x + 3.4
bx.plot(x, g, color=C["red"], lw=2.2)
q0, q1 = -1.9, 1.1
i0 = np.argmin(abs(x-q0)); i1 = np.argmin(abs(x-q1))
bx.plot([q0, q1], [g[i0], g[i1]], color=C["blue"], lw=1.8, ls="--")
bx.plot([q0, q1], [g[i0], g[i1]], "o", ms=7, color=C["blue"], zorder=5)
xx = np.linspace(q0, q1, 60)
gg = 0.55*xx**4 - 2.2*xx**2 + 0.35*xx + 3.4
ch = g[i0] + (xx-q0)*(g[i1]-g[i0])/(q1-q0)
bx.fill_between(xx, gg, ch, where=gg > ch, color=C["red"], alpha=0.22)
lo = np.argmin(g)
bx.plot([x[lo]], [g[lo]], "o", ms=9, color=C["green"], zorder=6)
m2 = np.argmin(np.where(x > 0.5, g, 1e9))
bx.plot([x[m2]], [g[m2]], "o", ms=9, color=C["amber"], zorder=6)
bx.annotate("global minimum", xy=(x[lo], g[lo]), xytext=(x[lo]-0.15, g[lo]+2.1),
            ha="center", fontsize=8.4, color=C["green"],
            arrowprops=dict(arrowstyle="->", color=C["green"], lw=1.1))
bx.annotate("a LOCAL minimum\ngradient descent can stop here", xy=(x[m2], g[m2]),
            xytext=(1.05, 4.9), ha="center", fontsize=8.2, color=C["amber"],
            arrowprops=dict(arrowstyle="->", color=C["amber"], lw=1.1))
bx.set_title("NOT CONVEX  —  the chord dips below", fontsize=9.8, color=C["red"], pad=7)

bx.set_ylim(-0.6, 6.4); bx.set_xticks([]); bx.set_yticks([])
fig.suptitle("convex: the line segment between any two points on the graph lies "
             "above or on the graph", fontsize=9.0, color=C["muted"], y=1.0)
fig.text(0.27, 0.035, "any local minimum IS the global minimum.\n"
                       "gradient descent cannot get stuck.",
         ha="center", fontsize=8.4, color=C["muted"])
fig.text(0.76, 0.035, "many minima. where you end up\ndepends on where you started.",
         ha="center", fontsize=8.4, color=C["muted"])
fig.tight_layout(rect=(0, 0.14, 1, 0.92))
save(fig, "convex")
