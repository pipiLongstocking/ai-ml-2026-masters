exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE

fig, (a1, a2) = plt.subplots(1, 2, figsize=(10.4, 3.9))

# ---- left: the 1/e limit ----
ns = np.arange(2, 201)
a1.plot(ns, [left_out(n) for n in ns], "-", color=C["blue"], lw=2.4)
a1.axhline(1 / np.e, color=C["red"], lw=1.8, ls="--")
a1.text(200, 1 / np.e + 0.013, "$1/e = 0.3679$", ha="right",
        fontsize=10, color=C["red"], fontweight="bold")
for n in (10, 50, 200):
    a1.plot([n], [left_out(n)], "o", ms=7, color=C["amber"], zorder=5)
a1.annotate("n = 10:  %.3f" % left_out(10), xy=(10, left_out(10)),
            xytext=(46, 0.316), fontsize=9.4, color=C["amber"],
            arrowprops=dict(arrowstyle="->", color=C["amber"], lw=1.4))
a1.set_xlabel("training-set size $N$", fontsize=10)
a1.set_ylabel("P(a row misses a bag)", fontsize=10)
a1.set_ylim(0.23, 0.40)
a1.set_title("the deck\u2019s \u201c37% smaller\u201d, derived",
             fontsize=12, fontweight="bold", color=C["ink"])
a1.grid(alpha=0.25)

# ---- right: how many distinct rows a bag of 10 actually holds ----
d = list(range(2, 11))
pct = [0.001, 0.068, 1.730, 12.809, 34.363, 35.857, 13.463, 1.677, 0.033]
cols = [C["muted"]] * len(d)
cols[d.index(7)] = C["green"]
a2.bar(d, pct, 0.72, color=cols, alpha=0.92)
a2.axvline(6.5132, color=C["red"], lw=2.0, ls="--")
a2.annotate("mean 6.51", xy=(6.5132, 38.4), xytext=(3.55, 39.0),
            fontsize=9.6, color=C["red"], fontweight="bold",
            arrowprops=dict(arrowstyle="->", color=C["red"], lw=1.4))
for x, p in zip(d, pct):
    if p > 2:
        a2.text(x, p + 1.1, "%.0f%%" % p, ha="center", fontsize=9, color=C["ink"])
a2.set_xticks(d)
a2.set_xlabel("distinct original rows inside one bag of 10", fontsize=10)
a2.set_ylabel("% of bags", fontsize=10)
a2.set_ylim(0, 42)
a2.set_title("a bag is a blurred copy, not a subset",
             fontsize=12, fontweight="bold", color=C["ink"])
a2.grid(axis="y", alpha=0.25)

fig.text(0.5, -0.17,
         "A bootstrap sample is drawn WITH replacement, so some rows appear twice "
         "and others not at all. The chance a given row\nis missed settles at "
         "$1/e \\approx 36.8\\%$ \u2014 the deck\u2019s \u201cabout 37% smaller\u201d. "
         "With $N=10$, 99.97% of bags repeat at least one row,\nand a bag holds "
         "6.5 distinct rows on average. That loss is the price paid for the "
         "diversity that makes voting work.",
         ha="center", fontsize=9.6, color=C["muted"], linespacing=1.55)

save(fig, "boot")
