exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
C = PALETTE
import numpy as np
rng = np.random.default_rng(11)
neg = rng.beta(3.2, 5.6, 9000)          # mass low, no hard edge
pos = rng.beta(5.6, 3.2, 9000)          # mass high, mirror image
fig, (ax, bx) = plt.subplots(1, 2, figsize=(11.4, 4.6))
grid = np.linspace(0, 1, 300)
def dens(a):
    h, e = np.histogram(a, bins=44, range=(0, 1), density=True)
    cx = (e[:-1] + e[1:]) / 2
    return np.interp(grid, cx, h)
dn, dp = dens(neg), dens(pos)
ax.fill_between(grid, dn, color=C["blue"], alpha=0.30, label="actually negative")
ax.fill_between(grid, dp, color=C["green"], alpha=0.30, label="actually positive")
ax.plot(grid, dn, color=C["blue"], lw=1.8); ax.plot(grid, dp, color=C["green"], lw=1.8)
THR = [(0.32, C["red"], "SCREENING\nlow FN"), (0.50, C["muted"], "default\n0.5"),
       (0.70, C["amber"], "SPAM\nlow FP")]
for t, col, lab in THR:
    ax.axvline(t, color=col, lw=2.2, ls="-" if col != C["muted"] else "--")
    ax.text(t, max(dn.max(), dp.max())*1.12, lab, ha="center", fontsize=7.8,
            color=col, fontweight="bold")
ax.set_xlabel("the model's score", fontsize=9.4)
ax.set_ylabel("how many examples", fontsize=9.4)
ax.set_ylim(-0.75, max(dn.max(), dp.max())*1.30)
ax.set_title("one model, one set of scores \u2014 three different classifiers",
             fontsize=9.8, color=C["ink"], pad=10)
ax.legend(fontsize=8, loc="lower center", ncol=2, framealpha=0.95); ax.grid(alpha=0.13)
MODELS = [("Model 1", 0.41, 0.03, C["blue"]), ("Model 2", 0.05, 0.25, C["amber"])]
w = 0.34
for i, (nm, fpr, fnr, col) in enumerate(MODELS):
    bx.bar([0 + i*w - w/2, 1 + i*w - w/2], [fpr, fnr], width=w, color=col,
           alpha=0.85, label=nm, edgecolor=col)
    for j, v in enumerate([fpr, fnr]):
        bx.text(j + i*w - w/2, v + 0.012, f"{v:.0%}", ha="center",
                fontsize=9, color=col, fontweight="bold")
bx.set_xticks([w/2, 1 + w/2])
bx.set_xticklabels(["false POSITIVE rate\n(you flagged a clean one)",
                    "false NEGATIVE rate\n(you missed a real one)"], fontsize=8.4)
bx.set_ylim(0, 0.52); bx.grid(alpha=0.14, axis="y")
bx.legend(fontsize=8.4)
bx.set_title("the deck's two models \u2014 neither is better", fontsize=9.8,
             color=C["ink"], pad=10)
bx.text(0.5, 0.455,
        "disease screening wants the LOW FN column  \u2192  Model 1\n"
        "spam filtering wants the LOW FP column  \u2192  Model 2",
        ha="center", fontsize=8.4, color=C["ink"],
        bbox=dict(boxstyle="round,pad=0.4", fc=C["fill"], ec=C["grid"], lw=1.0))
fig.suptitle("the threshold is not part of the model \u2014 it is the decision stage, "
             "and it is yours to set",
             fontsize=10.0, color=C["ink"], y=0.98)
fig.tight_layout(rect=(0, 0, 1, 0.91))
save(fig, "tradeoff")
