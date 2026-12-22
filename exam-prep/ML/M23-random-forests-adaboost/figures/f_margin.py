exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE

fig, (a1, a2) = plt.subplots(2, 1, figsize=(9.6, 6.0),
                             gridspec_kw={"height_ratios": [1.25, 1]})

# ---- top: what each classifier says across the line, stacked ----
xs = np.linspace(0.02, 1.08, 1200)
bottom = np.zeros_like(xs)
cols = [C["blue"], C["amber"], C["purple"]]
for i, (k, lc, rc) in enumerate(RULES):
    v = np.array([ALPHA_TRUE[i] * (lc if x <= k else rc) for x in xs])
    a1.fill_between(xs, bottom, bottom + v, color=cols[i], alpha=0.55,
                    label="$\\alpha_%d C_%d(x)$   ($\\alpha=%.3f$)"
                          % (i + 1, i + 1, ALPHA_TRUE[i]))
    bottom = bottom + v
a1.plot(xs, bottom, "-", color=C["ink"], lw=2.6, label="the running total")
a1.axhline(0, color=C["ink"], lw=1.2, ls="--")
for x, y in zip(X, Y):
    a1.plot([x], [0], "o", ms=12, color=C["green"] if y == 1 else C["red"],
            zorder=6, markeredgecolor="white", markeredgewidth=1.2)
a1.axvline(XTEST, color=C["muted"], lw=1.8, ls=":")
a1.text(XTEST + 0.012, 1.42, "$x_{\\mathrm{test}} = 0.65$", fontsize=9.6,
        color=C["muted"])
a1.set_xlim(0.02, 1.08)
a1.set_ylim(-1.95, 1.95)
a1.set_ylabel("contribution to the vote", fontsize=10)
a1.legend(fontsize=8.4, loc="lower left", frameon=False, ncol=2)
a1.set_title("three weak stumps add up to the right answer everywhere",
             fontsize=12.5, fontweight="bold", color=C["ink"])
a1.grid(alpha=0.22)
a1.set_xticks(X)
a1.set_xticklabels([])

# ---- bottom: the margin at each training point, both conventions ----
w = 0.36
idx = np.arange(N)
mt = [margin(ALPHA_TRUE, x) * y for x, y in zip(X, Y)]
md = [margin(ALPHA_DECK, x) * y for x, y in zip(X, Y)]
a2.bar(idx - w / 2, mt, w, color=C["green"], label="correct AdaBoost")
a2.bar(idx + w / 2, md, w, color=C["red"], alpha=0.9, label="the deck's $\\alpha$")
a2.axhline(0, color=C["ink"], lw=1.4)
a2.set_xticks(idx)
a2.set_xticklabels(["%.1f" % x for x in X], fontsize=9)
a2.set_ylabel("margin  $y\\,F(x)$", fontsize=10)
a2.set_xlabel("x", fontsize=10)
a2.legend(fontsize=9, loc="upper center", frameon=False, ncol=2)
a2.set_title("every margin is positive under both \u2014 10/10, where the best "
             "single stump gets 7",
             fontsize=11.5, fontweight="bold", color=C["ink"])
a2.grid(axis="y", alpha=0.25)
a2.set_ylim(0, max(md) * 1.42)

fig.text(0.5, -0.055,
         "Top: each stump contributes $\\pm\\alpha_i$ on its own side of its "
         "split; the heavy line is their sum, whose SIGN is the\nprediction. "
         "Bottom: the margin $y F(x)$ is positive at all ten points under "
         "either set of $\\alpha$'s, so both reach 10/10.\nThe deck's inflated "
         "$\\alpha$'s make the margins about four times larger \u2014 which "
         "looks like more confidence and is not.",
         ha="center", fontsize=9.5, color=C["muted"], linespacing=1.55)

save(fig, "margin")
