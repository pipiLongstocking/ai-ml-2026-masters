exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE

fig, axes = plt.subplots(2, 3, figsize=(11.0, 5.8), sharey="row")
fig.subplots_adjust(hspace=0.42, top=0.84)
idx = np.arange(N)

for col in range(3):
    for row, (hist, name) in enumerate([(TRUE, "correct AdaBoost"),
                                        (DECK, "the deck's arithmetic")]):
        ax = axes[row][col]
        h = hist[col]
        cols = [C["red"] if j in h["wrong"] else C["blue"] for j in idx]
        ax.bar(idx, h["w_out"], 0.72, color=cols, alpha=0.92)
        ax.axhline(1.0 / N, color=C["muted"], lw=1.2, ls=":")
        ax.set_xticks(idx)
        ax.set_xticklabels(["%.1f" % x for x in X] if row == 1 else [],
                           fontsize=7.6)
        ax.set_ylim(0, 0.52)
        ax.grid(axis="y", alpha=0.22)
        m = h["mass_on_wrong"]
        exact = abs(m - 0.5) < 1e-9
        ax.set_title("round %d:  %s on the\nthree-or-four missed points"
                     % (col + 1, "exactly 0.500" if exact else "%.3f" % m),
                     fontsize=9.3, fontweight="bold",
                     color=C["green"] if exact else C["red"], linespacing=1.3)
        if col == 0:
            ax.set_ylabel(name + "\nweight after the round", fontsize=9.4)

fig.text(0.5, 0.975, "where the weight goes after each boosting round",
         ha="center", fontsize=13, fontweight="bold", color=C["ink"])
fig.text(0.5, -0.055,
         "Red bars are the points that round's classifier got wrong; blue are "
         "the ones it got right; the dotted line is the\nstarting weight of "
         "$1/10$. Top row: correct AdaBoost moves the distribution so the "
         "missed points carry EXACTLY half\nthe total weight \u2014 every "
         "round, by construction. Bottom row: the deck's extra $1/N$ makes "
         "$\\alpha$ about four times\ntoo large, and over 90% of the weight "
         "lands on the missed points. The next classifier then sees almost "
         "nothing else.",
         ha="center", fontsize=9.5, color=C["muted"], linespacing=1.55)

save(fig, "weights")
