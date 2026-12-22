exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE

rng = np.random.default_rng(7)
xs = np.sort(rng.uniform(0, 10, 26))
truth = lambda t: 2.0 + 1.4 * np.sin(t * 0.9) + 0.16 * t
ys = truth(xs) + rng.normal(0, 0.42, xs.size)

def knn_reg(q, k):
    idx = np.argsort(np.abs(xs - q))[:k]
    return ys[idx].mean()

grid = np.linspace(0, 10, 700)
fig, axes = plt.subplots(1, 3, figsize=(8.2, 3.1), sharey=True)
for ax, k, col in zip(axes, (1, 3, 11),
                      (C["red"], C["green"], C["blue"])):
    ax.plot(grid, truth(grid), color=C["muted"], lw=1.1, ls=(0, (4, 3)),
            label="the truth", zorder=1)
    ax.scatter(xs, ys, s=18, c=C["muted"], alpha=0.75, zorder=2)
    ax.plot(grid, [knn_reg(g, k) for g in grid], color=col, lw=2.0, zorder=3)
    ax.set_title("k = %d" % k, fontsize=9.2, fontweight="bold", color=col)
    ax.grid(True, color=C["grid"], lw=0.5, alpha=0.5)
    ax.set_xlabel("x", fontsize=8.0)
axes[0].set_ylabel("y", fontsize=8.6)
axes[0].text(0.3, 5.6, "every wiggle\nis one point", fontsize=7.0,
             color=C["red"], linespacing=1.3)
axes[1].text(0.3, 5.6, "the shape\nsurvives", fontsize=7.0,
             color=C["green"], linespacing=1.3)
axes[2].text(0.3, 5.6, "flattened\ntowards the mean", fontsize=7.0,
             color=C["blue"], linespacing=1.3)
fig.text(0.5, -0.17,
         "kNN regression is a STEP function \u2014 it changes only when the set "
         "of k neighbours changes.\nSmall k chases the noise; large k flattens "
         "the signal; the useful values are in between.",
         ha="center", fontsize=8.0, color=C["ink"], linespacing=1.5)
save(fig, "kreg")
