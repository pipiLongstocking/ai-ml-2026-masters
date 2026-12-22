exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE

fig, axes = plt.subplots(1, 3, figsize=(8.4, 2.9))

# --- 1: near vs far contrast
ax = axes[0]
rng = np.random.default_rng(7)
dims = [1, 2, 3, 5, 10, 20, 50, 100, 300]
ratio = []
for p in dims:
    pts = rng.random((1000, p))
    d = np.linalg.norm(pts - 0.5, axis=1)
    ratio.append((d.max() - d.min()) / d.min())
ax.plot(dims, ratio, color=C["red"], lw=2.2, marker="o", ms=3.4)
ax.set_xscale("log"); ax.set_yscale("log")
ax.set_xlabel("dimensions", fontsize=8.0)
ax.set_ylabel(r"$\frac{d_{far}-d_{near}}{d_{near}}$", fontsize=9.5)
ax.set_title("contrast collapses", fontsize=9.0, color=C["red"],
             fontweight="bold")
ax.grid(True, color=C["grid"], lw=0.5, alpha=0.5)
ax.tick_params(labelsize=7)
ax.axhline(1, color=C["muted"], lw=1.0, ls=(0, (3, 3)))
ax.text(55, 28, "on the dashed line the\nfarthest point is just\n"
        "2$\\times$ the nearest",
        fontsize=6.4, color=C["muted"], linespacing=1.35, ha="center")

# --- 2: where the volume lives
ax = axes[1]
dd = np.arange(1, 41)
ax.plot(dd, 0.8 ** dd, color=C["blue"], lw=2.2)
ax.fill_between(dd, 0.8 ** dd, 1, color=C["red"], alpha=0.16)
ax.fill_between(dd, 0, 0.8 ** dd, color=C["blue"], alpha=0.16)
ax.set_xlabel("dimensions", fontsize=8.0)
ax.set_ylabel("fraction of the volume", fontsize=8.0)
ax.set_title("there is no middle", fontsize=9.0, color=C["blue"],
             fontweight="bold")
ax.set_ylim(0, 1)
ax.text(14, 0.72, "the outer shell", fontsize=7.6, color=C["red"],
        fontweight="bold")
ax.text(1.5, 0.10, "the middle 80%", fontsize=7.6, color=C["blue"],
        fontweight="bold")
ax.annotate("at 20 dims,\n99% is shell", xy=(20, 0.0115), xytext=(22, 0.30),
            fontsize=6.8, color=C["ink"], linespacing=1.3,
            arrowprops=dict(arrowstyle="-|>", color=C["muted"], lw=1.1))
ax.grid(True, color=C["grid"], lw=0.5, alpha=0.5)
ax.tick_params(labelsize=7)

# --- 3: irrelevant attributes, measured
ax = axes[2]
JUNK = [0, 5, 20, 50, 100, 200]
MEAS = {4.0: [0.998, 0.998, 0.989, 0.972, 0.964, 0.920],
        2.0: [0.848, 0.877, 0.837, 0.772, 0.687, 0.643],
        1.0: [0.681, 0.621, 0.607, 0.575, 0.578, 0.533]}
for (sep, ys), col in zip(MEAS.items(), (C["green"], C["amber"], C["red"])):
    ax.plot(JUNK, ys, color=col, lw=2.0, marker="o", ms=3.2,
            label="%.0f$\\sigma$ apart" % sep)
ax.axhline(0.5, color=C["muted"], lw=1.0, ls=(0, (3, 3)))
ax.text(104, 0.515, "chance", fontsize=6.8, color=C["muted"])
ax.set_xlabel("irrelevant attributes added", fontsize=8.0)
ax.set_ylabel("1-NN accuracy", fontsize=8.0)
ax.set_title("noise drowns signal", fontsize=9.0, color=C["amber"],
             fontweight="bold")
ax.set_ylim(0.45, 1.03)
ax.legend(fontsize=6.6, frameon=False, loc="lower left")
ax.grid(True, color=C["grid"], lw=0.5, alpha=0.5)
ax.tick_params(labelsize=7)

fig.text(0.5, -0.34,
         "Three readings of the same problem. Left: by 100 dimensions the "
         "farthest of 1000 points is barely 40% further\naway than the "
         "nearest, so \u201cnearest neighbour\u201d stops meaning much. Centre: "
         "at 20 dimensions 99% of a cube's volume\nis in its outer shell. "
         "Right: measured \u2014 two well-separated classes buried in noise. "
         "A 4$\\sigma$ gap survives; a 1$\\sigma$ gap does not.",
         ha="center", fontsize=8.0, color=C["ink"], linespacing=1.55)
save(fig, "curse")
