exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE
import numpy as np
fig, axes = plt.subplots(1, 3, figsize=(11.6, 3.5))
g = np.linspace(0, 1, 400)
for ax, (fn, t, col) in zip(axes, [
        (lambda x: lik(x, 3), "likelihood\n$P(Y{=}3\\mid X{=}x)=x(1-x)^2$", C["blue"]),
        (prior, "prior\n$f(x)=2x$", C["amber"]),
        (lambda x: post_un(x, 3), "posterior $\\propto$ likelihood $\\times$ prior\n$2x^2(1-x)^2$", C["green"])]):
    ax.plot(g, fn(g), lw=2.6, color=col)
    ax.fill_between(g, 0, fn(g), color=col, alpha=0.14)
    ax.set_title(t, fontsize=10, fontweight="bold")
    ax.set_xlabel("$x$", fontsize=10)
    ax.set_xlim(0, 1); ax.set_ylim(bottom=0)
# mark the two argmaxes
axes[0].axvline(1/3, color=C["red"], ls="--", lw=1.8)
axes[0].text(1/3+0.04, lik(1/3,3)*0.55, "MLE\n$x=1/3$", color=C["red"],
             fontsize=9.5, fontweight="bold")
axes[2].axvline(0.5, color=C["red"], ls="--", lw=1.8)
axes[2].text(0.53, 0.125*0.55, "MAP\n$x=0.5$", color=C["red"],
             fontsize=9.5, fontweight="bold")
axes[2].plot([0.5], [0.125], "o", color=C["red"], ms=7)
fig.text(0.5, -0.34,
  "The one swap. MLE maximises the left panel alone; MAP maximises the right, which is the left\n"
  "multiplied by the middle. The prior $2x$ says larger $x$ was more plausible before any data arrived,\n"
  "so it drags the estimate up from $1/3$ to $1/2$. A flat prior would leave the two identical.",
  ha="center", fontsize=9.3, color=C["muted"], linespacing=1.6)
save(fig, "swap")
