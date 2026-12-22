exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
C = PALETTE
import numpy as np
P = [(35, 80, 1.81), (25, 80, 1.22), (30, 100, 1.71)]
w0, w1, w2, a = 5.0, -0.03, -0.03, 0.02
pred = [w0 + w1*x1 + w2*x2 for x1, x2, _ in P]
err = [p - y for p, (_, _, y) in zip(pred, P)]
A = sum(err); B = sum(e*p[0] for e, p in zip(err, P)); Cc = sum(e*p[1] for e, p in zip(err, P))
k = a/3
new = [w0 - k*A, w1 - k*B, w2 - k*Cc]

fig, (ax, bx) = plt.subplots(1, 2, figsize=(11.0, 4.0),
                             gridspec_kw={"width_ratios": [1.15, 1.0]})
idx = np.arange(3)
ax.bar(idx - 0.19, [p[2] for p in P], 0.36, color=C["blue"], label="actual $y$")
ax.bar(idx + 0.19, pred, 0.36, color=C["amber"], label="predicted $\\hat y$")
for i, e in enumerate(err):
    ax.annotate(f"error\n{e:+.2f}", xy=(i + 0.19, pred[i]), xytext=(i + 0.19, max(pred[i], P[i][2]) + 0.42),
                ha="center", fontsize=8.4, color=C["red"],
                arrowprops=dict(arrowstyle="->", color=C["red"], lw=1.1))
ax.set_xticks(idx)
ax.set_xticklabels([f"patient {i+1}\nBMI {p[0]}, DP {p[1]}" for i, p in enumerate(P)], fontsize=8.0)
ax.set_ylabel("relative risk of CHD", fontsize=9.2)
ax.set_title("$\\hat y = 5 - 0.03\\,\\mathrm{BMI} - 0.03\\,\\mathrm{DP}$   —  "
             "the starting model, before any step", fontsize=9.2, color=C["ink"], pad=8)
ax.legend(fontsize=8.4, loc="upper left")
ax.set_ylim(0, 2.95)

bx.axis("off"); bx.set_xlim(0, 10); bx.set_ylim(0, 10)
rows = [("$w_0$", w0, A, new[0], "Sum A  $=\\sum e$", C["blue"]),
        ("$w_1$ (BMI)", w1, B, new[1], "Sum B  $=\\sum e\\,x_1$", C["green"]),
        ("$w_2$ (DP)", w2, Cc, new[2], "Sum C  $=\\sum e\\,x_2$", C["purple"])]
bx.text(5, 9.6, "$w' = w - \\dfrac{\\alpha}{n}\\,\\mathrm{Sum}$"
                "      with  $\\dfrac{\\alpha}{n} = \\dfrac{0.02}{3} = 0.006667$",
        ha="center", va="top", fontsize=11, color=C["ink"])
for i, (nm, old, s, nw, slab, col) in enumerate(rows):
    y = 7.2 - i*2.3
    bx.add_patch(FancyBboxPatch((0.2, y-1.0), 9.6, 1.8,
                                boxstyle="round,pad=0.04,rounding_size=0.12",
                                fc="none", ec=col, lw=1.5))
    bx.text(1.3, y + 0.42, nm, ha="center", fontsize=10.5, color=col, fontweight="bold")
    bx.text(1.3, y - 0.46, f"{old:+.2f}", ha="center", fontsize=9.2, color=C["muted"])
    bx.text(4.0, y + 0.42, slab, ha="center", fontsize=8.6, color=C["muted"])
    bx.text(4.0, y - 0.46, f"{s:+.2f}", ha="center", fontsize=10.0, color=C["ink"])
    arrow(bx, (5.6, y), (7.0, y), col, 1.5)
    bx.text(8.4, y + 0.42, f"{nw:+.4f}", ha="center", fontsize=11.5,
            color=col, fontweight="bold")
    bx.text(8.4, y - 0.46, "after one step", ha="center", fontsize=7.8, color=C["muted"])
bx.text(5, 0.25, "$w_1$ and $w_2$ FLIPPED SIGN — the model was over-penalising both inputs",
        ha="center", fontsize=8.8, color=C["red"])
fig.tight_layout()
save(fig, "chd")
