exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE

fig, ax = plt.subplots(1, 2, figsize=(10.4, 3.9), sharey=True)
for a, rows, ttl, sub in [
    (ax[0], RACE_OK, "independence HOLDS",
     "Naive Bayes is ahead at every size,\nand its lead shrinks as data arrives."),
    (ax[1], RACE_BAD, r"independence FAILS ($\rho = 0.9$)",
     "Logistic regression pulls away and stays there.\nMore data never rescues the wrong assumption.")]:
    n = [r[0] for r in rows]
    a.semilogx(n, [r[1] for r in rows], "-o", color=C["blue"], lw=2.3, ms=6,
               label="Gaussian naive Bayes")
    a.semilogx(n, [r[2] for r in rows], "-s", color=C["amber"], lw=2.3, ms=6,
               label="logistic regression")
    a.set_title(ttl, fontsize=11)
    a.set_xlabel("training examples\n\n" + sub, fontsize=8.5,
                 color=C["muted"], linespacing=1.5)
    a.grid(alpha=0.25, color=C["grid"])
    a.legend(fontsize=8.5, frameon=False, loc="lower right")
    for sp in a.spines.values(): sp.set_color(C["grid"])
ax[0].set_ylabel("test accuracy", fontsize=10)
ax[0].set_ylim(0.55, 1.02)

r0, rL = RACE_OK[0], RACE_OK[-1]
ax[0].annotate("+%.3f" % r0[3], (r0[0], r0[2]), xytext=(9, -14),
               textcoords="offset points", fontsize=9, color=C["green"], fontweight="bold")
ax[0].annotate("+%.3f" % rL[3], (rL[0], (rL[1]+rL[2])/2 + 0.035), xytext=(-8, 0),
               textcoords="offset points", ha="right", fontsize=9,
               color=C["green"], fontweight="bold")
b = RACE_BAD[-1]
ax[1].annotate("%.3f apart" % abs(b[3]), (b[0], (b[1]+b[2])/2), xytext=(-10, 0),
               textcoords="offset points", ha="right", fontsize=9.5,
               color=C["red"], fontweight="bold")

fig.subplots_adjust(bottom=0.36, wspace=0.08)
save(fig, "race")
