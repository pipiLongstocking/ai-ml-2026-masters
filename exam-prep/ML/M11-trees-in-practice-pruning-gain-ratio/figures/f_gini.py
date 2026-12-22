exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE
import numpy as np
fig, (ax, bx) = plt.subplots(1, 2, figsize=(11.4, 4.6))
p = np.linspace(1e-9, 1-1e-9, 600)
He = -(p*np.log2(p) + (1-p)*np.log2(1-p))
Gi = 1 - p**2 - (1-p)**2
ax.plot(p, He, color=C["blue"], lw=2.6, label="entropy  (max 1.0)")
ax.plot(p, Gi, color=C["purple"], lw=2.6, label="Gini  (max 0.5)")
ax.plot(p, Gi*2, color=C["purple"], lw=1.4, ls="--", alpha=0.75,
        label="Gini \u00d7 2, for shape")
ax.fill_between(p, He, Gi*2, color=C["amber"], alpha=0.14)
ax.set_xlabel("$p$ \u2014 the fraction of one class", fontsize=9.6)
ax.set_ylabel("impurity", fontsize=9.6)
ax.set_ylim(0, 1.22); ax.grid(alpha=0.14); ax.legend(fontsize=8.0, loc="lower center")
ax.set_title("the same shape, a different scale", fontsize=10.2,
             color=C["ink"], pad=10)
ax.text(0.5, 1.13, "both are 0 when pure, both peak at 50/50,\n"
                   "and they almost always pick the same split",
        ha="center", fontsize=8.0, color=C["ink"])
P, N1, N2 = gini(3, 7), gini(0, 3), gini(3, 4)
W = 0.3*N1 + 0.7*N2
cells = [("parent\n3 Allow / 7 Reject", P, C["amber"], 0),
         ("HomeOwner = Yes\n0 / 3", N1, C["green"], 1),
         ("HomeOwner = No\n3 / 4", N2, C["red"], 2)]
for lab, v, col, k in cells:
    bx.bar(k, v, color=col, alpha=0.8, edgecolor=col, width=0.62)
    bx.text(k, v + 0.014, f"{v:.4f}", ha="center", fontsize=9.2,
            color=col, fontweight="bold")
    bx.text(k, -0.055, lab, ha="center", fontsize=7.8, color=C["ink"])
bx.axhline(P, color=C["amber"], lw=1.1, ls=":", alpha=0.7)
bx.plot([0.62, 2.38], [W, W], color=C["purple"], lw=2.4)
bx.text(1.5, W - 0.045, f"weighted children  0.3(0) + 0.7({N2:.3f}) = {W:.4f}",
        ha="center", fontsize=8.0, color=C["purple"], fontweight="bold")
bx.annotate("", xy=(2.62, W), xytext=(2.62, P),
            arrowprops=dict(arrowstyle="<->", color=C["ink"], lw=1.5))
bx.text(2.70, (W + P) / 2, f"gain\n{P-W:.4f}", fontsize=8.6,
        color=C["ink"], va="center", ha="left", fontweight="bold")
bx.set_ylim(-0.13, 0.60); bx.set_xlim(-0.6, 3.5)
bx.set_xticks([]); bx.grid(alpha=0.13, axis="y")
bx.set_ylabel("Gini index", fontsize=9.4)
bx.set_title("the deck's HomeOwner split, worked", fontsize=10.2,
             color=C["purple"], pad=10)
fig.tight_layout()
save(fig, "gini")
print(f"  parent {P:.4f}  N1 {N1:.4f}  N2 {N2:.4f}  weighted {W:.4f}  gain {P-W:.4f}")
