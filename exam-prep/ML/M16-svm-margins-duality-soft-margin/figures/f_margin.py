exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
C = PALETTE
import numpy as np
from sklearn.svm import SVC
A = np.array([[1.0,1.2],[1.6,0.6],[0.7,2.1],[2.1,1.5],[1.2,3.0]])
B = np.array([[3.4,3.3],[4.1,2.6],[3.0,4.1],[4.3,3.8],[3.6,2.4]])
X = np.vstack([A,B]); Y = np.array([-1]*5+[1]*5)
m = SVC(kernel="linear", C=1e7).fit(X, Y)      # the REAL max-margin solution
w, b = m.coef_[0], m.intercept_[0]
fig, axes = plt.subplots(1, 2, figsize=(10.8, 4.6))
xs = np.linspace(-0.2, 5.2, 60)
def line(ww, bb, off):  return (off - bb - ww[0]*xs)/ww[1]
# a deliberately worse separating line, fitted to pass close to A[3]
wb = np.array([1.0, 1.0]); bb = -(wb @ A[3]) - 0.14
for ax, (ww, b0, ttl, ok) in zip(axes, [
        (wb, bb, "a boundary that separates", False),
        (w,  b,  "the MAXIMUM-margin boundary", True)]):
    if ok:
        ax.fill_between(xs, line(ww,b0,-1), line(ww,b0,1),
                        color=C["fill"], alpha=0.55, zorder=1)
        ax.plot(xs, line(ww,b0, 1), color=C["muted"], lw=1.2, ls="--", zorder=3)
        ax.plot(xs, line(ww,b0,-1), color=C["muted"], lw=1.2, ls="--", zorder=3)
    ax.plot(xs, line(ww,b0,0), color=C["ink"], lw=2.3, zorder=4)
    ax.scatter(A[:,0], A[:,1], s=80, c=C["blue"], edgecolor="white",
               lw=1.3, zorder=6, label="class $-1$")
    ax.scatter(B[:,0], B[:,1], s=80, c=C["red"], edgecolor="white",
               lw=1.3, marker="s", zorder=6, label="class $+1$")
    if ok:
        for p in X[m.support_]:
            ax.scatter(p[0], p[1], s=300, facecolor="none",
                       edgecolor=C["green"], lw=2.4, zorder=7)
        mid = np.array([2.15, 2.62])
        d = w/np.linalg.norm(w)/np.linalg.norm(w)
        ax.annotate("", xy=tuple(mid+d), xytext=tuple(mid-d),
                    arrowprops=dict(arrowstyle="<|-|>", color=C["green"], lw=2.2))
        ax.text(0.95, 4.50, "margin $=\\dfrac{2}{\\|w\\|}$", color=C["green"],
                fontsize=10.5, fontweight="bold", ha="center", va="center")
        ax.text(0.05, 0.30, "circled = the %d support vectors" % len(m.support_),
                color=C["green"], fontsize=9.6, fontweight="bold")
    else:
        ax.annotate("", xy=(2.14,1.44), xytext=(3.30,1.12),
                    arrowprops=dict(arrowstyle="-|>", color=C["red"], lw=1.9))
        ax.text(4.05, 0.68, "passes right next to\nthis blue point",
                color=C["red"], fontsize=9.8, fontweight="bold",
                ha="center", va="center")
    ax.set_xlim(-0.2, 5.2); ax.set_ylim(0.0, 5.0)
    ax.set_title(ttl, fontsize=11.5, fontweight="bold",
                 color=C["green"] if ok else C["muted"])
    ax.set_xticks([]); ax.set_yticks([])
axes[0].legend(loc="upper left", fontsize=9, framealpha=0.95)
fig.text(0.5, -0.19,
   "Infinitely many lines separate these ten points. The left one does, but it runs\n"
   "close to a blue point: a new blue point a little to the right lands on the wrong\n"
   "side. The right one sits as far from BOTH classes as it can. Its band is pinned\n"
   "by three points (circled) \u2014 the support vectors \u2014 and they alone fix the line.",
   ha="center", fontsize=9.7, color=C["muted"], linespacing=1.6)
save(fig, "margin")
print("margin: w=%s b=%.4f  margin=%.4f  SVs at %s"
      % (np.round(w,4), b, 2/np.linalg.norm(w),
         [tuple(np.round(p,2)) for p in X[m.support_]]))
