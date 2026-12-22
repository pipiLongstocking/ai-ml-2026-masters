exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
C = PALETTE
import numpy as np
x = np.linspace(-1, 1, 400)
fig, axes = plt.subplots(2, 3, figsize=(11.2, 5.4),
                         gridspec_kw={"height_ratios": [1, 1], "hspace": 0.52})
FAM = [("polynomial", [lambda x, j=j: x**j for j in range(5)],
        r"$\phi_j(x) = x^j$", C["blue"],
        "the familiar one. each basis is a\nhigher power, so the fit is a polynomial."),
       ("Gaussian", [lambda x, m=m: np.exp(-((x-m)**2)/(2*0.22**2))
                     for m in np.linspace(-0.8, 0.8, 5)],
        r"$\phi_j(x) = \exp\!\left(-\frac{(x-\mu_j)^2}{2s^2}\right)$", C["green"],
        "each basis is a BUMP at its own place.\nthe fit is local — a point here cannot\nmove the curve over there."),
       ("sigmoid", [lambda x, m=m: 1/(1+np.exp(-(x-m)/0.12))
                    for m in np.linspace(-0.8, 0.8, 5)],
        r"$\phi_j(x) = \sigma\!\left(\frac{x-\mu_j}{s}\right)$", C["purple"],
        "each basis is a STEP. a sum of steps\nmakes a staircase that can approximate\nalmost any shape.")]
for k, (name, fs, formula, col, note) in enumerate(FAM):
    ax = axes[0][k]; bx = axes[1][k]
    for i, f in enumerate(fs):
        ax.plot(x, f(x), lw=1.7, alpha=0.45 + 0.11*i, color=col)
    ax.set_title(f"{name} basis functions", fontsize=9.8, color=col, pad=6)
    ax.set_xticks([]); ax.set_yticks([])
    ax.text(0.5, -0.09, formula, transform=ax.transAxes, ha="center", va="top",
            fontsize=10, color=C["ink"])
    # a fit built from them
    rng = np.random.default_rng(7)
    xd = np.linspace(-0.92, 0.92, 26)
    yd = np.sin(3.1*xd) + 0.35*xd + rng.normal(0, 0.11, xd.size)
    Phi = np.column_stack([f(xd) for f in fs])
    w = np.linalg.lstsq(Phi, yd, rcond=None)[0]
    Pg = np.column_stack([f(x) for f in fs])
    bx.plot(xd, yd, "o", ms=4.4, color=C["ink"], alpha=0.75)
    bx.plot(x, Pg @ w, color=col, lw=2.1)
    bx.set_title("the fit you get from 5 of them", fontsize=8.6, color=C["muted"], pad=5)
    bx.set_xticks([]); bx.set_yticks([])
    bx.text(0.5, -0.12, note, transform=bx.transAxes, ha="center", va="top",
            fontsize=7.8, color=C["muted"])
fig.suptitle("ALL THREE are linear models — the fit is a weighted SUM of fixed "
             "functions of $x$, so every tool from M4 and M5 still applies unchanged",
             fontsize=9.6, color=C["ink"], y=1.0)
fig.tight_layout(rect=(0, 0.08, 1, 0.93))
save(fig, "basis")
