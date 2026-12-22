exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE
import numpy as np
fig, axes = plt.subplots(1, 2, figsize=(11.4, 4.0))
ax = axes[0]
xs = np.linspace(-4, 4, 700)
for s, col, lab in ((1.0, C["blue"], "$\\sigma=1.0$"),
                    (0.4, C["green"], "$\\sigma=0.4$"),
                    (0.15, C["red"], "$\\sigma=0.15$")):
    ax.plot(xs, [gauss(x, 0, s) for x in xs], lw=2.6, color=col, label=lab)
ax.axhline(1.0, color=C["ink"], ls="--", lw=1.6)
ax.text(-3.85, 1.08, "density = 1", fontsize=9.4, color=C["ink"], fontweight="bold")
ax.annotate("peak $%.2f$ \u2014 far above 1,\nand still a valid density" % gauss(0, 0, 0.15),
            xy=(0, gauss(0, 0, 0.15)), xytext=(0.55, 2.05), fontsize=9.3,
            fontweight="bold", color=C["red"], linespacing=1.5,
            arrowprops=dict(arrowstyle="->", color=C["red"], lw=1.6))
ax.set_ylim(0, 3.0); ax.set_xlim(-4, 4)
ax.legend(fontsize=9, loc="upper right")
ax.set_xlabel("$x$", fontsize=10)
ax.set_ylabel("density $p(x)$", fontsize=10)
ax.set_title("a density is not a probability", fontsize=11, fontweight="bold")
ax = axes[1]
s = 0.4
ax.plot(xs, [gauss(x, 0, s) for x in xs], lw=2.6, color=C["blue"])
m = (xs > -0.5) & (xs < 0.5)
ax.fill_between(xs[m], 0, [gauss(x, 0, s) for x in xs[m]],
                color=C["blue"], alpha=0.28)
from math import erf, sqrt
area = 0.5 * (erf(0.5 / (s * sqrt(2))) - erf(-0.5 / (s * sqrt(2))))
ax.text(0, 0.30, "area\n$=%.4f$" % area, ha="center", fontsize=10.5,
        fontweight="bold", color=C["ink"], linespacing=1.4)
ax.set_ylim(0, 1.15); ax.set_xlim(-2.2, 2.2)
ax.set_xlabel("$x$", fontsize=10)
ax.set_title("only the AREA is a probability", fontsize=11, fontweight="bold")
fig.text(0.5, -0.30,
  "The height of a density curve carries units of 'per unit of $x$', so it is not bounded by 1 and is not a\n"
  "probability. Only the area under a stretch of the curve is. Naive Bayes substitutes the height into the\n"
  "product anyway \u2014 which is legitimate, because every class is compared at the same $x$ and the widths cancel.",
  ha="center", fontsize=9.3, color=C["muted"], linespacing=1.6)
save(fig, "density")
