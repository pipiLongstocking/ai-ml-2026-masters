exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
C = PALETTE
rng = np.random.default_rng(7)
fig, axes = plt.subplots(1, 2, figsize=(11.4, 4.3))

ax = axes[0]
a = rng.normal([2.2, 2.4], 0.62, size=(26, 2))
b = rng.normal([4.3, 4.2], 0.62, size=(26, 2))
ax.scatter(a[:, 0], a[:, 1], s=34, c=C["blue"], marker="o", label="benign", zorder=3)
ax.scatter(b[:, 0], b[:, 1], s=40, c=C["red"], marker="^", label="malignant", zorder=3)
xs = np.linspace(0.6, 6.0, 50)
ax.plot(xs, 7.0 - xs, color=C["ink"], lw=2.1, ls="--", zorder=2, label="learnt boundary")
ax.set_xlabel("clump thickness"); ax.set_ylabel("uniformity of cell size")
ax.set_title("Classification — $y$ is a category", fontsize=12, color=C["ink"])
ax.legend(loc="lower right", fontsize=9, framealpha=.95)
ax.set_xlim(0.6, 6.0); ax.set_ylim(0.6, 6.0)

ax = axes[1]
x = rng.uniform(1, 9, 34)
y = 2.4 + 0.72 * x + rng.normal(0, 0.72, 34)
ax.scatter(x, y, s=34, c=C["green"], marker="o", zorder=3, label="cars sold")
xs = np.linspace(0.6, 9.6, 40)
ax.plot(xs, 2.4 + 0.72 * xs, color=C["ink"], lw=2.2, zorder=2, label="learnt line")
ax.set_xlabel("mileage (km / litre)"); ax.set_ylabel("price (lakh Rs.)")
ax.set_title("Regression — $y$ is a number", fontsize=12, color=C["ink"])
ax.legend(loc="upper left", fontsize=9, framealpha=.95)
ax.set_xlim(0.6, 9.6)
fig.tight_layout(); save(fig, "clf_vs_reg.png")
