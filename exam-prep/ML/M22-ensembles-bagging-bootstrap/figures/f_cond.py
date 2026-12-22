exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE

fig, (a1, a2) = plt.subplots(1, 2, figsize=(10.4, 4.1))

# ---- left: ensemble error vs base error, the e = 0.5 crossing ----
es = np.linspace(0.005, 0.995, 400)
for n, col, ls in [(5, C["muted"], ":"), (11, C["blue"], "--"), (25, C["green"], "-")]:
    a1.plot(es, [ensemble_error(n, e) for e in es], ls, color=col, lw=2.2,
            label="%d members" % n)
a1.plot(es, es, "-", color=C["ink"], lw=1.4, label="a single member")
a1.axvline(0.5, color=C["red"], lw=1.8, ls="--")
a1.fill_between([0, 0.5], 0, 1, color=C["green"], alpha=0.07)
a1.fill_between([0.5, 1], 0, 1, color=C["red"], alpha=0.07)
a1.text(0.25, 0.90, "voting HELPS", ha="center", fontsize=10.5,
        color=C["green"], fontweight="bold")
a1.text(0.75, 0.90, "voting HURTS", ha="center", fontsize=10.5,
        color=C["red"], fontweight="bold")
a1.text(0.482, 0.76, "e = 0.5", ha="right", fontsize=9.6,
        color=C["red"], fontweight="bold")
a1.set_xlim(0, 1)
a1.set_ylim(0, 1)
a1.set_xlabel("error rate of each member, $e$", fontsize=10)
a1.set_ylabel("error rate of the majority vote", fontsize=10)
a1.set_title("the 0.5 condition is a hard boundary",
             fontsize=12, fontweight="bold", color=C["ink"])
a1.legend(fontsize=8.8, loc="lower right", frameon=False)
a1.grid(alpha=0.25)

# ---- right: what correlation costs ----
rhos = [0.0, 0.25, 0.5, 0.75, 1.0]
# measured by simulation (400000 trials each); 2 s.e. is under 0.0016 throughout
vals = [0.06061, 0.13345, 0.20561, 0.27778, 0.35044]
errs = [0.00075, 0.00108, 0.00128, 0.00142, 0.00151]
a2.bar(range(5), vals, 0.6, yerr=errs, capsize=4,
       color=[C["green"], C["green"], C["blue"], C["amber"], C["red"]], alpha=0.9)
a2.axhline(0.35, color=C["ink"], lw=2.0, ls="--")
a2.text(-0.42, 0.372, "each member\u2019s own error, 0.35",
        ha="left", fontsize=9.4, color=C["ink"])
for i, (v, e) in enumerate(zip(vals, errs)):
    a2.text(i, v + e + 0.012, "%.3f" % v, ha="center", fontsize=9.2,
            color=C["ink"], fontweight="bold")
a2.set_xticks(range(5))
a2.set_xticklabels(["%.2f" % r for r in rhos], fontsize=9.5)
a2.set_xlabel("how often the 25 members move together, $\\rho$", fontsize=10)
a2.set_ylabel("ensemble error", fontsize=10)
a2.set_ylim(0, 0.46)
a2.set_title("independence is where the gain comes from",
             fontsize=12, fontweight="bold", color=C["ink"])
a2.grid(axis="y", alpha=0.25)

fig.text(0.5, -0.13,
         "Left: a majority vote of independent members drives the error toward 0 "
         "below $e=0.5$ and toward 1 above it \u2014 it amplifies\nwhichever way the "
         "members lean. Right: 25 members each at $e=0.35$. At $\\rho=1$ they are "
         "copies of one another and the ensemble\nerror is just 0.35 again "
         "(0.350 \u00b1 0.002, so the gain is zero within the error bar). "
         "Diversity is not a nicety; it is the mechanism.",
         ha="center", fontsize=9.6, color=C["muted"], linespacing=1.55)

save(fig, "cond")
