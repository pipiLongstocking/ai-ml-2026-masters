exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
C = PALETTE
rng = np.random.default_rng(3)
t = np.linspace(0, 4*np.pi, 500)
a, b = np.sin(t), np.sin(2.7*t)
fig, axes = plt.subplots(2, 2, figsize=(11.4, 5.0))
P = [(a, "two sine waves — wave 1", C["blue"], None),
     (b, "wave 2 (higher frequency)", C["green"], None),
     (a + b, "the two combined — still clean", C["ink"], None),
     (a + b + rng.normal(0, 0.55, t.size), "combined, plus random noise", C["red"], a + b)]
for ax, (y, title, col, ghost) in zip(axes.ravel(), P):
    if ghost is not None:
        ax.plot(t, ghost, color=C["muted"], lw=1.1, ls="--", alpha=.75, label="true signal")
        ax.legend(loc="upper right", fontsize=8, framealpha=.9)
    ax.plot(t, y, color=col, lw=1.5)
    ax.set_title(title, fontsize=10.5, color=C["ink"])
    ax.set_ylim(-3.2, 3.2); ax.set_xticks([])
    ax.tick_params(labelsize=8)
fig.suptitle("Noise modifies the original values: the magnitude and shape of the signal are distorted",
             fontsize=11, color=C["ink"], y=0.99)
fig.tight_layout(rect=(0, 0, 1, 0.955)); save(fig, "noise.png")
