import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_hdr.py")).read())
fig, axes = plt.subplots(1, 2, figsize=(7.8, 3.5))
B, G, R, A, P = PALETTE["blue"], PALETTE["green"], PALETTE["red"], PALETTE["amber"], PALETTE["purple"]
ax = axes[0]
r = np.linspace(0.01, 1, 300)
for pr, c, ls in [(0.9, G, "-"), (0.667, B, "--"), (0.4, R, ":")]:
    ax.plot(r, 2 * pr * r / (pr + r), color=c, lw=2.2, ls=ls, label=f"precision = {pr:.2f}")
ax.plot([0.8], [0.727], "o", ms=9, color=B, zorder=5)
ax.annotate("our spam filter\n$F_1 = 0.727$", xy=(0.8, 0.727), xytext=(0.30, 0.90),
            fontsize=8.4, color=B, fontweight="bold",
            arrowprops=dict(arrowstyle="-|>", color=B, lw=1.3))
ax.set_xlabel("recall"); ax.set_ylabel("$F_1$ score"); ax.set_ylim(0, 1.02)
ax.legend(fontsize=8, loc="lower right", frameon=False)
ax.set_title("$F_1$ punishes the weaker of the two", fontsize=10)
ax = axes[1]
betas = np.linspace(0.2, 3.0, 300)
pr, rc = 0.667, 0.800
f = (1 + betas**2) * pr * rc / (betas**2 * pr + rc)
ax.plot(betas, f, color=P, lw=2.4)
for b, lab, c in [(0.5, "$\\beta=0.5$\nprecision matters more", A), (1.0, "$\\beta=1$\nbalanced", B), (2.0, "$\\beta=2$\nrecall matters more", G)]:
    fv = (1 + b**2) * pr * rc / (b**2 * pr + rc)
    ax.plot([b], [fv], "o", ms=8, color=c, zorder=5)
    ax.annotate(lab, xy=(b, fv), xytext=(b, fv + (0.055 if b != 1.0 else -0.075)),
                ha="center", va="bottom" if b != 1.0 else "top", fontsize=7.6, color=c, fontweight="bold")
ax.axhline(pr, color=PALETTE["grid"], ls=":", lw=1.3)
ax.axhline(rc, color=PALETTE["grid"], ls=":", lw=1.3)
ax.text(2.95, pr - 0.012, "precision 0.667", ha="right", va="top", fontsize=7.4, color=PALETTE["muted"])
ax.text(2.95, rc + 0.012, "recall 0.800", ha="right", va="bottom", fontsize=7.4, color=PALETTE["muted"])
ax.set_xlabel(r"$\beta$"); ax.set_ylabel(r"$F_\beta$"); ax.set_ylim(0.6, 0.83)
ax.set_title(r"$\beta$ slides the score between the two", fontsize=10)
fig.suptitle("Reading the F-measure", fontsize=12, fontweight="bold", color=PALETTE["ink"], y=1.0)
save(fig, "f08_fscore.png")
