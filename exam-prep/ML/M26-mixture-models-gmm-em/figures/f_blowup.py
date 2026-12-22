exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE

fig, ax = plt.subplots(1, 2, figsize=(10.2, 4.1))

# left: the log-likelihood taking off
lls = [LL_IT1, LL_IT2]
ax[0].plot([1,2], lls, "-o", color=C["red"], lw=2.4, ms=8)
ax[0].plot([2,3], [LL_IT2, LL_IT2+14], ":", color=C["red"], lw=2.4)
ax[0].text(2.96, LL_IT2+14.6, r"$\rightarrow +\infty$", color=C["red"],
           fontsize=12, fontweight="bold", ha="right", va="bottom")
ax[0].axhline(0, color=C["muted"], lw=1, ls="--")
ax[0].text(1.05, 0.9, "zero", fontsize=8.5, color=C["muted"])
for x, v in zip([1,2], lls):
    ax[0].annotate("%.2f" % v, (x, v), textcoords="offset points",
                   xytext=(0, 11 if v < 0 else -17), ha="center",
                   fontsize=10, fontweight="bold", color=C["ink"])
ax[0].set_xticks([1,2,3]); ax[0].set_xlim(0.7, 3.35)
ax[0].set_ylim(-16, LL_IT2+19.5)
ax[0].set_ylabel("log-likelihood", fontsize=10)
ax[0].set_title("the lecture's own example", fontsize=11)
ax[0].set_xlabel("iteration\n\nIt is already POSITIVE at iteration 2. A density may\n"
                 "exceed 1, so this is legal -- and it is the warning.",
                 fontsize=9, color=C["muted"], linespacing=1.5)

# right: a variance floor is what stops it
f = [x[0] for x in FLOORS]; l = [x[1] for x in FLOORS]
ax[1].semilogx(f, l, "-o", color=C["blue"], lw=2.4, ms=8)
ax[1].axhline(0, color=C["muted"], lw=1, ls="--")
for xx, yy in zip(f, l):
    ax[1].annotate("%.1f" % yy, (xx, yy), textcoords="offset points",
                   xytext=(0, 10), ha="center", fontsize=9, color=C["ink"])
ax[1].set_xlabel("variance floor\n\nThe smaller the floor you allow, the higher the\n"
                 "likelihood climbs. Nothing here is learning.",
                 fontsize=9, color=C["muted"], linespacing=1.5)
ax[1].set_ylabel("log-likelihood after 60 iterations", fontsize=10)
ax[1].set_title("a floor is the standard fix", fontsize=11)

for a in ax:
    a.grid(alpha=0.25, color=C["grid"])
    for sp in a.spines.values(): sp.set_color(C["grid"])

fig.subplots_adjust(bottom=0.33, wspace=0.33)
save(fig, "blowup")
