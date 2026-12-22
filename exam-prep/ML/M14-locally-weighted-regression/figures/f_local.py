exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE

fig, axes = plt.subplots(1, 3, figsize=(8.6, 2.9), sharey=True)
xs = np.array([d[0] for d in DATA], float)
ys = np.array([d[1] for d in DATA], float)
grid = np.linspace(0, 32, 300)

def wfit(xq, b):
    w = np.exp(-((xs - xq) ** 2) / (2 * b * b))
    W = np.diag(w)
    X = np.vstack([np.ones_like(xs), xs]).T
    A = X.T @ W @ X + 1e-9 * np.eye(2)
    return np.linalg.solve(A, X.T @ W @ ys)

for ax, (b, lab) in zip(axes, [(1.0, "$b=1$  very local"),
                               (4.0, "$b=4$  moderate"),
                               (40.0, r"$b=40$  effectively global")]):
    ax.scatter(xs, ys, s=34, c=C["muted"], zorder=3,
               edgecolors="#0b1020", linewidths=0.7)
    # the LWR curve: refit at every query point
    curve = [wfit(g, b) @ [1, g] for g in grid]
    ax.plot(grid, curve, color=C["green"], lw=2.2, zorder=4)
    # one local line, drawn at xq = 7
    c0, c1 = wfit(XQ, b)
    seg = np.linspace(XQ - 6, XQ + 6, 2)
    ax.plot(seg, c0 + c1 * seg, color=C["amber"], lw=1.6,
            ls=(0, (4, 3)), zorder=5)
    ax.axvline(XQ, color=C["blue"], lw=1.1, ls=(0, (2, 3)), zorder=2)
    ax.scatter([XQ], [c0 + c1 * XQ], s=70, marker="o", c=C["red"],
               zorder=6, edgecolors="#0b1020", linewidths=0.8)
    ax.set_title(lab, fontsize=8.8, color=C["ink"])
    ax.set_xlim(0, 32); ax.set_ylim(0, 12)
    ax.grid(True, color=C["grid"], lw=0.5, alpha=0.5)
    ax.tick_params(labelsize=7)
    ax.set_xlabel("size", fontsize=8)
axes[0].set_ylabel("price", fontsize=8)

fig.text(0.5, -0.40,
         "The same twelve points, three kernel widths. Green is the locally "
         "weighted fit \u2014 a fresh weighted regression\nat every query "
         "point. Amber is the single local line at $x_q=7$; the red dot is "
         "its prediction there.\nWiden $b$ and the local lines agree with "
         "each other more and more, until LWR becomes ordinary global "
         "regression.",
         ha="center", fontsize=8.0, color=C["ink"], linespacing=1.6)
save(fig, "local")
