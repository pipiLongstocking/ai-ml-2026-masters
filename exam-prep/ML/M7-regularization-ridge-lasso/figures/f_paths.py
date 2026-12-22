exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
C = PALETTE
import sys, numpy as np
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from _data import make, ridge, lasso
Xc, yc, true = make()
d = Xc.shape[1]
LAM = np.logspace(-2.4, 0.7, 46)
RW = np.array([ridge(Xc, yc, l) for l in LAM])
LW = np.array([lasso(Xc, yc, l) for l in LAM])
COLS = [C["blue"], C["red"], C["green"], C["purple"]] + [C["muted"]]*4

fig, (ax, bx) = plt.subplots(1, 2, figsize=(11.2, 4.3), sharey=True)
for A, W, name in ((ax, RW, "RIDGE  (L2)"), (bx, LW, "LASSO  (L1)")):
    for j in range(d):
        rel = true[j] != 0
        A.plot(LAM, W[:, j], color=COLS[j], lw=2.0 if rel or j == 3 else 1.2,
               alpha=1.0 if rel or j == 3 else 0.55,
               label=(f"$x_{j}$" if j < 4 else None))
    A.axhline(0, color=C["ink"], lw=1.1)
    A.set_xscale("log")
    A.set_xlabel(r"regularization strength  $\lambda$   (log scale)", fontsize=9.2)
    A.set_title(name, fontsize=10.6, color=C["ink"], pad=8)
    A.grid(alpha=0.14)
ax.set_ylabel("fitted coefficient", fontsize=9.4)
noise = [j for j in range(d) if true[j] == 0 and j != 3]
cleared = next((LAM[i] for i in range(len(LAM))
                if all(abs(LW[i, j]) < 1e-9 for j in noise)), None)
allz = next((LAM[i] for i in range(len(LAM))
             if int((np.abs(LW[i]) < 1e-9).sum()) == d), None)
for xv, lab, dy in ((cleared, "every IRRELEVANT feature\nis switched off by here", 0.80),
                    (allz, "and here even the real\nones are gone", 0.44)):
    bx.axvline(xv, color=C["amber"], lw=1.2, ls=":")
    bx.text(xv*1.15, bx.get_ylim()[1]*dy, lab, fontsize=7.6, color=C["amber"])
ax.text(0.03, 0.06, "every curve approaches zero\nand NONE of them arrives",
        transform=ax.transAxes, ha="left", fontsize=8.6, color=C["blue"],
        bbox=dict(boxstyle="round,pad=0.3", fc="white", ec=C["blue"], lw=0.9))
bx.text(0.5, 0.06, "coefficients switch OFF one at a time\n— this is feature selection",
        transform=bx.transAxes, ha="center", fontsize=8.6, color=C["red"],
        bbox=dict(boxstyle="round,pad=0.3", fc="white", ec=C["red"], lw=0.9))
h, l = ax.get_legend_handles_labels()
fig.legend(h, [r"$x_0$ (true, weight 2.6)", r"$x_1$ (true, $-1.9$)",
               r"$x_2$ (true, 1.3)", r"$x_3$ (a near-copy of $x_0$)"],
           loc="upper center", ncol=4, fontsize=8.0, frameon=False,
           bbox_to_anchor=(0.5, 0.075))
fig.suptitle("the regularization path: eight features, only three of which matter",
             fontsize=9.6, color=C["muted"], y=0.99)
fig.tight_layout(rect=(0, 0.12, 1, 0.94))
save(fig, "paths")
print(f"  all irrelevant features off by lambda={cleared:.1f}; everything off by lambda={allz:.1f}")
