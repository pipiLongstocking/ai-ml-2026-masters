exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
C = PALETTE
import numpy as np
true = lambda x: 1.4 - 2.2*x + 2.4*x**2
SIG, D = 0.11, 9
xs = np.linspace(0, 1, 500)

def draw(rng, n):
    x = np.sort(rng.uniform(0, 1, n)); return x, true(x) + rng.normal(0, SIG, n)
def fitd(a, b, d):
    V = np.vander(a, d+1); w = np.linalg.lstsq(V, b, rcond=None)[0]
    return lambda x: np.vander(np.asarray(x), d+1) @ w

SIZES = (12, 40, 300)
# the honest statistic: test error AVERAGED over many independent training samples
g = np.random.default_rng(99)
AVG = {}
for n in SIZES:
    acc = []
    for _ in range(200):
        a, b = draw(g, n); xt, yt = draw(g, 600)
        acc.append(np.mean((fitd(a, b, D)(xt) - yt)**2))
    AVG[n] = float(np.median(acc))

fig, axes = plt.subplots(1, 3, figsize=(11.2, 3.9))
rng = np.random.default_rng(3)
for ax, n in zip(axes, SIZES):
    xd, yd = draw(rng, n)
    pr = fitd(xd, yd, D)
    col = C["red"] if n < 40 else (C["amber"] if n < 300 else C["green"])
    ax.plot(xs, true(xs), color=C["muted"], lw=1.7, ls="--")
    ax.plot(xs, pr(xs), color=col, lw=2.2)
    ax.plot(xd, yd, "o", ms=3.2 if n > 50 else 5.6, color=C["ink"], alpha=0.58, zorder=5)
    ax.set_ylim(0.15, 2.45); ax.set_xlim(-0.02, 1.02)
    ax.set_xticks([]); ax.set_yticks([])
    ax.set_title(f"{n} training points", fontsize=9.8, color=col, pad=7)
    ax.text(0.5, -0.07, f"typical test MSE  {AVG[n]:.4f}\n(median over 200 samples)",
            transform=ax.transAxes, ha="center", va="top", fontsize=8.2, color=col)
fig.suptitle("the SAME degree-9 model every time — only the amount of data changes",
             fontsize=9.8, color=C["ink"], y=0.99)
fig.text(0.5, 0.035, "the deck, way 1: \"size of training dataset needs to be large to "
                     "prevent overfitting when a higher-order model is used\"",
         ha="center", fontsize=8.6, color=C["muted"])
fig.tight_layout(rect=(0, 0.14, 1, 0.92))
save(fig, "trainsize")
print("  typical test MSE:", {k: round(v, 4) for k, v in AVG.items()})
