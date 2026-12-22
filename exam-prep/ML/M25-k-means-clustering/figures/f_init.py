exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE
import random, collections

P = hard_points()
px = np.array([p[0] for p in P]); py = np.array([p[1] for p in P])

def run3(init, iters=300):
    cen = [tuple(c) for c in init]
    for _ in range(iters):
        lbl = assign(P, cen)
        new = []
        for k in range(3):
            mem = [P[i] for i in range(len(P)) if lbl[i] == k]
            new.append(centroid(mem) if mem else cen[k])
        if all(abs(new[k][0]-cen[k][0]) < 1e-12 and abs(new[k][1]-cen[k][1]) < 1e-12
               for k in range(3)):
            break
        cen = new
    lbl = assign(P, cen)
    return lbl, cen, J(P, lbl, cen)

# reproduce exactly the two outcomes _d.py records: the best, and the most
# common failure.  Same generator and seed as the measurement.
rnd = random.Random(11)
found = {}
for t in range(HARD_TRIALS):
    idx = rnd.sample(range(len(P)), 3)
    l, c, j = run3([P[i] for i in idx])
    found.setdefault(round(j, 3), (l, c, j))
good = found[HARD_BEST_J]
bad  = found[HARD_FAIL_J]
assert sorted(collections.Counter(good[0]).values(), reverse=True) == HARD_BEST_SIZES
assert sorted(collections.Counter(bad[0]).values(), reverse=True) == HARD_FAIL_SIZES

fig, axes = plt.subplots(1, 3, figsize=(11.6, 3.9))
cols = [C["blue"], C["amber"], C["green"]]

for ax, (l, c, j), t in zip(
        axes[:2], [good, bad],
        ["a good start:  $J = %.1f$" % good[2],
         "a bad start:  $J = %.1f$" % bad[2]]):
    order = sorted(range(3), key=lambda k: c[k][0])
    for rank, k in enumerate(order):
        m = [i for i in range(len(P)) if l[i] == k]
        ax.plot(px[m], py[m], "o", ms=3.4, color=cols[rank], alpha=0.8)
        ax.plot(c[k][0], c[k][1], "X", ms=14, mew=2.0, color=cols[rank],
                mec="white", zorder=6)
        # stagger the count labels: two centroids can sit very close in x
        ty = 1.24 if rank % 2 == 0 else 1.02
        ax.text(c[k][0], ty, "%d pts" % len(m), ha="center", fontsize=8.6,
                color=cols[rank], fontweight="bold")
    ax.set_xlim(-1.9, 10.9); ax.set_ylim(-1.5, 1.52)
    ax.set_title(t, fontsize=10.6, fontweight="bold", color=C["ink"])
    ax.set_xlabel("x", fontsize=9.5)
    ax.grid(alpha=0.22)
axes[0].set_ylabel("y", fontsize=9.5)

a3 = axes[2]
names = ["random\nstart", "k-means++\n(one run)", "random,\nbest of 10"]
vals  = [HARD_BEST_SHARE, HARD_PP_SHARE, float(HARD_N10)]
colz  = [C["red"], C["green"], C["blue"]]
xs = np.arange(3)
a3.bar(xs, vals, 0.56, color=colz)
for x, v in zip(xs, vals):
    a3.text(x, v + 2.4, "%.1f%%" % v, ha="center", fontsize=10,
            fontweight="bold", color=C["ink"])
a3.set_xticks(xs); a3.set_xticklabels(names, fontsize=9)
a3.set_ylim(0, 116)
a3.set_ylabel("runs reaching the best $J$", fontsize=9.5)
a3.set_title("the standard defences work",
             fontsize=10.6, fontweight="bold", color=C["ink"])
a3.grid(axis="y", alpha=0.25)

fig.subplots_adjust(wspace=0.30, bottom=0.26)
fig.text(0.5, -0.26,
         "Three blobs of 60 points each, two of them close together \u2014 the "
         "trap slides 21\u201322 warn about. Left: a good run recovers all three, "
         "60 points\neach. Middle: the most common failure (%.0f%% of starts) "
         "swallows the near pair into ONE cluster of %d and spends its other two "
         "centroids\nsplitting the far blob in half \u2014 %.2f\u00d7 worse, and "
         "fully converged: $J$ cannot fall further from there. Right: of %d "
         "random starts only\n%.1f%% find the best answer, and there are %d "
         "distinct local optima. k-means++ reaches it %.1f%% of the time in a "
         "SINGLE run, and keeping\nthe best of ten random restarts found it "
         "every time. The lecture's own eight candidates cannot show any of "
         "this: all 28 possible starts\nthere converge to the same, globally "
         "optimal answer."
         % (HARD_FAIL_SHARE, HARD_FAIL_SIZES[0], HARD_FAIL_J / HARD_BEST_J,
            HARD_TRIALS, HARD_BEST_SHARE, HARD_OPTIMA, HARD_PP_SHARE),
         ha="center", fontsize=9.2, color=C["muted"], linespacing=1.55)

save(fig, "init")
