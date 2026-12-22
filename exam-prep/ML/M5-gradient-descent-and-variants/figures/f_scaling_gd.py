exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
C = PALETTE
import numpy as np
fig, axes = plt.subplots(1, 2, figsize=(11.0, 4.6))
for ax, (sx, sy), lab, note, col in (
    (axes[0], (1.0, 26.0), "UNSCALED features",
     "x₁ runs 0–1, x₂ runs 0–1000.\nthe bowl is a long narrow valley,\nand the step zig-zags across it.", C["red"]),
    (axes[1], (1.0, 1.0), "SCALED features",
     "both in roughly the same range.\nthe bowl is round, and the step\nheads almost straight for the bottom.", C["green"])):
    t0 = np.linspace(-2.6, 2.6, 300); t1 = np.linspace(-2.6, 2.6, 300)
    T0, T1 = np.meshgrid(t0, t1)
    J = sx*T0**2 + sy*T1**2
    ax.contour(T0, T1, J, levels=np.array([0.3, 1, 2.5, 5, 9, 15, 24, 36, 52, 72]),
               cmap="viridis", linewidths=1.0)
    p = np.array([2.3, 2.2]); path = [p.copy()]
    a = 0.9/max(sx, sy)
    for _ in range(46):
        g = np.array([2*sx*p[0], 2*sy*p[1]])
        p = p - a*g
        path.append(p.copy())
    path = np.array(path)
    ax.plot(path[:, 0], path[:, 1], "o-", ms=3.2, lw=1.2, color=col, zorder=5)
    ax.plot([0], [0], "*", ms=16, color=C["amber"], zorder=6)
    ax.set_title(lab, fontsize=10.0, color=col, pad=7)
    ax.set_xlabel("$\\theta_1$", fontsize=9.4); ax.set_ylabel("$\\theta_2$", fontsize=9.4)

    ax.set_xlim(-2.6, 2.6); ax.set_ylim(-2.6, 2.6)
    ax.set_aspect("equal")
fig.suptitle("why feature scaling matters for gradient descent and not for the closed form",
             fontsize=9.4, color=C["muted"], y=0.99)
fig.tight_layout(rect=(0, 0.20, 1, 0.94))
for xc, note, col in ((0.27, "x\u2081 runs 0\u20131, x\u2082 runs 0\u20131000.\nthe bowl is a long narrow valley,\nand the step zig-zags across it.", C["red"]),
                      (0.77, "both in roughly the same range.\nthe bowl is round, and the step\nheads almost straight for the bottom.", C["green"])):
    fig.text(xc, 0.155, note, ha="center", va="top", fontsize=8.6, color=col)
save(fig, "scaling_gd")
