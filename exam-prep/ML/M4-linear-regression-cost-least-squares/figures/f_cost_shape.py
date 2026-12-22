exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
C = PALETTE
import numpy as np
X = np.array([9.8, 9.12, 9.5, 10.0]); Y = np.array([10.48, 1.75, 6.95, 2.51])
fig, (ax, bx) = plt.subplots(1, 2, figsize=(11.0, 3.9))

ax.scatter(X, Y, s=62, color=C["ink"], zorder=5, edgecolor="white", linewidth=0.9)
xs = np.linspace(8.9, 10.3, 50)
for w, col, ls in ((0.05, C["blue"], "-"), (0.25, C["green"], "-"), (0.75, C["purple"], "-")):
    ax.plot(xs, 1 + w*xs, color=col, lw=1.8, ls=ls,
            label=f"$1 + {w}\\,x$   SAE {np.abs(1+w*X-Y).sum():.2f}")
    for x, y in zip(X, Y):
        ax.plot([x, x], [y, 1 + w*x], color=col, lw=0.7, alpha=0.30)
ax.plot(xs, 1 + 0.46383*xs, color=C["red"], lw=2.2, ls="--",
        label="$1 + 0.464\\,x$   the least-squares best")
ax.set_xlabel("mileage (kmpl)", fontsize=9)
ax.set_ylabel("car price (cr)", fontsize=9)
ax.set_title("the deck's three candidate lines, and the best one",
             fontsize=9.6, color=C["ink"], pad=7)
ax.legend(fontsize=7.0, loc="upper left", framealpha=0.92)
ax.set_ylim(0, 11.6)

W = np.linspace(-0.1, 1.1, 400)
SAE = np.array([np.abs(1 + w*X - Y).sum() for w in W])
SSE = np.array([((1 + w*X - Y)**2).sum() for w in W])
bx.plot(W, SAE, color=C["amber"], lw=2.0, label="sum of ABSOLUTE errors")
bx2 = bx.twinx()
bx2.plot(W, SSE, color=C["red"], lw=2.0, label="sum of SQUARED errors")
bx2.set_ylabel("squared-error cost", fontsize=8.4, color=C["red"])
bx2.tick_params(labelsize=7.4, colors=C["red"])
for w, col in ((0.05, C["blue"]), (0.25, C["green"]), (0.75, C["purple"])):
    bx.plot([w], [np.abs(1 + w*X - Y).sum()], "o", ms=8, color=col,
            mec="white", mew=1.0, zorder=6)
bx.axvline(0.46383, color=C["red"], lw=1.2, ls="--")
bx.text(0.475, 13.0, "best slope\n0.464", fontsize=7.8, color=C["red"], va="top")
bx.set_xlabel("the weight on mileage", fontsize=9)
bx.set_ylabel("absolute-error cost", fontsize=8.4, color=C["amber"])
bx.tick_params(axis="y", labelsize=7.4, colors=C["amber"])
bx.set_title("cost against the parameter: a BOWL, with one bottom",
             fontsize=9.6, color=C["ink"], pad=7)
bx.legend(fontsize=7.2, loc="upper center")
fig.tight_layout()
save(fig, "cost_shape")
