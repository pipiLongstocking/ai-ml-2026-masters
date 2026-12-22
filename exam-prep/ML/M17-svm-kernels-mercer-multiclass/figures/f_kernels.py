exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE
import numpy as np
from sklearn.svm import SVC
X, Y = rings(60, 3)
specs = [("linear", dict(kernel="linear")),
         ("poly, degree 2", dict(kernel="poly", degree=2, coef0=1)),
         ("rbf, $\\gamma=1$", dict(kernel="rbf", gamma=1)),
         ("rbf, $\\gamma=1000$", dict(kernel="rbf", gamma=1000))]
XT, YT = rings(800, 777)
fig, axes = plt.subplots(1, 4, figsize=(13.6, 3.8))
gx, gy = np.meshgrid(np.linspace(-3.6, 3.6, 240), np.linspace(-3.6, 3.6, 240))
G = np.c_[gx.ravel(), gy.ravel()]
for ax, (name, kw) in zip(axes, specs):
    m = SVC(C=1, **kw).fit(X, Y)
    Z = m.decision_function(G).reshape(gx.shape)
    ax.contourf(gx, gy, Z, levels=[-99, 0, 99],
                colors=[C["fill"], "#fdf1f2"], alpha=0.85, zorder=1)
    ax.contour(gx, gy, Z, levels=[0], colors=[C["ink"]], linewidths=2.2, zorder=3)
    ax.scatter(X[Y<0,0], X[Y<0,1], s=22, c=C["blue"], zorder=5,
               edgecolor="none", alpha=0.9)
    ax.scatter(X[Y>0,0], X[Y>0,1], s=22, c=C["red"], marker="s", zorder=5,
               edgecolor="none", alpha=0.9)
    te = m.score(XT, YT)
    ax.set_title("%s\ntest %.3f, %d SVs" % (name, te, len(m.support_)),
                 fontsize=10.5, fontweight="bold",
                 color=C["green"] if te > 0.95 else C["red"])
    ax.set_xlim(-3.6, 3.6); ax.set_ylim(-3.6, 3.6)
    ax.set_xticks([]); ax.set_yticks([])
fig.text(0.5, -0.20,
  "The same 120 points, four kernels, 1600 held-out points for the score. A line cannot do this\n"
  "at all. A degree-2 polynomial can, and the reason is worth saying out loud: $x_1^2+x_2^2$ is one\n"
  "of its features, and that quantity IS the radius the rings differ in. RBF works across a wide\n"
  "band of $\\gamma$ and then falls apart: at $\\gamma=1000$ every point is its own island, training\n"
  "accuracy is a perfect 1.000, and test accuracy is 0.522 \u2014 a coin flip.",
  ha="center", fontsize=9.6, color=C["muted"], linespacing=1.6)
save(fig, "kernels")
