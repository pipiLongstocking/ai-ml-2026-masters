exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
C = PALETTE
import numpy as np
M = np.array([9.8, 9.12, 9.5, 10.0]); Y = np.array([10.48, 1.75, 6.95, 2.51])
UX = np.array([7.5, 10.0]); UY = np.array([9.25, 6.5])
W = {1: [-26.3517, 3.3081],
     2: [-3146.9983, 657.4818, -34.2408],
     3: [96517.3095, -30641.7064, 3240.088, -114.1065]}
TR = {1: 45.06, 2: 12.32, 3: 0.00}
R2 = {1: 0.097, 2: 0.753, 3: 1.000}
TE = {1: 116, 2: 22863, 3: 658571}
COL = {1: C["blue"], 2: C["amber"], 3: C["red"]}

fig, axes = plt.subplots(1, 3, figsize=(11.2, 3.9))
xs = np.linspace(8.9, 10.15, 400)
for ax, d in zip(axes, (1, 2, 3)):
    w = W[d]
    ys = sum(w[j]*xs**j for j in range(d+1))
    ax.plot(xs, ys, color=COL[d], lw=2.1, zorder=4)
    ax.plot(M, Y, "o", ms=9, color=C["ink"], zorder=6, label="training (4 cars)")
    for x, y in zip(M, Y):
        p = sum(w[j]*x**j for j in range(d+1))
        ax.plot([x, x], [y, p], color=C["muted"], lw=1.0, ls=":", zorder=3)
    ax.set_title(f"degree {d}" + ("   (a line)" if d == 1 else
                 ("   (a parabola)" if d == 2 else "   (a cubic)")),
                 fontsize=10.2, color=COL[d], pad=7)
    ax.set_xlim(8.85, 10.2); ax.set_ylim(-1.5, 13.5)
    ax.set_xlabel("mileage (kmpl)", fontsize=8.8)
    if d == 1: ax.set_ylabel("price (cr)", fontsize=9.2)
    ax.text(0.5, 0.025,
            f"train SSE {TR[d]:.2f}   $R^2$ {R2[d]:.3f}\nunseen SSE {TE[d]:,}",
            transform=ax.transAxes, ha="center", va="bottom", fontsize=8.4,
            color=COL[d],
            bbox=dict(boxstyle="round,pad=0.3", fc="white", ec=COL[d], lw=0.9))
    ax.tick_params(labelsize=7.6)
fig.suptitle("the SAME four cars, fitted three ways — the fit gets better and "
             "better on the data it saw, and catastrophically worse on data it did not",
             fontsize=9.6, color=C["muted"], y=1.0)
fig.tight_layout(rect=(0, 0, 1, 0.92))
save(fig, "degrees")
