exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
C = PALETTE
import numpy as np
M = np.array([9.8, 9.12, 9.5, 10.0]); Y = np.array([10.48, 1.75, 6.95, 2.51])
yb = Y.mean()
t0, t1 = -26.3517, 3.3081
P = t0 + t1*M
fig, (ax, bx) = plt.subplots(1, 2, figsize=(11.0, 4.0))

ax.axhline(yb, color=C["muted"], lw=1.6, ls="--")
ax.text(10.07, yb+0.25, f"$\\bar y$ = {yb:.2f}", fontsize=8.8, color=C["muted"])
xs = np.linspace(8.95, 10.1, 50)
ax.plot(xs, t0+t1*xs, color=C["blue"], lw=2.0)
for x, y, p in zip(M, Y, P):
    ax.plot([x-0.012, x-0.012], [yb, y], color=C["purple"], lw=3.0, solid_capstyle="butt")
    ax.plot([x+0.012, x+0.012], [p, y], color=C["red"], lw=3.0, solid_capstyle="butt")
    ax.plot([x], [y], "o", ms=8, color=C["ink"], zorder=6)
ax.plot([], [], color=C["purple"], lw=3, label="$y_i - \\bar y$   (total)")
ax.plot([], [], color=C["red"], lw=3, label="$y_i - \\hat y_i$   (unexplained)")
ax.legend(fontsize=8.2, loc="upper left")
ax.set_xlabel("mileage (kmpl)", fontsize=9.2); ax.set_ylabel("price (cr)", fontsize=9.2)
ax.set_title("$R^2$ compares two sets of bars", fontsize=10.0, color=C["ink"], pad=8)
ax.set_xlim(8.95, 10.2)

bx.axis("off"); bx.set_xlim(0, 10); bx.set_ylim(0, 10)
SST = ((Y-yb)**2).sum(); SSE = ((Y-P)**2).sum()
bx.text(5, 9.6, r"$R^2 \; = \; 1 \; - \; \dfrac{SS_{res}}{SS_{tot}}$",
        ha="center", va="top", fontsize=16, color=C["ink"])
rows = [("$SS_{tot} = \\sum (y_i - \\bar y)^2$",
         f"{SST:.2f}", "how much the prices vary at all,\nabout their own mean", C["purple"]),
        ("$SS_{res} = \\sum (y_i - \\hat y_i)^2$",
         f"{SSE:.2f}", "how much variation the model\nFAILED to capture", C["red"]),
        ("$R^2$", f"{1-SSE/SST:.3f}",
         "the FRACTION of the variation\nthe model does explain", C["blue"])]
for i, (lab, val, note, col) in enumerate(rows):
    y = 7.2 - i*2.45
    bx.add_patch(FancyBboxPatch((0.25, y-1.05), 9.5, 1.95,
                                boxstyle="round,pad=0.04,rounding_size=0.12",
                                fc="none", ec=col, lw=1.5))
    bx.text(2.9, y+0.42, lab, ha="center", fontsize=11, color=col)
    bx.text(2.9, y-0.55, val, ha="center", fontsize=13, color=col, fontweight="bold")
    bx.text(6.9, y-0.05, note, ha="center", va="center", fontsize=8.4, color=C["muted"])
bx.text(5, 0.15, "on this line $R^2$ is only 0.10 — the model explains a tenth "
                 "of what there is to explain",
        ha="center", fontsize=8.6, color=C["red"])
fig.tight_layout()
save(fig, "rsq")
