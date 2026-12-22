exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
C = PALETTE
import numpy as np
rng = np.random.default_rng(4)
n = 150
X = rng.uniform(0, 10, (n, 2))
y = ((X[:, 1] > 0.85*X[:, 0] + 1.0)).astype(int)
flip = rng.random(n) < 0.04
y = np.where(flip, 1-y, y)
fig, (ax, bx) = plt.subplots(1, 2, figsize=(11.2, 4.8))
def scat(a):
    a.plot(X[y == 0, 0], X[y == 0, 1], "o", ms=5, color=C["red"], alpha=0.8)
    a.plot(X[y == 1, 0], X[y == 1, 1], "s", ms=5, color=C["green"], alpha=0.8)
    a.set_xlim(0, 10); a.set_ylim(0, 10)
    a.set_xlabel("$x_1$", fontsize=10); a.grid(alpha=0.12)
gx, gy = np.meshgrid(np.linspace(0, 10, 300), np.linspace(0, 10, 300))
Z = (gy > 0.85*gx + 1.0).astype(float)
ax.contourf(gx, gy, Z, levels=[-0.5, 0.5, 1.5],
            colors=[C["red"], C["green"]], alpha=0.13)
ax.contour(gx, gy, Z, levels=[0.5], colors=[C["blue"]], linewidths=2.6)
scat(ax); ax.set_ylabel("$x_2$", fontsize=10)
ax.set_title("a LINEAR classifier (M8)\none slanted cut, anywhere it likes",
             fontsize=9.8, color=C["blue"], pad=10)
def grow(mask, depth, bounds, cuts, maxd=6):
    if depth >= maxd or mask.sum() < 6: return
    yy = y[mask]
    if yy.min() == yy.max(): return
    best = None
    def H(a):
        if len(a) == 0: return 0.0
        p = a.mean()
        return 0.0 if p in (0.0, 1.0) else -(p*np.log2(p) + (1-p)*np.log2(1-p))
    base = H(yy)
    for d in (0, 1):
        vals = np.unique(X[mask, d])
        for t in (vals[:-1] + vals[1:]) / 2:
            L = X[mask, d] <= t
            if L.sum() < 3 or (~L).sum() < 3: continue
            g = base - L.mean()*H(yy[L]) - (~L).mean()*H(yy[~L])
            if best is None or g > best[0]: best = (g, d, t)
    if best is None or best[0] <= 1e-9: return
    _, d, t = best
    cuts.append((d, t, bounds))
    lo, hi = bounds
    if d == 0:
        grow(mask & (X[:, 0] <= t), depth+1, ((lo[0], lo[1]), (t, hi[1])), cuts, maxd)
        grow(mask & (X[:, 0] > t), depth+1, ((t, lo[1]), (hi[0], hi[1])), cuts, maxd)
    else:
        grow(mask & (X[:, 1] <= t), depth+1, ((lo[0], lo[1]), (hi[0], t)), cuts, maxd)
        grow(mask & (X[:, 1] > t), depth+1, ((lo[0], t), (hi[0], hi[1])), cuts, maxd)
cuts = []
grow(np.ones(n, bool), 0, ((0.0, 0.0), (10.0, 10.0)), cuts)
scat(bx)
for d, t, (lo, hi) in cuts:
    if d == 0: bx.plot([t, t], [lo[1], hi[1]], color=C["amber"], lw=2.0)
    else: bx.plot([lo[0], hi[0]], [t, t], color=C["amber"], lw=2.0)
bx.set_title(f"a DECISION TREE\n{len(cuts)} axis-parallel cuts, each one a yes/no question",
             fontsize=9.8, color=C["amber"], pad=10)
bx.set_ylabel("$x_2$", fontsize=10)
fig.suptitle("a tree can only cut along the axes \u2014 so it approximates a slanted boundary "
             "with a staircase",
             fontsize=10.0, color=C["ink"], y=0.98)
fig.tight_layout(rect=(0, 0, 1, 0.90))
save(fig, "boundary")
print(f"  {len(cuts)} cuts to approximate one straight line")
