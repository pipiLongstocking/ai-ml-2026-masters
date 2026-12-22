exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
C = PALETTE
import numpy as np
rng = np.random.default_rng(7)
A = rng.multivariate_normal([5.6, 6.4], [[0.42, 0.10], [0.10, 0.38]], 55)
B = rng.multivariate_normal([7.9, 7.6], [[0.40, -0.06], [-0.06, 0.42]], 55)
fig, axes = plt.subplots(1, 3, figsize=(11.6, 5.6))
CAPS = {}
def scatter(ax):
    ax.plot(A[:, 0], A[:, 1], "o", ms=4.5, color=C["red"], alpha=0.75, label="Job = 0")
    ax.plot(B[:, 0], B[:, 1], "s", ms=4.5, color=C["green"], alpha=0.75, label="Job = 1")
    ax.set_xlim(3.4, 10.2); ax.set_ylim(4.3, 9.6)
# 1. generative -- model each class's own distribution
ax = axes[0]
g1, g2 = np.meshgrid(np.linspace(3.4, 10.2, 150), np.linspace(4.3, 9.6, 150))
for M, S, col in ((A, C["red"], C["red"]), (B, C["green"], C["green"])):
    mu = M.mean(0); cov = np.cov(M.T); inv = np.linalg.inv(cov)
    d = np.stack([g1 - mu[0], g2 - mu[1]])
    Q = inv[0,0]*d[0]**2 + 2*inv[0,1]*d[0]*d[1] + inv[1,1]*d[1]**2
    ax.contour(g1, g2, Q, levels=[1.0, 3.5, 7.0], colors=[col], linewidths=1.4, alpha=0.9)
scatter(ax)
ax.set_ylabel("IQ", fontsize=9.2)
ax.set_xlabel("CGPA\n\nmodel $p(x \\mid C_k)$ for EACH class.\n"
              "you can SAMPLE from it \u2014 that is\nwhere the name comes from.\n\n"
              "Na\u00efve Bayes  \u00b7  Gaussian mixtures", fontsize=8.0, linespacing=1.5)
ax.set_title("GENERATIVE", fontsize=10.6, color=C["blue"], pad=8)
# 2. discriminative -- model the posterior directly
bx = axes[1]
X = np.vstack([A, B]); Y = np.r_[np.zeros(55), np.ones(55)]
def sig(z): return 1/(1+np.exp(-z))
D = np.hstack([np.ones((110, 1)), X]); w = np.zeros(3)
for _ in range(60000):
    w = w - 0.05*(D.T @ (sig(D @ w) - Y))/110
P = sig(w[0] + w[1]*g1 + w[2]*g2)
im = bx.contourf(g1, g2, P, levels=np.linspace(0, 1, 21), cmap="coolwarm", alpha=0.38)
bx.contour(g1, g2, P, levels=[0.5], colors=[C["ink"]], linewidths=2.2)
scatter(bx)
bx.set_xlabel("CGPA\n\nmodel $p(C_k \\mid x)$ DIRECTLY.\n"
              "a probability at every point, but no\nmodel of where the data came from.\n\n"
              "logistic regression  \u00b7  SVM  \u00b7  kNN", fontsize=8.0, linespacing=1.5)
bx.set_title("DISCRIMINATIVE", fontsize=10.6, color=C["green"], pad=8)
# 3. discriminant function -- straight to a label
cx = axes[2]
cut1, cut2 = 6.8, 7.0
cx.axvspan(3.4, cut1, color=C["red"], alpha=0.13)
cx.axvspan(cut1, 10.2, color=C["green"], alpha=0.13)
cx.axvline(cut1, color=C["ink"], lw=2.2)
scatter(cx)
cx.set_xlabel("CGPA\n\nmap straight to a LABEL.\n"
              "no probability at all \u2014 so you cannot\nask how sure it is.\n\n"
              "decision trees  \u00b7  $y = \\mathrm{sign}(w_0 + w^{\\mathsf{T}}x)$",
              fontsize=8.0, linespacing=1.5)
cx.set_title("DISCRIMINANT FUNCTION", fontsize=10.2, color=C["amber"], pad=8)
axes[0].legend(fontsize=7.8, loc="upper left")
fig.suptitle("the deck's three ways to build a classifier \u2014 they differ in HOW MUCH "
             "they model, and what you can ask of them afterwards",
             fontsize=9.8, color=C["ink"], y=0.98)
fig.tight_layout(rect=(0, 0, 1, 0.93))
save(fig, "types")
print(f"  logistic weights: {w.round(4)}")
