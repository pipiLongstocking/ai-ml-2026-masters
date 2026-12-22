exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
C = PALETTE
import numpy as np
def sig(z): return 1/(1+np.exp(-z))
fig = plt.figure(figsize=(11.2, 7.6))
gs = fig.add_gridspec(2, 2, hspace=0.42, wspace=0.26)
# -- top left: the two branches of the cross-entropy cost
ax = fig.add_subplot(gs[0, 0])
p = np.linspace(1e-4, 1-1e-4, 800)
ax.plot(p, -np.log(p), color=C["green"], lw=2.4, label=r"$y = 1$:  $-\log h$")
ax.plot(p, -np.log(1-p), color=C["red"], lw=2.4, label=r"$y = 0$:  $-\log(1-h)$")
ax.plot(1, 0, "o", ms=8, color=C["green"]); ax.plot(0, 0, "o", ms=8, color=C["red"])
ax.set_ylim(0, 6); ax.set_xlim(0, 1)
ax.set_xlabel("$h_{\\boldsymbol{\\theta}}(x)$ \u2014 predicted P(Job = 1)", fontsize=9)
ax.set_ylabel("cost of this one example", fontsize=9)
ax.set_title("the two branches: confidently wrong costs you\nunboundedly more",
             fontsize=9.6, color=C["ink"], pad=8)
ax.legend(fontsize=8.2); ax.grid(alpha=0.15)
ax.annotate("cost 0 when the\nprediction is right", xy=(1, 0), xytext=(0.40, 1.45),
            fontsize=7.8, color=C["green"],
            arrowprops=dict(arrowstyle="->", color=C["green"], lw=1.1))
ax.annotate(r"$\to \infty$", xy=(0.012, 4.4), xytext=(0.13, 4.9),
            fontsize=9.4, color=C["green"],
            arrowprops=dict(arrowstyle="->", color=C["green"], lw=1.1))
# -- top right: cost as a function of a weight, squared vs cross-entropy
bx = fig.add_subplot(gs[0, 1])
xs = np.array([-2., -1.2, -0.4, 0.6, 1.4, 2.3]); ys = np.array([1., 0, 0, 1, 1, 0.])
W = np.linspace(-8, 8, 1200)
Jsq = np.array([np.mean((sig(w*xs) - ys)**2)/2 for w in W])
Jce = np.array([-np.mean(ys*np.log(np.clip(sig(w*xs), 1e-12, 1)) +
                         (1-ys)*np.log(np.clip(1-sig(w*xs), 1e-12, 1))) for w in W])
bx.plot(W, Jsq/Jsq.max(), color=C["red"], lw=2.3, label="squared error")
bx.plot(W, Jce/Jce.max(), color=C["blue"], lw=2.3, label="cross-entropy")
bx.set_xlabel(r"a single weight $\theta$", fontsize=9)
bx.set_ylabel("cost (each scaled to its own max)", fontsize=8.6)
bx.set_title("the deck's \u201cnon-convex\u201d vs \u201cconvex\u201d, measured",
             fontsize=9.6, color=C["ink"], pad=8)
bx.legend(fontsize=8.2); bx.grid(alpha=0.15)
d2sq = np.diff(Jsq, 2); d2ce = np.diff(Jce, 2)
nsq = int((d2sq < -1e-14).sum()); nce = int((d2ce < -1e-14).sum())
bx.text(0.03, 0.04, f"second difference negative at\n{nsq} of {len(d2sq)} points (squared)\n"
                    f"{nce} of {len(d2ce)} points (cross-entropy)",
        transform=bx.transAxes, fontsize=7.6, color=C["ink"],
        bbox=dict(boxstyle="round,pad=0.3", fc="white", ec=C["muted"], lw=0.8))
print(f"  squared error: {nsq} negative second differences -> non-convex")
print(f"  cross-entropy: {nce} negative second differences -> convex")
# -- bottom: the two cost surfaces in 2-D
for k, (f, nm, col) in enumerate([
        (lambda a, b: np.mean((sig(a + b*xs[:, None, None]) - ys[:, None, None])**2, axis=0)/2,
         "squared error  \u2014  bumpy", C["red"]),
        (lambda a, b: -np.mean(ys[:, None, None]*np.log(np.clip(sig(a + b*xs[:, None, None]), 1e-12, 1)) +
                               (1-ys[:, None, None])*np.log(np.clip(1-sig(a + b*xs[:, None, None]), 1e-12, 1)), axis=0),
         "cross-entropy  \u2014  one bowl", C["blue"])]):
    cx = fig.add_subplot(gs[1, k])
    A, B = np.meshgrid(np.linspace(-6, 6, 180), np.linspace(-6, 6, 180))
    Z = f(A, B)
    cs = cx.contourf(A, B, Z, levels=22, cmap="viridis", alpha=0.92)
    cx.contour(A, B, Z, levels=12, colors="white", linewidths=0.5, alpha=0.5)
    cx.set_xlabel(r"$\theta_0$", fontsize=9.4); cx.set_ylabel(r"$\theta_1$", fontsize=9.4)
    cx.set_title(nm, fontsize=9.8, color=col, pad=8)
fig.suptitle("why classification needs a different cost: squaring a sigmoid gives you a "
             "surface gradient descent can get stuck on",
             fontsize=10.0, color=C["ink"], y=0.985)
save(fig, "costs")
