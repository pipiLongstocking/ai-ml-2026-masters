exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE

fig, (ax, bx) = plt.subplots(1, 2, figsize=(8.4, 3.2),
                             gridspec_kw=dict(width_ratios=[1.15, 1]))

# --- left: the kernel curve and where each training point lands
d = np.linspace(0, 6, 400)
ax.plot(d, np.exp(-d ** 2 / 2), color=C["green"], lw=2.4, zorder=3)
ax.axhline(0.01, color=C["muted"], lw=1.0, ls=(0, (3, 3)), zorder=2)
ax.text(2.55, 0.90, "the deck's table rounds $K$ to\n2 dp, so anything below\n0.01 is printed as 0",
        fontsize=7.0, color=C["muted"], linespacing=1.45)
seen = {}
for r in table():
    seen.setdefault(r["d"], 0)
    seen[r["d"]] += 1
# Only the first three distances get their own label -- everything from d=4
# out sits on the axis and the labels would simply pile up.
for dd, n in sorted(seen.items()):
    if dd > 6:
        continue
    k = K(dd)
    ax.scatter([dd], [k], s=52, c=C["amber"] if k >= 0.01 else C["muted"],
               zorder=5, edgecolors="#0b1020", linewidths=0.8)
    if dd <= 3:
        ax.annotate("d=%d%s\n%.4f"
                    % (dd, "  (\u00d7%d)" % n if n > 1 else "", k),
                    (dd, k), textcoords="offset points", xytext=(10, 4),
                    fontsize=7.2, color=C["ink"], linespacing=1.35)
ax.annotate("$d\\geq 4$: every weight\nbelow 0.0004",
            (4.9, 0.0), textcoords="offset points", xytext=(12, 52),
            fontsize=7.0, color=C["muted"], ha="center", linespacing=1.4,
            arrowprops=dict(arrowstyle="-|>", color=C["muted"], lw=0.9))
ax.set_xlabel("distance $d(x_q, x_i)$", fontsize=8.4)
ax.set_ylabel("$K(d) = e^{-d^2/2}$", fontsize=8.8)
ax.set_xlim(-0.2, 6.3); ax.set_ylim(-0.04, 1.08)
ax.grid(True, color=C["grid"], lw=0.5, alpha=0.5)
ax.tick_params(labelsize=7)
ax.set_title("the Gaussian kernel, $b=1$", fontsize=9.0, color=C["ink"])

# --- right: the twelve rows as a weight bar chart
rows = table()
order = sorted(range(len(rows)), key=lambda i: -rows[i]["k"])
names = ["size %d" % rows[i]["x"] for i in order]
ks = [rows[i]["k"] for i in order]
cols = [C["green"] if k >= 0.01 else C["grid"] for k in ks]
y = np.arange(len(ks))
bx.barh(y, ks, color=cols, edgecolor="#0b1020", linewidth=0.6, height=0.7)
bx.set_yticks(y); bx.set_yticklabels(names, fontsize=7)
bx.invert_yaxis()
for i, k in enumerate(ks):
    bx.text(k + 0.012, i, "%.4f" % k, va="center", fontsize=6.8,
            color=C["ink"] if k >= 0.01 else C["muted"])
bx.set_xlim(0, 0.78)
bx.set_xlabel("weight this row gets in the fit", fontsize=8.2)
bx.grid(True, axis="x", color=C["grid"], lw=0.5, alpha=0.5)
bx.tick_params(labelsize=7)
bx.set_title("five rows carry the whole fit", fontsize=9.0, color=C["ink"])

fig.text(0.5, -0.26,
         "The kernel turns distance into influence. At $b=1$ the row at "
         "distance 1 gets weight 0.6065, the rows at distance 2 get 0.1353, "
         "and\neverything past distance 4 is numerically irrelevant. Nobody "
         "chose \u201cfive neighbours\u201d \u2014 the kernel selected them, and they "
         "are exactly the 5-NN.",
         ha="center", fontsize=8.0, color=C["ink"], linespacing=1.6)
save(fig, "kernel")
