exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
C = PALETTE
import numpy as np
from matplotlib.patches import Rectangle as R
X = np.array([2104.0, 1416.0, 1534.0, 852.0]); Y = np.array([460.0, 232.0, 315.0, 178.0])
w1 = 0.2296198; w0 = -42.7833
fig, ax = plt.subplots(figsize=(10.4, 4.3))
xs = np.linspace(700, 2250, 50)
ax.plot(xs, w0 + w1*xs, color=C["blue"], lw=2.1, zorder=3,
        label="$h(x) = -42.78 + 0.2296\\,x$")
ax.scatter(X, Y, s=78, color=C["ink"], zorder=6, edgecolor="white", linewidth=1.0)
for x, y in zip(X, Y):
    p = w0 + w1*x
    ax.plot([x, x], [y, p], color=C["red"], lw=1.6, zorder=4)
    # x-units per y-unit, so the patch LOOKS square on screen
    k = (2320 - 700) / (520 - 100)
    ax.add_patch(R((x, min(y, p)), abs(y - p)*k, abs(y - p),
                   fc=C["red"], ec=C["red"], alpha=0.15, lw=0.8, zorder=2))
    ax.annotate(f"{y-p:+.1f}", xy=(x, (y+p)/2), xytext=(x-14, (y+p)/2 + (34 if y < p else -34)),
                ha="right", va="center", fontsize=8.4, color=C["red"])
ax.set_xlabel("size in ft$^2$", fontsize=9.4)
ax.set_ylabel("price in $\\$$1000s", fontsize=9.4)
ax.set_title("the deck's own house data, fitted by least squares — the red squares "
             "are literally what gets minimised", fontsize=9.6, color=C["ink"], pad=8)
ax.legend(fontsize=8.6, loc="upper left")
ax.text(0.98, 0.06,
        "SSE $= 3585.8$    MSE $= 896.4$    RMSE $= 29.9$ (thousand dollars)",
        transform=ax.transAxes, ha="right", fontsize=8.8, color=C["muted"])
ax.set_xlim(700, 2320); ax.set_ylim(100, 520)
save(fig, "lsq")
