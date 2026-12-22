exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE
import numpy as np
X, y, true, sig = reg_data()
th = ols(X, y)
fig, axes = plt.subplots(1, 2, figsize=(11.4, 4.3))
# ---- left: the probabilistic picture ------------------------------------
ax = axes[0]
xs = np.linspace(X[:,1].min()-0.4, X[:,1].max()+0.4, 50)
ax.plot(xs, th[0]+th[1]*xs, color=C["ink"], lw=2.4, zorder=4)
ax.scatter(X[:,1], y, s=26, c=C["blue"], alpha=0.75, zorder=5, edgecolor="none")
for xc in (-3.0, 0.5, 3.6):
    mu = th[0]+th[1]*xc
    ys = np.linspace(mu-3*sig, mu+3*sig, 90)
    d = np.exp(-(ys-mu)**2/(2*sig**2))
    ax.plot(xc + d*0.9, ys, color=C["red"], lw=1.9, zorder=6)
    ax.plot([xc, xc], [mu-3*sig, mu+3*sig], color=C["red"], lw=0.9,
            ls=":", zorder=3)
ax.set_xlabel("$x$", fontsize=10); ax.set_ylabel("$y$", fontsize=10)
ax.set_title("$y^{(i)} \\mid x^{(i)};\\theta \\sim N(\\theta^{\\!\\top}x^{(i)},\\,\\sigma^2)$",
             fontsize=11.5, fontweight="bold")
# ---- right: the two objectives are the same ------------------------------
ax = axes[1]
slopes = np.linspace(th[1]-1.1, th[1]+1.1, 260)
S = np.array([sse(X, y, np.array([th[0], s])) for s in slopes])
L = np.array([gauss_LL(X, y, np.array([th[0], s]), sig) for s in slopes])
ax.plot(slopes, (S-S.min())/(S.max()-S.min()), color=C["blue"], lw=2.6,
        label="sum of squared errors")
ax.plot(slopes, 1-(L-L.min())/(L.max()-L.min()), color=C["amber"], lw=2.6,
        ls="--", label="$-\\log$ likelihood (rescaled)")
ax.axvline(th[1], color=C["red"], lw=1.8, ls=":")
ax.plot(th[1], 0, "o", color=C["red"], ms=9, zorder=6)
ax.text(th[1]+0.06, 0.09, "both minimised at\nthe same $\\hat\\theta_1 = %.4f$" % th[1],
        color=C["red"], fontsize=9.6, fontweight="bold", linespacing=1.4)
ax.set_xlabel("slope $\\theta_1$", fontsize=10)
ax.set_ylabel("objective, rescaled to $[0,1]$", fontsize=10)
ax.set_title("two names, one curve", fontsize=11.5, fontweight="bold",
             color=C["green"])
ax.legend(fontsize=9, loc="upper center")
fig.text(0.5, -0.33,
  "Assume the noise is Gaussian and the log-likelihood becomes a negative constant times the\n"
  "sum of squared errors. The two curves on the right are not merely similar \u2014 they are the same\n"
  "function, rescaled. So least-squares regression, which we derived in an early unit with no\n"
  "probability at all, turns out to be maximum likelihood under a Gaussian-noise assumption you\n"
  "were making without saying so.",
  ha="center", fontsize=9.6, color=C["muted"], linespacing=1.6)
save(fig, "lsq")
