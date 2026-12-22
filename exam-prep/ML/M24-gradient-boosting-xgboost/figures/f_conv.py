exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE

fig, (a1, a2) = plt.subplots(1, 2, figsize=(10.8, 4.1))

# ---- left: predictions creeping toward the truth ----
R = 60
hist = run(best_tree, R)
rounds = np.arange(0, R + 1)
cols = [C["blue"], C["green"], C["red"], C["amber"], C["purple"], C["muted"]]
for i in range(N):
    series = [F0] + [h["F"][i] for h in hist]
    a1.plot(rounds, series, "-", color=cols[i], lw=1.9)
    a1.axhline(Y[i], color=cols[i], lw=1.0, ls=":", alpha=0.75)
    a1.text(R + 1.2, Y[i], "%.0f" % Y[i], fontsize=8.4, color=cols[i],
            va="center", fontweight="bold")
a1.axhline(F0, color=C["ink"], lw=1.2, ls="--")
a1.text(1.5, F0 + 1.4, "$F_0 = 71.2$", fontsize=9, color=C["ink"])
a1.set_xlim(0, R + 5)
a1.set_ylim(52, 92)
a1.set_xlabel("boosting round", fontsize=10)
a1.set_ylabel("predicted weight (kg)", fontsize=10)
a1.set_title("each row walks from the mean to its own value",
             fontsize=11.4, fontweight="bold", color=C["ink"])
a1.grid(alpha=0.25)

# ---- right: RMSE, the deck's tree against a fitted one ----
hd = run(deck_tree, R)
rd = [rmse([F0] * N)] + [rmse(h["F"]) for h in hd]
rf = [rmse([F0] * N)] + [rmse(h["F"]) for h in hist]
a2.plot(rounds, rf, "-", color=C["green"], lw=2.8, label="a fitted four-leaf tree")
a2.plot(rounds, rd, "-", color=C["red"], lw=2.8, label="the deck's fixed tree")
a2.axhline(rd[-1], color=C["red"], lw=1.1, ls=":")
a2.text(R * 0.42, rd[-1] + 0.45, "stalls at %.2f" % rd[-1],
        fontsize=9.4, color=C["red"], fontweight="bold")
a2.plot([R], [rf[-1]], "o", ms=8, color=C["green"], zorder=5)
a2.annotate("%.3f" % rf[-1], xy=(R, rf[-1]), xytext=(R - 13, rf[-1] + 2.3),
            fontsize=9.4, color=C["green"], fontweight="bold",
            arrowprops=dict(arrowstyle="->", color=C["green"], lw=1.5))
a2.set_xlim(0, R + 2)
a2.set_ylim(0, 12.4)
a2.set_xlabel("boosting round", fontsize=10)
a2.set_ylabel("training RMSE (kg)", fontsize=10)
a2.set_title("a leaf that averages $+4.8$ and $-15.2$ can never fit either",
             fontsize=10.8, fontweight="bold", color=C["ink"])
a2.legend(fontsize=9, loc="upper right", frameon=False)
a2.grid(alpha=0.25)

fig.text(0.5, -0.125,
         "Left: with a properly fitted tree each prediction starts at the "
         "mean $71.2$ and creeps toward its own target, a tenth of the\n"
         "residual at a time. Right: the same run measured as RMSE. The deck's "
         "hand-drawn tree halves the error and then stops dead at\n$5.89$, "
         "because its $-5.2$ leaf is permanently wrong for both rows in it. "
         "A fitted tree reaches $0.08$ by round 60.",
         ha="center", fontsize=9.4, color=C["muted"], linespacing=1.55)

save(fig, "conv")
