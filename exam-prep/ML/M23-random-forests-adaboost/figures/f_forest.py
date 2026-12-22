exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
from math import comb
C = PALETTE

# measured, 25 paired repeats, 100 trees, 2400 rows (see lab/forest_experiment.txt)
A = {"d": 30, "k": 8,
     "p":    [30, 15, 8, 5, 3, 2, 1],
     "tree": [0.8050, 0.7937, 0.7678, 0.7362, 0.6962, 0.6627, 0.6123],
     "forest":[0.8940, 0.9032, 0.9030, 0.8943, 0.8794, 0.8641, 0.8353],
     "err":  [0.0000, 0.0033, 0.0045, 0.0061, 0.0080, 0.0102, 0.0128],
     "corr": [0.2905, 0.2310, 0.1826, 0.1425, 0.1059, 0.0747, 0.0429]}
B = {"d": 40, "k": 2,
     "p":    [40, 20, 10, 6, 3, 2, 1],
     "tree": [0.8753, 0.8627, 0.8270, 0.7814, 0.7012, 0.6590, 0.5997],
     "forest":[0.9243, 0.9250, 0.9178, 0.9117, 0.9045, 0.9025, 0.8848],
     "err":  [0.0000, 0.0024, 0.0047, 0.0064, 0.0090, 0.0093, 0.0141],
     "corr": [0.4255, 0.3669, 0.2688, 0.1863, 0.0847, 0.0522, 0.0238]}

def blind(d, k, p):
    return comb(d - k, p) / comb(d, p) if p <= d - k else 0.0

fig, axes = plt.subplots(1, 3, figsize=(12.8, 4.2))

# ---- panel 1 & 2: the trade-off, one per dataset ----
for ax, D, name in [(axes[0], A, "8 informative of 30"),
                    (axes[1], B, "2 informative of 40")]:
    xs = np.arange(len(D["p"]))
    ax.errorbar(xs, D["forest"], yerr=D["err"], fmt="o-", color=C["blue"],
                lw=2.6, ms=7.5, capsize=4, label="the FOREST", zorder=6)
    ax.plot(xs, D["tree"], "s--", color=C["red"], lw=2.0, ms=6,
            label="its average TREE")
    ax.axhline(D["forest"][0], color=C["muted"], lw=1.2, ls=":")
    ax.set_xticks(xs)
    ax.set_xticklabels([str(p) for p in D["p"]], fontsize=9)
    ax.set_xlabel("features offered at each split  ($p$)", fontsize=9.6)
    ax.set_ylim(0.56, 0.955)
    ax.set_ylabel("accuracy", fontsize=9.8)
    ax.set_title(name, fontsize=11.5, fontweight="bold", color=C["ink"])
    ax.grid(alpha=0.25)
    # correlation on its own scale, so the forest curve is not flattened
    ax2 = ax.twinx()
    ax2.plot(xs, D["corr"], "^:", color=C["amber"], lw=2.0, ms=6,
             label="tree correlation")
    ax2.set_ylim(0, 0.52)
    ax2.set_ylabel("tree correlation", fontsize=9.2, color=C["amber"])
    ax2.tick_params(axis="y", labelcolor=C["amber"], labelsize=8)
    h1, l1 = ax.get_legend_handles_labels()
    h2, l2 = ax2.get_legend_handles_labels()
    ax.legend(h1 + h2, l1 + l2, fontsize=8.2, loc="lower left", frameon=False)
    sq = int(np.sqrt(D["d"]))
    near = min(range(len(D["p"])), key=lambda i: abs(D["p"][i] - sq))
    ax.annotate("$p=\\sqrt{d}$", xy=(near, D["forest"][near]),
                xytext=(near + 0.15, D["forest"][near] - 0.105),
                fontsize=10, color=C["green"], fontweight="bold", ha="center",
                arrowprops=dict(arrowstyle="->", color=C["green"], lw=1.6))


# ---- panel 3: the blind-split probability that explains both ----
ax = axes[2]
for D, col, nm in [(A, C["blue"], "8 of 30"), (B, C["purple"], "2 of 40")]:
    ps = list(range(1, D["d"] + 1))
    ax.plot(ps, [blind(D["d"], D["k"], p) for p in ps], "-", color=col,
            lw=2.6, label="$k=%d$ informative of $d=%d$" % (D["k"], D["d"]))
    sq = int(np.sqrt(D["d"]))
    b = blind(D["d"], D["k"], sq)
    ax.plot([sq], [b], "o", ms=10, color=col, zorder=6,
            markeredgecolor="white", markeredgewidth=1.4)
    ax.annotate("$p=\\sqrt{d}=%d$:  %.0f%%" % (sq, 100 * b),
                xy=(sq, b), xytext=(sq + 5, b + (0.10 if D is B else -0.16)),
                fontsize=9.6, color=col, fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=col, lw=1.5))
ax.set_xlabel("features offered at each split  ($p$)", fontsize=9.6)
ax.set_ylabel("chance a split sees NO informative feature", fontsize=9.3)
ax.set_ylim(0, 1.02)
ax.set_xlim(0, 41)
ax.legend(fontsize=8.6, loc="upper right", frameon=False)
ax.set_title("$P(\\mathrm{blind}) = \\binom{d-k}{p} / \\binom{d}{p}$",
             fontsize=12, fontweight="bold", color=C["ink"])
ax.grid(alpha=0.25)

fig.subplots_adjust(wspace=0.46)
fig.text(0.5, -0.30,
         "Left and middle: as $p$ falls, the average tree gets steadily worse "
         "and the trees get steadily less correlated \u2014 both large, both\n"
         "monotone. The forest lives on the difference, and which way it goes "
         "depends on the data. With eight informative features the forest "
         "genuinely\nimproves ($p=8$ or $15$, $+0.009 \\pm 0.004$); with only "
         "two, subsampling only ever costs it. Right: why. The default "
         "$p=\\sqrt{d}$ leaves\n$18\\%$ of splits with no informative feature "
         "to choose from in the first case and $72\\%$ in the second \u2014 "
         "and that one number predicts the outcome.",
         ha="center", fontsize=9.4, color=C["muted"], linespacing=1.55)

save(fig, "forest")
