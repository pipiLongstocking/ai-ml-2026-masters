exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE
import numpy as np
fig, axes = plt.subplots(1, 3, figsize=(13.4, 3.9),
                         gridspec_kw={"width_ratios":[1, 1.15, 1.15]})
# ---- the pmf itself -------------------------------------------------
ax = axes[0]
ts = [0.2, 0.5, 0.8]
w = 0.26
for k, t in enumerate(ts):
    vals = [PMF[x](t) for x in (0,1,2,3)]
    ax.bar(np.arange(4)+(k-1)*w, vals, width=w,
           color=[C["blue"], C["amber"], C["green"]][k],
           label="$\\theta=%.1f$" % t)
ax.set_xticks(range(4)); ax.set_xticklabels(["0","1","2","3"])
ax.set_xlabel("$X$\n\nthe four bars always add to 1", fontsize=9.6, linespacing=1.5)
ax.set_ylabel("$P(X)$", fontsize=10)
ax.set_title("the PMF, for three $\\theta$", fontsize=11, fontweight="bold")
ax.legend(fontsize=8.4)
# ---- the log-likelihood ---------------------------------------------
ax = axes[1]
g = np.linspace(0.02, 0.98, 500)
v = np.array([LL_pmf(t) for t in g])
ax.plot(g, v, color=C["green"], lw=2.6)
b = argmax_pmf(20001)
ax.axvline(b, color=C["red"], lw=1.8, ls="--")
ax.plot(b, LL_pmf(b), "o", color=C["red"], ms=9, zorder=5)
ax.annotate("$\\hat\\theta = %.1f$" % b, xy=(b, LL_pmf(b)),
            xytext=(b+0.16, LL_pmf(b)-5), color=C["red"], fontsize=11,
            fontweight="bold",
            arrowprops=dict(arrowstyle="-|>", color=C["red"], lw=1.5))
ax.set_xlabel("$\\theta$", fontsize=10)
ax.set_ylabel("$LL(\\theta)$", fontsize=10)
ax.set_title("the log-likelihood", fontsize=11, fontweight="bold")
ax.set_ylim(LL_pmf(b)-26, LL_pmf(b)+2)
# ---- the gradient ----------------------------------------------------
ax = axes[2]
gg = np.linspace(0.06, 0.94, 400)
ax.plot(gg, [grad_pmf(t) for t in gg], color=C["amber"], lw=2.6)
ax.axhline(0, color=C["ink"], lw=1.5)
ax.axvline(0.5, color=C["red"], lw=1.8, ls="--")
ax.plot(0.5, 0, "o", color=C["red"], ms=9, zorder=5)
ax.set_xlabel("$\\theta$", fontsize=10)
ax.set_ylabel("$LL'(\\theta)$", fontsize=10)
ax.set_title("its derivative, and the root", fontsize=11, fontweight="bold")
ax.set_ylim(-45, 45)
ax.text(0.53, 22, "$\\dfrac{5-10\\theta}{(1-\\theta)\\theta}=0$\n$\\Rightarrow \\theta=0.5$",
        color=C["red"], fontsize=10, linespacing=1.6)
fig.text(0.5, -0.40,
  "The deck's discrete example, all three views. Ten observations, four outcomes whose\n"
  "probabilities all depend on one $\\theta$. The likelihood is a product of ten terms; taking logs\n"
  "turns it into a sum of ten, differentiating gives $-5/(1-\\theta) + 5/\\theta$, and setting that to\n"
  "zero gives $\\theta = 0.5$ exactly. The middle panel confirms it numerically: a 200,000-point\n"
  "grid search over $\\theta$ puts the maximum at 0.500000.",
  ha="center", fontsize=9.6, color=C["muted"], linespacing=1.6)
save(fig, "pmf")
