exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE
import numpy as np
fig, (ax, bx) = plt.subplots(1, 2, figsize=(11.6, 4.8),
                             gridspec_kw={"width_ratios": [1.2, 1]})
names = list(SPL.keys())
G = [gr(SPL[n]) for n in names]
xs = np.arange(len(names))
w = 0.26
ax.bar(xs - w, [g[0] for g in G], w, color=C["red"], alpha=0.85,
       edgecolor=C["red"], label="information gain")
ax.bar(xs, [g[1] for g in G], w, color=C["muted"], alpha=0.6,
       edgecolor=C["muted"], label="split information")
ax.bar(xs + w, [g[2] for g in G], w, color=C["green"], alpha=0.9,
       edgecolor=C["green"], label="GAIN RATIO")
for k, (g, si, r) in enumerate(G):
    for dx, v, col in [(-w, g, C["red"]), (0, si, C["muted"]), (w, r, C["green"])]:
        ax.text(k + dx, v + 0.07, f"{v:.3f}", ha="center", fontsize=7.8, color=col)
ax.set_xticks(xs)
ax.set_xticklabels([f"{n}\n({len(SPL[n])} branches)" for n in names], fontsize=8.6)
ax.set_ylim(0, 5.2); ax.grid(alpha=0.14, axis="y")
ax.legend(fontsize=8.0, loc="upper left")
ax.set_title("gain says Customer ID. gain ratio says Car Type.",
             fontsize=10.2, color=C["ink"], pad=10)
ax.annotate("perfect gain \u2014 20 pure\nbranches of one row each",
            (2 - w, 1.0), textcoords="offset points", xytext=(-30, 54),
            fontsize=7.6, color=C["red"], ha="center",
            arrowprops=dict(arrowstyle="->", color=C["red"], lw=1.1))
ax.annotate("but a huge split information\n$\\log_2 20 = 4.32$ divides it down",
            (2, 4.32), textcoords="offset points", xytext=(-6, 22),
            fontsize=7.6, color=C["muted"], ha="center",
            arrowprops=dict(arrowstyle="->", color=C["muted"], lw=1.1))
ax.annotate("the winner", (1 + w, G[1][2]), textcoords="offset points",
            xytext=(58, 60), fontsize=8.8, color=C["green"], ha="center",
            fontweight="bold",
            arrowprops=dict(arrowstyle="->", color=C["green"], lw=1.3))
k = np.arange(2, 21)
bx.plot(k, np.log2(k), color=C["purple"], lw=2.6)
bx.fill_between(k, np.log2(k), color=C["purple"], alpha=0.12)
for kk in (2, 3, 20):
    bx.plot(kk, np.log2(kk), "o", ms=8, color=C["purple"])
    bx.text(kk, np.log2(kk) + 0.17, f"{np.log2(kk):.3f}", ha="center",
            fontsize=8.2, color=C["purple"], fontweight="bold")
bx.set_xlabel("branches the attribute creates", fontsize=9.4)
bx.set_ylabel("split information, at best $\\log_2 k$", fontsize=9.4)
bx.set_ylim(0, 5.5); bx.grid(alpha=0.14)
bx.set_title("the penalty grows with the branch count",
             fontsize=10.2, color=C["purple"], pad=10)
bx.text(11, 1.05, "split information is just the entropy of the\n"
                  "SPLIT ITSELF \u2014 how evenly it scatters the rows,\n"
                  "with no reference to the class labels at all",
        ha="center", fontsize=8.0, color=C["ink"],
        bbox=dict(boxstyle="round,pad=0.4", fc=C["fill"], ec=C["grid"], lw=1.0))
fig.tight_layout()
save(fig, "gainratio")
for n, (g, si, r) in zip(names, G):
    print(f"  {n:13s} gain {g:.4f}  splitinfo {si:.4f}  ratio {r:.4f}")
