exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
C = PALETTE
import numpy as np
X = np.array([2104.0, 1416.0, 1534.0, 852.0]) / 1000.0
Y = np.array([460.0, 232.0, 315.0, 178.0]) / 100.0
t0 = np.linspace(-2.6, 2.0, 220); t1 = np.linspace(0.3, 3.6, 220)
T0, T1 = np.meshgrid(t0, t1)
J = np.zeros_like(T0)
for x, y in zip(X, Y):
    J += (T0 + T1*x - y)**2
J /= (2*len(X))
fig, (ax, bx) = plt.subplots(1, 2, figsize=(11.0, 3.9),
                             gridspec_kw={"width_ratios": [1.25, 1.0]})
lv = np.percentile(J, [0.6, 2, 5, 11, 20, 33, 50, 68, 85, 97])
cs = ax.contour(T0, T1, J, levels=lv, cmap="viridis", linewidths=1.2)
ax.clabel(cs, inline=True, fontsize=6.2, fmt="%.2f")
j = np.unravel_index(np.argmin(J), J.shape)
ax.plot([T0[j]], [T1[j]], "*", ms=18, color=C["red"], zorder=6)
ax.annotate("the minimum\n$\\theta_0 = -0.43$, $\\theta_1 = 2.30$",
            xy=(T0[j], T1[j]), xytext=(T0[j]+1.45, T1[j]+1.02), fontsize=8.2,
            color=C["red"], ha="center",
            arrowprops=dict(arrowstyle="->", color=C["red"], lw=1.2))
ax.set_xlabel("$\\theta_0$  (intercept)", fontsize=9.2)
ax.set_ylabel("$\\theta_1$  (slope)", fontsize=9.2)
ax.set_title("$J(\\theta_0, \\theta_1)$ for the house data — contours of one bowl",
             fontsize=9.4, color=C["ink"], pad=7)

k = np.argmin(abs(t0 - T0[j]))
bx.plot(t1, J[:, k], color=C["blue"], lw=2.2)
bx.plot([T1[j]], [J[:, k].min()], "*", ms=16, color=C["red"], zorder=6)
bx.set_xlabel("$\\theta_1$  (with $\\theta_0$ held at its best value)", fontsize=9.0)
bx.set_ylabel("$J$", fontsize=9.2)
bx.set_title("one slice through it: a parabola", fontsize=9.4, color=C["ink"], pad=7)
bx.text(0.5, 0.80, "every slice of a convex bowl is convex — that is why\n"
                    "least squares has exactly one answer.",
        transform=bx.transAxes, ha="center", va="top", fontsize=8.2, color=C["muted"])
fig.tight_layout()
save(fig, "bowl")
