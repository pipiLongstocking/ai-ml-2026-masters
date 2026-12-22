exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE

fig, ax = plt.subplots(1, 2, figsize=(10.2, 3.9))

# left: where the slide's two numbers sit
lab = ["P(Sports)", "P(Not Sports)"]
xs = np.arange(2)
ax[0].bar(xs-0.19, [SLIDE1_S*1e5, SLIDE1_N*1e5], 0.36, color=C["muted"],
          label="as the slide prints them")
ax[0].bar(xs+0.19, [P1_S*1e5, P1_N*1e5], 0.36, color=C["blue"],
          label="recomputed")
for i,(a,b) in enumerate([(SLIDE1_S,P1_S),(SLIDE1_N,P1_N)]):
    ax[0].annotate("%.3f" % (a*1e5), (i-0.19, a*1e5), ha="center",
                   xytext=(0,4), textcoords="offset points", fontsize=8.5, color=C["ink"])
    ax[0].annotate("%.3f" % (b*1e5), (i+0.19, b*1e5), ha="center",
                   xytext=(0,4), textcoords="offset points", fontsize=8.5, color=C["blue"])
ax[0].set_xticks(xs); ax[0].set_xticklabels(lab, fontsize=9.5)
ax[0].set_ylabel(r"unnormalised score ($\times 10^{-5}$)", fontsize=9.5)
ax[0].set_ylim(0, 4.05)
ax[0].legend(fontsize=8, frameon=False, loc="upper center", ncol=2,
             bbox_to_anchor=(0.5, 1.02), handlelength=1.2, columnspacing=1.2)
ax[0].set_title("Example 1, with Laplace smoothing", fontsize=11)
ax[0].set_xlabel("Sports wins either way -- but the slide's\n"
                 "Not-Sports figure makes it look 4x closer than it is",
                 fontsize=8.5, color=C["muted"], linespacing=1.5)

# right: smoothing is not neutral
a = [p[0] for p in ALPHA_CURVE]; p = [p[1] for p in ALPHA_CURVE]
ax[1].semilogx(a, p, "-o", color=C["blue"], lw=2.4, ms=7)
ax[1].axhline(PRI1["S"], color=C["red"], ls="--", lw=1.6)
ax[1].annotate("the prior, 3/5", (a[-1], PRI1["S"]), xytext=(-6, 7),
               textcoords="offset points", ha="right", fontsize=8.5, color=C["red"])
ax[1].axhline(0.5, color=C["muted"], ls=":", lw=1.2)
ax[1].annotate("undecided", (a[0], 0.5), xytext=(2, 5),
               textcoords="offset points", fontsize=8, color=C["muted"])
i1 = a.index(1.0)
ax[1].plot([1.0],[p[i1]], "o", ms=12, mfc="none", mec=C["green"], mew=2.2)
ax[1].annotate(r"$\alpha=1$: %.3f" % p[i1], (1.0, p[i1]), xytext=(9, 8),
               textcoords="offset points", fontsize=9, color=C["green"], fontweight="bold")
ax[1].set_ylim(0.45, 1.03)
ax[1].set_ylabel("P(Sports | 'a very close game')", fontsize=9.5)
ax[1].set_xlabel(r"smoothing strength $\alpha$" + "\n\n"
                 "More smoothing drags the answer toward the prior.\n"
                 r"$\alpha$ is a real choice, not a formality.",
                 fontsize=8.5, color=C["muted"], linespacing=1.5)
ax[1].set_title("what smoothing actually does", fontsize=11)
ax[1].grid(alpha=0.25, color=C["grid"])

for x in ax:
    for sp in x.spines.values(): sp.set_color(C["grid"])
fig.subplots_adjust(bottom=0.34, wspace=0.30)
save(fig, "smooth")
