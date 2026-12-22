exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
C = PALETTE
import sys, numpy as np
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from _data import make
Xc, yc, true = make()
n, d = Xc.shape
def enet(lam, r, iters=9000, lr=0.02):
    """r = 0 -> ridge, r = 1 -> lasso (the deck's mix ratio)."""
    w = np.zeros(d)
    for _ in range(iters):
        w = w - lr*((Xc.T@(Xc@w - yc))/n + (1-r)*lam*w)
        w = np.sign(w)*np.maximum(np.abs(w) - lr*r*lam, 0)
    return w
RS = np.linspace(0, 1, 21)
LAM = 0.6
W = np.array([enet(LAM, r) for r in RS])
NZ = [(np.abs(w) > 1e-9).sum() for w in W]

fig, (ax, bx) = plt.subplots(1, 2, figsize=(11.2, 4.4))
COLS = [C["blue"], C["red"], C["green"], C["purple"]] + [C["muted"]]*4
for j in range(d):
    keep = true[j] != 0 or j == 3
    ax.plot(RS, W[:, j], color=COLS[j], lw=2.0 if keep else 1.1,
            alpha=1.0 if keep else 0.5,
            label=[r"$x_0$ (true)", r"$x_1$ (true)", r"$x_2$ (true)",
                   r"$x_3$ (near-copy of $x_0$)"][j] if j < 4 else None)
ax.axhline(0, color=C["ink"], lw=1.0)
ax.set_xlabel(r'mix ratio  $r$      ($r=0$ is RIDGE,   $r=1$ is LASSO)', fontsize=9.2)
ax.set_ylabel("fitted coefficient", fontsize=9.4)
ax.set_title(r"elastic net sweeps between the two   ($\lambda = 0.6$)",
             fontsize=10.2, color=C["ink"], pad=8)
ax.legend(fontsize=7.8, loc="lower left"); ax.grid(alpha=0.15)
axr = ax.twinx()
axr.step(RS, NZ, where="mid", color=C["amber"], lw=1.6, ls="--")
axr.set_ylabel("features still alive", color=C["amber"], fontsize=8.8)
axr.tick_params(axis="y", colors=C["amber"], labelsize=8)
axr.set_ylim(-0.4, d + 0.4)
# right panel: the correlated pair
pair = [(0, 3)]
labels, vals = [], []
for nm, r in (("unregularized", None), ("ridge  $r=0$", 0.0),
              ("50/50  $r=0.5$", 0.5), ("lasso  $r=1$", 1.0)):
    w = np.linalg.lstsq(Xc, yc, rcond=None)[0] if r is None else enet(LAM, r)
    labels.append(nm); vals.append((w[0], w[3]))
idx = np.arange(len(labels)); bwid = 0.34
bx.bar(idx - bwid/2, [v[0] for v in vals], bwid, color=C["blue"], label=r"$x_0$")
bx.bar(idx + bwid/2, [v[1] for v in vals], bwid, color=C["purple"],
       label=r"$x_3$  (93% the same column)")
for i, v in enumerate(vals):
    for k, off in ((0, -bwid/2), (1, bwid/2)):
        bx.text(i + off, v[k] + 0.06, f"{v[k]:.2f}", ha="center", fontsize=7.6,
                color=C["ink"])
bx.set_xticks(idx); bx.set_xticklabels(labels, fontsize=8.4)
bx.set_ylabel("fitted coefficient", fontsize=9.4)
bx.axhline(0, color=C["ink"], lw=0.9)
bx.set_title("two almost-identical features — who gets the weight?",
             fontsize=10.2, color=C["ink"], pad=8)
bx.legend(fontsize=8.0, loc="upper right"); bx.grid(alpha=0.14, axis="y")
bx.set_ylim(0, max(max(v) for v in vals)*1.30)
fig.suptitle('"Elastic net — prefer in highly correlated features": what that sentence '
             'is actually about', fontsize=9.8, color=C["ink"], y=0.985)
fig.tight_layout(rect=(0,0,1,0.93))
save(fig, "elastic")
for nm, v in zip(labels, vals):
    print(f"  {nm:18s} x0={v[0]:+.4f}  x3={v[1]:+.4f}   ratio {v[0]/v[1]:6.2f}")
print("  features alive by r:", dict(zip(np.round(RS,2)[::4], np.array(NZ)[::4])))
