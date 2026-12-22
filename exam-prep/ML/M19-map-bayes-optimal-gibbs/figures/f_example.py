exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE
import numpy as np
fig, axes = plt.subplots(1, 2, figsize=(11.4, 4.0))
g = np.linspace(0, 1, 600)
# ---- left: the posterior and its three stationary points -------------
ax = axes[0]
ax.plot(g, post_un(g), lw=2.8, color=C["green"])
ax.fill_between(g, 0, post_un(g), color=C["green"], alpha=0.13)
for r, lab in [(0.0, "$x=0$"), (0.5, "$x=0.5$"), (1.0, "$x=1$")]:
    v = post_un(np.array([r]))[0]
    ax.plot([r], [v], "o", ms=8,
            color=C["red"] if r == 0.5 else C["muted"])
    ax.annotate("%s\n%.3f" % (lab, v), xy=(r, v),
                xytext=(r + (0.07 if r < 0.9 else -0.17), v + 0.016),
                fontsize=9.5, fontweight="bold",
                color=C["red"] if r == 0.5 else C["muted"])
ax.set_ylim(0, 0.165)
ax.set_title("$2x^2(1-x)^2$: three roots, one maximum", fontsize=11, fontweight="bold")
ax.set_xlabel("$x$", fontsize=10)
# ---- right: the derivative crossing zero -----------------------------
ax = axes[1]
d = 4*g - 12*g**2 + 8*g**3
ax.plot(g, d, lw=2.8, color=C["purple"])
ax.axhline(0, color=C["ink"], lw=1.2)
for r in (0.0, 0.5, 1.0):
    ax.plot([r], [0], "o", ms=8, color=C["red"] if r == 0.5 else C["muted"])
ax.annotate("max", xy=(0.5, 0), xytext=(0.54, 0.22), fontsize=9.5,
            fontweight="bold", color=C["red"])
ax.annotate("minima", xy=(0.0, 0), xytext=(0.06, -0.30), fontsize=9.5,
            fontweight="bold", color=C["muted"])
ax.set_title("$\\frac{d}{dx}=4x-12x^2+8x^3$", fontsize=11, fontweight="bold")
ax.set_xlabel("$x$", fontsize=10)
fig.text(0.5, -0.33,
  "Setting the derivative to zero finds all three stationary points at once. Two of them, $x=0$ and $x=1$,\n"
  "are MINIMA where the posterior is zero. Only $x=0.5$ is the maximum. Always check which root you have:\n"
  "a derivative of zero marks a flat spot, not necessarily a peak.",
  ha="center", fontsize=9.3, color=C["muted"], linespacing=1.6)
save(fig, "example")
