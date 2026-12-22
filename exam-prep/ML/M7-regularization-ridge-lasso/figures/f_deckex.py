exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
C = PALETTE
import numpy as np
P = [(35,80,1.81),(25,80,1.22),(30,100,1.71)]
lam, n = 5, 3
def run(alpha, kind, iters):
    w = np.array([5.0,-0.03,-0.03]); hist=[w.copy()]
    for _ in range(iters):
        s = np.zeros(3)
        for x1,x2,y in P:
            e = w[0]+w[1]*x1+w[2]*x2-y
            s += np.array([e, e*x1, e*x2])
        nw = np.empty(3); nw[0] = w[0] - alpha/n*s[0]
        for j in (1,2):
            base = w[j]*(1-alpha*lam) if kind=="ridge" else (
                   w[j]-alpha*lam*np.sign(w[j]) if kind=="lasso" else w[j])
            nw[j] = base - alpha/n*s[j]
        w = nw
        if not np.all(np.isfinite(w)) or np.abs(w).max() > 1e14: break
        hist.append(w.copy())
    return np.array(hist)
def cost(w):
    return sum((w[0]+w[1]*x1+w[2]*x2-y)**2 for x1,x2,y in P)/(2*n)

fig, (ax, bx) = plt.subplots(1, 2, figsize=(11.2, 4.4))
for kind, col, mk in (("plain",C["muted"],"o"),("ridge",C["blue"],"s"),("lasso",C["red"],"^")):
    h = run(0.02, kind, 6)
    J = [cost(w) for w in h]
    ax.semilogy(range(len(J)), J, marker=mk, color=col, lw=1.9, ms=6, label=kind)
ax.set_xlabel("gradient-descent iteration", fontsize=9.4)
ax.set_ylabel(r"cost  $J(\mathbf{w})$   (log scale)", fontsize=9.4)
ax.set_title(r"the deck's own setting:  $\alpha = 0.02$,  $\lambda = 5$", fontsize=10.2,
             color=C["red"], pad=8)
ax.legend(fontsize=8.4); ax.grid(alpha=0.16)
ax.text(0.03, 0.93, "the first iteration looks fine.\nthe second one DIVERGES — and it\n"
        "keeps going, to $6\\times10^{6}$ and past it.",
        transform=ax.transAxes, va="top", fontsize=8.4, color=C["red"],
        bbox=dict(boxstyle="round,pad=0.35", fc="white", ec=C["red"], lw=0.9))
for kind, col, mk in (("plain",C["muted"],"o"),("ridge",C["blue"],"s"),("lasso",C["red"],"^")):
    h = run(2e-4, kind, 400)
    J = [cost(w) for w in h]
    bx.semilogy(range(len(J)), J, color=col, lw=2.0, label=kind)
bx.set_xlabel("gradient-descent iteration", fontsize=9.4)
bx.set_ylabel(r"cost  $J(\mathbf{w})$   (log scale)", fontsize=9.4)
bx.set_title(r"the same problem at  $\alpha = 2\times10^{-4}$", fontsize=10.2,
             color=C["green"], pad=8)
bx.legend(fontsize=8.0, loc="lower right", framealpha=1.0); bx.grid(alpha=0.16)
bx.text(0.03, 0.96, "now it DESCENDS. plain and ridge settle; LASSO\n"
        "RATTLES, because the deck's L1 update subtracts a fixed\n"
        r"$\alpha\lambda$ and overshoots zero every step — the next"  "\n"
        "figure takes that apart.",
        transform=bx.transAxes, va="top", ha="left", fontsize=8.0, color=C["ink"],
        bbox=dict(boxstyle="round,pad=0.35", fc="white", ec=C["green"], lw=0.9))
fig.suptitle("the deck's exercise, carried out exactly as written — and then repaired",
             fontsize=9.8, color=C["ink"], y=0.985)
fig.tight_layout(rect=(0,0,1,0.93))
save(fig, "deckex")
for kind in ("plain","ridge","lasso"):
    h = run(2e-4, kind, 400)
    print(f"  {kind:6s} alpha=2e-4, 400 iters: w = {np.round(h[-1],5)}  J = {cost(h[-1]):.6f}")
