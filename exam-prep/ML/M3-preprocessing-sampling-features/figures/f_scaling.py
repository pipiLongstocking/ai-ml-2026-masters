exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
C = PALETTE
import numpy as np
rng = np.random.default_rng(3)
inc = np.concatenate([rng.normal(38000, 9000, 420), rng.normal(84000, 22000, 80)])
inc = np.clip(inc, 12000, 98000)
age = rng.uniform(21, 64, 500)

fig, axes = plt.subplots(2, 3, figsize=(11.0, 4.9))
def hist(ax, v, col, title, xlab):
    ax.hist(v, bins=34, color=col, alpha=0.78, edgecolor="white", linewidth=0.3)
    ax.set_title(title, fontsize=8.8, color=C["ink"], pad=5)
    ax.set_xlabel(xlab, fontsize=7.8); ax.set_yticks([])

mm = lambda v: (v - v.min()) / (v.max() - v.min())
zs = lambda v: (v - v.mean()) / v.std()

hist(axes[0][0], age, C["blue"], "age  —  raw", "years")
hist(axes[0][1], mm(age), C["green"], "age  —  min-max to [0, 1]", "scaled")
hist(axes[0][2], zs(age), C["purple"], "age  —  z-score", "standard deviations")
axes[0][2].axvline(0, color=C["ink"], lw=1.0, ls="--")

hist(axes[1][0], inc, C["blue"], "income  —  raw (skewed)", "dollars")
hist(axes[1][1], mm(inc), C["red"], "income  —  min-max", "scaled")
hist(axes[1][2], zs(inc), C["purple"], "income  —  z-score", "standard deviations")
axes[1][2].axvline(0, color=C["ink"], lw=1.0, ls="--")

axes[0][1].text(0.5, 0.86, "uniform, bounded\n→ min-max is the right tool",
                transform=axes[0][1].transAxes, ha="center", va="top",
                fontsize=7.4, color=C["green"])
axes[1][1].text(0.62, 0.86, "the long tail squashes\nalmost everything into\nthe first fifth of [0,1]",
                transform=axes[1][1].transAxes, ha="center", va="top",
                fontsize=7.4, color=C["red"])
axes[1][2].text(0.60, 0.86, "unbounded, and far less\naffected by the tail",
                transform=axes[1][2].transAxes, ha="center", va="top",
                fontsize=7.4, color=C["purple"])
fig.suptitle("the same two scalers on a well-behaved column and on a skewed one",
             fontsize=9.2, color=C["muted"], y=0.995)
fig.tight_layout(rect=(0, 0, 1, 0.955))
save(fig, "scaling")
