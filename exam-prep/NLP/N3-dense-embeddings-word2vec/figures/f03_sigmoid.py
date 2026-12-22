import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_hdr.py")).read())
fig, axes = plt.subplots(1, 2, figsize=(7.9, 3.8))
B, G, R, A, P = PALETTE["blue"], PALETTE["green"], PALETTE["red"], PALETTE["amber"], PALETTE["purple"]
ax = axes[0]
x = np.linspace(-7, 7, 400)
s = 1/(1+np.exp(-x))
ax.plot(x, s, color=P, lw=2.8)
ax.axhline(0.5, color=PALETTE["grid"], lw=1, ls="--")
ax.axvline(0, color=PALETTE["grid"], lw=1, ls="--")
for xv, lab, col in [(0.508, "ned $\cdot$ stark\n= 0.508", G), (-3.0, "ned $\cdot$ zebra\nif it were negative", R)]:
    yv = 1/(1+np.exp(-xv))
    ax.plot([xv], [yv], "o", ms=8, color=col, zorder=5)
    ax.annotate(lab, (xv, yv), textcoords="offset points",
                xytext=(14, -6) if xv > 0 else (10, 10),
                fontsize=8.4, color=col, fontweight="bold", linespacing=1.35)
ax.set_xlabel(r"dot product  $\mathbf{c}\cdot\mathbf{w}$  (any real number)")
ax.set_ylabel(r"$P(+\mid w,c)$")
ax.set_ylim(-0.06, 1.12)
ax.set_title(r"The sigmoid squeezes $(-\infty,\infty)$ into $(0,1)$", fontsize=10)
ax.text(-6.6, 1.02, r"$\sigma(x)=\dfrac{1}{1+e^{-x}}$", fontsize=11, color=P, va="top")
ax = axes[1]; ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 10)
rows = [("stark", 0.508, 0.624, 1, G), ("pimples", 0.213, 0.553, 0, R),
        ("zebra", 0.136, 0.534, 0, R), ("idiot", -0.132, 0.467, 0, R)]
ax.text(5, 9.4, "One forward pass (the worked example)", ha="center",
        fontsize=10, fontweight="bold", color=PALETTE["ink"])
hdr = ["context", r"$\mathbf{c}\cdot\mathbf{w}$", r"$\sigma$", "label", "error"]
xsp = [1.2, 3.4, 5.1, 6.7, 8.5]
for h, xv in zip(hdr, xsp):
    ax.text(xv, 8.2, h, ha="center", fontsize=9, color=PALETTE["muted"], style="italic")
ax.plot([0.4, 9.6], [7.7, 7.7], color=PALETTE["grid"], lw=1.2)
for k, (n, d, sg, t, col) in enumerate(rows):
    y = 6.9 - k*1.35
    ax.text(xsp[0], y, n, ha="center", fontsize=9.5, color=col, fontweight="bold")
    ax.text(xsp[1], y, "%.3f" % d, ha="center", fontsize=9.5, color=PALETTE["ink"])
    ax.text(xsp[2], y, "%.3f" % sg, ha="center", fontsize=9.5, color=P, fontweight="bold")
    ax.text(xsp[3], y, str(t), ha="center", fontsize=9.5, color=col, fontweight="bold")
    e = sg - t
    ax.text(xsp[4], y, "%+.3f" % e, ha="center", fontsize=9.5,
            color=G if e < 0 else R, fontweight="bold")
ax.text(5, 0.9, "error = $\sigma-t$.  Negative: push the vectors TOGETHER.\nPositive: push them APART.",
        ha="center", fontsize=8.6, color=PALETTE["ink"], linespacing=1.5)
fig.suptitle("From a dot product to a probability, and then to an error",
             fontsize=12, fontweight="bold", color=PALETTE["ink"], y=1.03)
save(fig, "f03_sigmoid.png")
