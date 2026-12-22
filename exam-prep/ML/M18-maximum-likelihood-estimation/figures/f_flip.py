exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE
import numpy as np
fig, axes = plt.subplots(1, 2, figsize=(11.2, 4.3))
# ---- left: the density, data varying, theta fixed -----------------------
ax = axes[0]
xs = np.linspace(-5, 11, 400)
for mu, col, ls in ((2.0, C["blue"], "-"), (5.0, C["amber"], "--")):
    ax.plot(xs, np.exp(-(xs-mu)**2/(2*1.5**2))/(1.5*np.sqrt(2*np.pi)),
            color=col, lw=2.3, ls=ls, label="$\\theta=%.0f$" % mu)
obs = [3.1, 4.4, 5.2, 6.1, 4.8]
for o in obs:
    ax.plot([o, o], [0, 0.021], color=C["ink"], lw=2)
    ax.plot(o, 0.021, "o", color=C["ink"], ms=5)
ax.set_xlabel("the data $x$   (this axis is what varies)", fontsize=10)
ax.set_ylabel("density", fontsize=10)
ax.set_title("a DENSITY: fix $\\theta$, vary $x$", fontsize=11.5,
             fontweight="bold", color=C["blue"])
ax.legend(fontsize=9, loc="upper right")
ax.set_ylim(0, 0.30)
# ---- right: the likelihood, data fixed, theta varying -------------------
ax = axes[1]
ths = np.linspace(0, 9, 500)
LL = np.array([sum(-(o-t)**2/(2*1.5**2) - np.log(1.5*np.sqrt(2*np.pi))
                   for o in obs) for t in ths])
L = np.exp(LL - LL.max())
ax.plot(ths, L, color=C["green"], lw=2.6)
ax.fill_between(ths, 0, L, color=C["green"], alpha=0.14)
best = ths[L.argmax()]
ax.axvline(best, color=C["red"], lw=1.8, ls="--")
ax.plot(best, 1.0, "o", color=C["red"], ms=8, zorder=5)
ax.annotate("$\\hat\\theta_{MLE} = %.2f$" % best, xy=(best, 1.0),
            xytext=(best+1.1, 0.86), color=C["red"], fontsize=10.5,
            fontweight="bold",
            arrowprops=dict(arrowstyle="-|>", color=C["red"], lw=1.4))
for o in obs:
    ax.plot([o, o], [0, 0.045], color=C["ink"], lw=2)
ax.set_xlabel("the parameter $\\theta$   (this axis is what varies)", fontsize=10)
ax.set_ylabel("likelihood (rescaled)", fontsize=10)
ax.set_title("a LIKELIHOOD: fix $x$, vary $\\theta$", fontsize=11.5,
             fontweight="bold", color=C["green"])
ax.set_ylim(0, 1.18)
fig.text(0.5, -0.36,
  "The same formula, read along two different axes, and the single most common source of\n"
  "confusion in this topic. On the left $\\theta$ is pinned and the data is free: that is a density,\n"
  "and it integrates to 1. On the right the five observations (black ticks) are pinned and $\\theta$\n"
  "is free: that is the likelihood, and it does NOT integrate to anything in particular. MLE\n"
  "asks a question only the right-hand picture can answer: which $\\theta$ makes what I saw likeliest?",
  ha="center", fontsize=9.6, color=C["muted"], linespacing=1.6)
save(fig, "flip")
