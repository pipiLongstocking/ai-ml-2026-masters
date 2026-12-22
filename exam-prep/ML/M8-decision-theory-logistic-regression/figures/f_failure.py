exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
C = PALETTE
import numpy as np
x = np.array([1., 1.5, 2., 2.5, 3.5, 4., 4.5, 5.]); y = np.array([0, 0, 0, 0, 1, 1, 1, 1.])
x2 = np.append(x, 16.0); y2 = np.append(y, 1.0)
def lsq(a, b):
    A = np.vstack([np.ones_like(a), a]).T
    return np.linalg.lstsq(A, b, rcond=None)[0]
def sig(z): return 1/(1 + np.exp(-z))
def logreg(a, b, iters=120000, lr=0.05):
    w = np.zeros(2); A = np.vstack([np.ones_like(a), a]).T
    for _ in range(iters):
        w = w - lr*(A.T @ (sig(A @ w) - b))/len(b)
    return w
fig, axes = plt.subplots(1, 2, figsize=(11.2, 4.5), sharey=True)
GRID = np.linspace(0, 17, 400)
for ax, (xx, yy, title) in zip(axes, [(x, y, "eight students"),
                                      (x2, y2, "the same, plus ONE more student with CGPA 16")]):
    wl = lsq(xx, yy); wg = logreg(xx, yy)
    tl = (0.5 - wl[0])/wl[1]; tg = -wg[0]/wg[1]
    ax.plot(GRID, wl[0] + wl[1]*GRID, color=C["red"], lw=2.0,
            label="least squares")
    ax.plot(GRID, sig(wg[0] + wg[1]*GRID), color=C["blue"], lw=2.0,
            label="logistic regression")
    ax.axhline(0.5, color=C["muted"], lw=1.1, ls=":")
    ax.axvline(tl, color=C["red"], lw=1.4, ls="--")
    ax.axvline(tg, color=C["blue"], lw=1.4, ls="--")
    pred = (wl[0] + wl[1]*xx > 0.5).astype(int)
    for a, b, p in zip(xx, yy, pred):
        wrong = p != b
        ax.plot(a, b, "o", ms=12 if wrong else 8,
                mfc=C["amber"] if wrong else (C["green"] if b else "white"),
                mec=C["red"] if wrong else C["ink"],
                mew=2.4 if wrong else 1.3, zorder=6)
        if wrong:
            ax.annotate("this genuine 'admitted' student\nis now predicted 0",
                        xy=(a, b), xytext=(6.2, 0.44), fontsize=8.2,
                        color=C["red"], ha="left",
                        bbox=dict(boxstyle="round,pad=0.3", fc="white",
                                  ec=C["red"], lw=1.0),
                        arrowprops=dict(arrowstyle="->", color=C["red"], lw=1.3))
    ax.set_title(title + f"\nleast-squares boundary at CGPA = {tl:.3f}"
                 f"   \u00b7   logistic at {tg:.3f}", fontsize=9.4, color=C["ink"], pad=9)
    ax.set_xlabel("CGPA", fontsize=9.4); ax.set_xlim(0, 17); ax.set_ylim(-0.35, 1.35)
    ax.grid(alpha=0.14)
    print(f"  {title}: lsq boundary {tl:.4f}, logistic {tg:.4f}, "
          f"lsq errors {int((pred!=yy).sum())}")
axes[0].set_ylabel("Job offered?", fontsize=9.4)
axes[0].legend(fontsize=8.4, loc="upper left")
axes[1].annotate("the new point", xy=(16, 1), xytext=(12.4, 1.22), fontsize=8.2,
                 color=C["ink"], arrowprops=dict(arrowstyle="->", color=C["ink"], lw=1.2))
fig.suptitle("the deck's \u201cfailure due to adding a new point\u201d, carried out \u2014 "
             "and why logistic regression does not care",
             fontsize=10.0, color=C["ink"], y=0.985)
fig.tight_layout(rect=(0, 0, 1, 0.90))
save(fig, "failure")
