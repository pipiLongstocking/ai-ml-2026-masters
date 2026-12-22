exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
C = PALETTE
import numpy as np
rng = np.random.default_rng(4)
N = 200
Xd = rng.uniform(-1.6, 1.6, N)
Yd = 1.1 + 0.9*Xd + rng.normal(0, 0.55, N)

def grad(t0, t1, idx):
    xs, ys = Xd[idx], Yd[idx]
    e = t0 + t1*xs - ys
    return e.mean(), (e*xs).mean()

t0g = np.linspace(-0.6, 2.6, 240); t1g = np.linspace(-0.5, 2.3, 240)
T0, T1 = np.meshgrid(t0g, t1g)
J = np.zeros_like(T0)
for x, y in zip(Xd, Yd):
    J += (T0 + T1*x - y)**2
J /= (2*N)

fig, (ax, bx) = plt.subplots(1, 2, figsize=(11.0, 4.1),
                             gridspec_kw={"width_ratios": [1.05, 1.0]})
ax.contour(T0, T1, J, levels=np.percentile(J, [1, 3, 7, 14, 24, 38, 55, 75]),
           cmap="viridis", linewidths=0.9)
RUN = [("batch   (all 200 each step)", N, 0.55, C["green"], 60),
       ("mini-batch   (16 each step)", 16, 0.35, C["amber"], 90),
       ("stochastic   (1 each step)", 1, 0.09, C["red"], 220)]
curves = []
for lab, bs, lr, col, steps in RUN:
    t0, t1 = -0.35, 2.1
    path = [(t0, t1)]; hist = []
    for s in range(steps):
        idx = rng.choice(N, bs, replace=False) if bs < N else np.arange(N)
        g0, g1 = grad(t0, t1, idx)
        t0 -= lr*g0; t1 -= lr*g1
        path.append((t0, t1))
        e = t0 + t1*Xd - Yd
        hist.append((e**2).mean()/2)
    p = np.array(path)
    ax.plot(p[:, 0], p[:, 1], "-", lw=1.3, color=col, alpha=0.9, label=lab)
    curves.append((lab, hist, col))
j = np.unravel_index(np.argmin(J), J.shape)
ax.plot([T0[j]], [T1[j]], "*", ms=17, color=C["ink"], zorder=7)
ax.set_xlabel("$\\theta_0$", fontsize=9.4); ax.set_ylabel("$\\theta_1$", fontsize=9.4)
ax.set_title("the path each variant takes to the same minimum",
             fontsize=9.4, color=C["ink"], pad=7)
ax.legend(fontsize=7.6, loc="lower right", framealpha=0.95)

for lab, hist, col in curves:
    frac = np.linspace(0, 1, len(hist))
    bx.plot(frac, hist, color=col, lw=1.6, label=lab.split("  ")[0])
bx.set_xlabel("progress through the run (normalised)", fontsize=8.8)
bx.set_ylabel("cost $J$", fontsize=9.2)
bx.set_title("effect on convergence: batch is smooth, SGD is noisy",
             fontsize=9.4, color=C["ink"], pad=7)
bx.legend(fontsize=8.0)
bx.text(0.97, 0.80, "SGD never settles exactly — it\nrattles around the minimum,\n"
                    "because each step is driven by\none example, not the average.",
        transform=bx.transAxes, ha="right", va="top", fontsize=7.8, color=C["muted"])
fig.tight_layout()
save(fig, "variants")
