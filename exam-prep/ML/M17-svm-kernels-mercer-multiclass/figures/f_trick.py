exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE
import numpy as np
fig, axes = plt.subplots(1, 2, figsize=(11.4, 4.4),
                         gridspec_kw={"width_ratios":[1.08, 1]})
# -- left: the two routes ----------------------------------------------
ax = axes[0]; ax.set_xlim(0, 10); ax.set_ylim(0, 6.4); ax.axis("off")
rbox(ax, 0.3, 4.9, 2.5, 1.0, "$x,\\,z$\nin $\\mathbb{R}^d$", C["ink"], fs=10)
rbox(ax, 0.3, 0.5, 2.5, 1.0, "$x,\\,z$\nin $\\mathbb{R}^d$", C["ink"], fs=10)
rbox(ax, 3.9, 4.9, 2.9, 1.0, "$\\varphi(x),\\varphi(z)$\nhuge vectors", C["red"], fs=10)
rbox(ax, 7.6, 4.9, 2.1, 1.0, "$\\varphi(x)^{\\!\\top}\\!\\varphi(z)$", C["red"], fs=10)
rbox(ax, 5.8, 0.5, 3.9, 1.0, "$K(x,z)=(1+x^{\\top}z)^2$", C["green"], fs=10.5)
arrow(ax, (2.85, 5.4), (3.85, 5.4), C["red"])
arrow(ax, (6.85, 5.4), (7.55, 5.4), C["red"])
arrow(ax, (2.85, 1.0), (5.75, 1.0), C["green"])
ax.text(3.35, 6.15, "build the features, then multiply",
        color=C["red"], fontsize=9.6, fontweight="bold")
ax.text(3.05, 1.72, "skip the features entirely",
        color=C["green"], fontsize=9.6, fontweight="bold")
ax.annotate("", xy=(8.6, 4.75), xytext=(8.6, 1.65),
            arrowprops=dict(arrowstyle="<|-|>", color=C["muted"], lw=1.8,
                            linestyle="--"))
ax.text(8.85, 3.2, "same\nnumber", color=C["muted"], fontsize=9.6,
        fontweight="bold", va="center")
ax.text(0.3, 3.35, "Both routes end at the identical value. The top one\n"
                   "pays for every feature; the bottom one never builds\n"
                   "a single feature at all.",
        color=C["muted"], fontsize=9.4, linespacing=1.5)
ax.set_title("two routes to one number", fontsize=11.5, fontweight="bold")
# -- right: the cost ---------------------------------------------------
ax = axes[1]
ds = np.array([2, 5, 10, 20, 50, 100])
for p, col, mk in ((2, C["blue"], "o"), (3, C["amber"], "s"), (5, C["red"], "^")):
    ax.plot(ds, [explicit_dims(d, p) for d in ds], mk+"-", color=col,
            lw=2.1, ms=6.5, label="explicit, degree %d" % p)
ax.plot(ds, ds, "D--", color=C["green"], lw=2.4, ms=6.5,
        label="kernel, ANY degree")
ax.set_yscale("log")
ax.set_xlabel("input dimension $d$", fontsize=10)
ax.set_ylabel("numbers touched per point", fontsize=10)
ax.legend(fontsize=8.6, loc="upper left", framealpha=0.95)
ax.set_title("why it matters", fontsize=11.5, fontweight="bold")
ax.annotate("%s dims" % format(explicit_dims(100, 5), ","),
            xy=(100, explicit_dims(100, 5)), xytext=(33, 1.1e5),
            color=C["red"], fontsize=9.4, fontweight="bold",
            arrowprops=dict(arrowstyle="-|>", color=C["red"], lw=1.5))
ax.annotate("100", xy=(100, 100), xytext=(55, 3.2),
            color=C["green"], fontsize=9.4, fontweight="bold",
            arrowprops=dict(arrowstyle="-|>", color=C["green"], lw=1.5))
fig.text(0.5, -0.17,
  "A degree-5 polynomial on 100 features needs 96,560,646 explicit coordinates per point. The\n"
  "kernel computes the same inner product with 100 multiplications and one squaring. The green\n"
  "line is flat in the degree because the kernel never touches the feature space at all \u2014 that\n"
  "is the whole trick, and it is why the dual's $x_i^{\\top}x_j$ from the last unit mattered.",
  ha="center", fontsize=9.6, color=C["muted"], linespacing=1.6)
save(fig, "trick")
