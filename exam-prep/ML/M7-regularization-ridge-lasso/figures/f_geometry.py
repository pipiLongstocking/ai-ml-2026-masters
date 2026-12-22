exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
C = PALETTE
import numpy as np
wstar = np.array([1.90, 0.30])
A = np.array([[1.0, 0.30], [0.30, 1.0]])
def J(w1, w2):
    d1, d2 = w1 - wstar[0], w2 - wstar[1]
    return A[0,0]*d1*d1 + 2*A[0,1]*d1*d2 + A[1,1]*d2*d2

fig, axes = plt.subplots(1, 2, figsize=(11.0, 5.0))
g1 = np.linspace(-1.0, 3.0, 420); g2 = np.linspace(-1.6, 2.2, 420)
G1, G2 = np.meshgrid(g1, g2)
Z = J(G1, G2)
for ax, kind in zip(axes, ("L2  —  ridge", "L1  —  lasso")):
    ax.contour(G1, G2, Z, levels=np.array([0.08,0.3,0.7,1.3,2.1,3.2,4.6,6.4]),
               cmap="viridis", linewidths=1.0, alpha=0.85)
    t = np.linspace(0, 2*np.pi, 400)
    if kind.startswith("L2"):
        r = 0.86
        ax.fill(r*np.cos(t), r*np.sin(t), color=C["blue"], alpha=0.17, zorder=2)
        ax.plot(r*np.cos(t), r*np.sin(t), color=C["blue"], lw=2.2, zorder=3)
        best, bw = 1e18, None
        for th in np.linspace(0, 2*np.pi, 6000):
            w = np.array([r*np.cos(th), r*np.sin(th)]); v = J(w[0], w[1])
            if v < best: best, bw = v, w
        budget = r"$w_1^2 + w_2^2 \leq c$"
        note = ("A CIRCLE HAS NO CORNERS.  The contour meets it at a general\n"
                f"point, so both coefficients stay non-zero: $w = ({bw[0]:.2f},\\ {bw[1]:.2f})$.\n"
                "L2 shrinks everything towards zero and lands nothing on it.")
        col = C["blue"]
    else:
        r = 1.02
        ax.fill([r,0,-r,0], [0,r,0,-r], color=C["red"], alpha=0.17, zorder=2)
        ax.plot([r,0,-r,0,r], [0,r,0,-r,0], color=C["red"], lw=2.2, zorder=3)
        best, bw = 1e18, None
        for s in np.linspace(-1, 1, 6000):
            for sgn in (1, -1):
                w = np.array([s*r, sgn*(r - abs(s*r))]); v = J(w[0], w[1])
                if v < best: best, bw = v, w
        budget = r"$|w_1| + |w_2| \leq c$"
        note = ("A DIAMOND HAS CORNERS, AND THE CORNERS SIT ON THE AXES.\n"
                f"The contour meets one, so $w = ({bw[0]:.2f},\\ {bw[1]:.2f})$ — $w_2$ is EXACTLY zero.\n"
                "That is feature selection, and it is pure geometry.")
        col = C["red"]
    ax.plot(*wstar, "*", ms=19, color=C["amber"], zorder=7,
            label="unregularized minimum")
    ax.plot(bw[0], bw[1], "o", ms=11, color=col, zorder=8,
            label="the regularized answer")
    ax.axhline(0, color=C["ink"], lw=0.9); ax.axvline(0, color=C["ink"], lw=0.9)
    ax.set_xlabel("$w_1$", fontsize=10.5); ax.set_ylabel("$w_2$", fontsize=10.5)
    ax.set_title(kind + "      budget:  " + budget, fontsize=10.4, color=col, pad=9)
    ax.set_xlim(-1.0, 3.0); ax.set_ylim(-1.6, 2.2); ax.set_aspect("equal")
    ax.legend(fontsize=8.0, loc="lower right", framealpha=0.95)
    ax.text(0.5, -0.19, note, transform=ax.transAxes, ha="center", va="top",
            fontsize=8.2, color=col)
    print(f"  {kind}: w = ({bw[0]:+.4f}, {bw[1]:+.4f})")
fig.suptitle("why L1 produces exact zeros and L2 does not — it is the SHAPE of the "
             "budget, nothing more",
             fontsize=9.8, color=C["ink"], y=0.985)
fig.tight_layout(rect=(0, 0.13, 1, 0.94))
save(fig, "geometry")
