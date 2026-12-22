exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
C = PALETTE
import numpy as np
def sig(z): return 1/(1+np.exp(-z))
fig, (ax, bx) = plt.subplots(1, 2, figsize=(11.2, 4.3))
z = np.linspace(-8, 8, 600)
ax.plot(z, sig(z), color=C["blue"], lw=2.6)
ax.axhline(0.5, color=C["amber"], lw=1.4, ls="--")
ax.axvline(0, color=C["amber"], lw=1.4, ls="--")
ax.axhline(0, color=C["ink"], lw=0.9); ax.axhline(1, color=C["muted"], lw=0.9, ls=":")
ax.plot(0, 0.5, "o", ms=10, color=C["amber"], zorder=6)
ax.annotate(r"$\sigma(0) = 0.5$" "\nTHE DECISION BOUNDARY", xy=(0, 0.5),
            xytext=(1.0, 0.24), fontsize=8.6, color=C["amber"],
            arrowprops=dict(arrowstyle="->", color=C["amber"], lw=1.3))
ax.annotate("saturates at 1 \u2014 residual \u2192 0,\nso a point out here barely pulls",
            xy=(6.2, sig(6.2)), xytext=(-7.7, 0.80), fontsize=7.8, color=C["green"],
            arrowprops=dict(arrowstyle="->", color=C["green"], lw=1.1))
ax.annotate("saturates at 0", xy=(-6.2, sig(-6.2)), xytext=(-7.7, 0.15),
            fontsize=7.8, color=C["green"],
            arrowprops=dict(arrowstyle="->", color=C["green"], lw=1.1))
ax.set_xlabel(r"$z = \theta_0 + \boldsymbol{\theta}^{\mathsf{T}}x$", fontsize=10)
ax.set_ylabel(r"$\sigma(z) = h_{\boldsymbol{\theta}}(x)$", fontsize=10)
ax.set_title(r"the sigmoid: $\sigma(z) = \dfrac{1}{1+e^{-z}}$",
             fontsize=10.6, color=C["blue"], pad=10)
ax.set_ylim(-0.12, 1.12); ax.grid(alpha=0.15)
for w, st, lab in ((0.6, "-", r"$|\theta_1|$ small " "\u2014 a gentle ramp"),
                   (2.0, "--", r"moderate"),
                   (8.0, ":", r"$|\theta_1|$ large " "\u2014 nearly a step")):
    bx.plot(z, sig(w*(z - 1.5)), color=C["purple"], lw=2.0, ls=st, label=lab)
bx.axhline(0.5, color=C["muted"], lw=1.1, ls=":")
bx.axvline(1.5, color=C["amber"], lw=1.5)
bx.annotate("the boundary sits where $z = 0$,\n"
            r"i.e. $x = -\theta_0/\theta_1$" " \u2014 and it is the"
            "\nSAME for all three",
            xy=(1.5, 0.5), xytext=(2.6, 0.13), fontsize=8.0, color=C["amber"],
            bbox=dict(boxstyle="round,pad=0.3", fc="white", ec=C["amber"], lw=0.9),
            arrowprops=dict(arrowstyle="->", color=C["amber"], lw=1.2))
bx.set_xlabel("$x$", fontsize=10); bx.set_ylabel(r"$\sigma(\theta_0 + \theta_1 x)$", fontsize=10)
bx.set_title(r"$\theta_1$ sets the STEEPNESS, $\theta_0$ sets the PLACE",
             fontsize=10.2, color=C["purple"], pad=10)
bx.legend(fontsize=8.0, loc="upper left"); bx.set_ylim(-0.12, 1.12); bx.grid(alpha=0.15)
fig.suptitle("the sigmoid squashes any real number into a probability \u2014 "
             "and 0.5 is where the decision flips",
             fontsize=9.8, color=C["ink"], y=0.985)
fig.tight_layout(rect=(0, 0, 1, 0.91))
save(fig, "sigmoid")
