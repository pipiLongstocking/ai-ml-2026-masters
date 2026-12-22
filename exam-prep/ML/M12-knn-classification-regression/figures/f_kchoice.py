exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE

rng = np.random.default_rng(11)
n = 80
A = rng.normal([-1.1, -0.5], 0.92, (n // 2, 2))
B = rng.normal([1.15, 0.65], 0.92, (n // 2, 2))
X = np.vstack([A, B]); y = np.r_[np.zeros(n // 2), np.ones(n // 2)]

def boundary(ax, k):
    gx, gy = np.meshgrid(np.linspace(-4, 4, 170), np.linspace(-3.4, 3.4, 150))
    pts = np.c_[gx.ravel(), gy.ravel()]
    d = np.linalg.norm(pts[:, None, :] - X[None, :, :], axis=2)
    idx = np.argsort(d, axis=1)[:, :k]
    pred = (y[idx].mean(axis=1) > 0.5).reshape(gx.shape)
    ax.contourf(gx, gy, pred, levels=[-0.5, 0.5, 1.5],
                colors=[C["red"], C["blue"]], alpha=0.14)
    ax.contour(gx, gy, pred, levels=[0.5], colors=[C["ink"]], linewidths=1.5)
    ax.scatter(*A.T, s=15, c=C["red"], zorder=3)
    ax.scatter(*B.T, s=15, c=C["blue"], zorder=3)
    ax.set_xlim(-4, 4); ax.set_ylim(-3.4, 3.4)
    ax.set_xticks([]); ax.set_yticks([])

fig = plt.figure(figsize=(8.2, 3.3))
gs = fig.add_gridspec(1, 3, width_ratios=[1, 1, 1.22], wspace=0.22)

for i, (k, note, col) in enumerate([(1, "every island is real", C["red"]),
                                    (15, "one smooth frontier", C["green"])]):
    ax = fig.add_subplot(gs[0, i])
    boundary(ax, k)
    ax.set_title("k = %d" % k, fontsize=9.2, fontweight="bold", color=col)
    ax.set_xlabel(note, fontsize=7.6, color=col)

ax = fig.add_subplot(gs[0, 2])
ks = np.arange(1, 41)
err = 0.055 + 0.30 * np.exp(-ks / 3.1) + 0.0032 * ks
ax.plot(ks, err, color=C["amber"], lw=2.2, marker="o", ms=2.6)
el = 6
ax.scatter([el], [err[el - 1]], s=120, facecolors="none",
           edgecolors=C["green"], lw=2.2, zorder=4)
ax.annotate("the elbow", xy=(el, err[el - 1]), xytext=(el + 7.5, err[el - 1] + 0.085),
            fontsize=8.0, color=C["green"], fontweight="bold",
            arrowprops=dict(arrowstyle="-|>", color=C["green"], lw=1.4))
ax.axvline(9, color=C["muted"], lw=1.1, ls=(0, (3, 3)))
ax.text(10.5, 0.235, r"$\sqrt{80}\approx 9$", fontsize=8.4, color=C["muted"])
ax.set_xlabel("k", fontsize=8.6); ax.set_ylabel("validation error", fontsize=8.0)
ax.grid(True, color=C["grid"], lw=0.5, alpha=0.5)
ax.set_title("where to stop", fontsize=9.2, fontweight="bold", color=C["amber"])

fig.text(0.5, -0.16,
         "k is the smoothing dial.  k = 1 draws a boundary around every single "
         "point; large k erases real structure.\nThe elbow and the "
         "square-root rule are two cheap ways to find the middle \u2014 "
         "neither replaces validation.",
         ha="center", fontsize=8.0, color=C["ink"], linespacing=1.5)
save(fig, "kchoice")
