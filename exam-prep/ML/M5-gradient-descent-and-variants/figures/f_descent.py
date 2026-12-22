exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
C = PALETTE
import numpy as np
fig, axes = plt.subplots(1, 2, figsize=(11.0, 3.9))
x = np.linspace(-3.2, 3.2, 400)
J = 0.5*x**2 + 0.6

for ax, p, lab, col in ((axes[0], 2.1, "POSITIVE derivative", C["red"]),
                        (axes[1], -2.1, "NEGATIVE derivative", C["blue"])):
    ax.plot(x, 0.5*x**2 + 0.6, color=C["ink"], lw=2.0)
    d = p                                  # dJ/dtheta = theta
    new = p - 0.45*d
    ax.plot([p], [0.5*p**2+0.6], "o", ms=9, color=col, zorder=6)
    ax.plot([new], [0.5*new**2+0.6], "o", ms=9, color=C["green"], zorder=6)
    t = np.linspace(p-1.1, p+1.1, 20)
    ax.plot(t, (0.5*p**2+0.6) + d*(t-p), color=col, lw=1.6, ls="--")
    ax.annotate("", xy=(new, 0.22), xytext=(p, 0.22),
                arrowprops=dict(arrowstyle="-|>", color=C["green"], lw=2.2,
                                mutation_scale=18))
    ax.text((p+new)/2, 0.56, "the step", ha="center", fontsize=8.4, color=C["green"])
    ax.text(p, 0.5*p**2+1.05, "old $\\theta_1$", ha="center", fontsize=8.6, color=col)
    ax.text(new, 0.5*new**2+1.05, "new $\\theta_1$", ha="center", fontsize=8.6, color=C["green"])
    ax.plot([0], [0.6], "*", ms=15, color=C["amber"], zorder=6)
    ax.set_title(lab + "   →   step " + ("LEFT" if p > 0 else "RIGHT"),
                 fontsize=9.8, color=col, pad=7)
    ax.set_xlabel("$\\theta_1$", fontsize=10)
    ax.set_ylabel("$J(\\theta_1)$", fontsize=9.4)
    ax.set_ylim(-0.45, 6.0); ax.set_xlim(-3.3, 3.3)
    ax.set_xticks([]); ax.set_yticks([])

fig.suptitle(r"$\theta_1 := \theta_1 - \alpha \, \frac{\partial J}{\partial \theta_1}$"
             "      —  subtracting the slope always moves you downhill, "
             "whichever side you start on",
             fontsize=10.2, color=C["ink"], y=1.01)
fig.tight_layout(rect=(0, 0, 1, 0.90))
save(fig, "descent")
