exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
C = PALETTE
import numpy as np
true = lambda x: 1.4 - 2.2*x + 2.4*x**2          # the deck: the target IS quadratic
SIG, N = 0.10, 16

def draw(rng, n):
    x = np.sort(rng.uniform(0, 1, n)); return x, true(x) + rng.normal(0, SIG, n)

# one representative draw for the two pictures
rng = np.random.default_rng(11)
xd, yd = draw(rng, N)
xs = np.linspace(0, 1, 500)

def fitd(xd, yd, d):
    V = np.vander(xd, d+1); w = np.linalg.lstsq(V, yd, rcond=None)[0]
    return lambda x: np.vander(np.asarray(x), d+1) @ w

fig, axes = plt.subplots(1, 3, figsize=(11.2, 4.0))
for ax, (d, lab, col, note) in zip(axes[:2], [
        (1, "degree 1 — UNDERFIT", C["blue"],
         "misses the curve everywhere, and would\nmiss it the same way on fresh data.\nHIGH BIAS."),
        (12, "degree 12 — OVERFIT", C["red"],
         "passes near every point and writhes\nbetween them. a different sample would\ngive a different curve. HIGH VARIANCE.")]):
    pr = fitd(xd, yd, d)
    ax.plot(xs, true(xs), color=C["muted"], lw=1.8, ls="--", label="the true function")
    ax.plot(xs, pr(xs), color=col, lw=2.2, label=f"degree {d} fit")
    ax.plot(xd, yd, "o", ms=6, color=C["ink"], zorder=6, label="training points")
    ax.set_ylim(0.25, 2.3); ax.set_xlim(-0.02, 1.02)
    ax.set_title(lab, fontsize=9.8, color=col, pad=7)
    ax.legend(fontsize=7.4, loc="upper center", framealpha=0.95)
    ax.set_xticks([]); ax.set_yticks([])
    ax.text(0.5, -0.07, note, transform=ax.transAxes, ha="center", va="top",
            fontsize=8.0, color=col)

# the U-curve, AVERAGED over many independent draws so it is not one sample's noise
DEG = list(range(1, 13))
R = 300
tr = np.zeros(len(DEG)); te = np.zeros(len(DEG))
g = np.random.default_rng(2024)
for _ in range(R):
    a, b = draw(g, N); xt, yt = draw(g, 500)
    for k, d in enumerate(DEG):
        p = fitd(a, b, d)
        tr[k] += np.mean((p(a)-b)**2); te[k] += np.mean((p(xt)-yt)**2)
tr /= R; te /= R
bx = axes[2]
bx.plot(DEG, tr, "o-", ms=4.5, color=C["green"], lw=1.8, label="training error")
bx.plot(DEG, te, "o-", ms=4.5, color=C["red"], lw=1.8, label="test error")
best = DEG[int(np.argmin(te))]
bx.axvline(best, color=C["amber"], lw=1.4, ls=":")
bx.text(2.35, 0.9, f"minimum at\ndegree {best} \u2014 the\ntrue degree",
        fontsize=8.0, color=C["amber"], ha="left", va="center")
bx.axhline(SIG**2, color=C["muted"], lw=1.1, ls="--")
bx.set_yscale("log")
bx.set_xlabel("model complexity (polynomial degree)", fontsize=8.8)
bx.set_ylabel("mean squared error (log scale)", fontsize=8.8)
bx.set_title(f"averaged over {R} independent samples\n"
             "(dashed line: the irreducible noise floor)",
             fontsize=9.0, color=C["ink"], pad=7)
bx.legend(fontsize=7.8, loc="upper left", framealpha=0.95)
bx.tick_params(labelsize=7.4)
fig.suptitle("the deck's own setup: the underlying target function is quadratic",
             fontsize=9.4, color=C["muted"], y=1.0)
fig.tight_layout(rect=(0, 0.10, 1, 0.93))
save(fig, "complexity")
print(f"  U-curve minimum at degree {best}; test MSE by degree:",
      " ".join(f"{d}:{v:.4f}" for d, v in zip(DEG, te)))
