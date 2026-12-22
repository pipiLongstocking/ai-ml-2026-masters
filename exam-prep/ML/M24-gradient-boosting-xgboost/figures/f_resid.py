exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE

fig, (a1, a2) = plt.subplots(1, 2, figsize=(10.8, 4.2))
idx = np.arange(N)
lab = ["%.1f\n%s" % (HEIGHT[i], "M" if MALE[i] else "F") for i in range(N)]

# ---- left: the two rounds of residuals ----
w = 0.38
a1.bar(idx - w/2, RESID1, w, color=C["blue"], label="round 1:  $y - F_0$")
a1.bar(idx + w/2, RESID2, w, color=C["amber"], label="round 2:  $y - F_1$")
a1.axhline(0, color=C["ink"], lw=1.4)
for i in idx:
    a1.text(i - w/2, RESID1[i] + (0.9 if RESID1[i] > 0 else -2.1),
            "%.1f" % RESID1[i], ha="center", fontsize=8, color=C["blue"])
    a1.text(i + w/2, RESID2[i] + (0.9 if RESID2[i] > 0 else -2.1),
            "%.1f" % RESID2[i], ha="center", fontsize=8, color=C["amber"])
a1.set_xticks(idx)
a1.set_xticklabels(lab, fontsize=8.4)
a1.set_ylim(-19.5, 21.5)
a1.set_ylabel("residual (kg)", fontsize=10)
a1.set_title("one round of boosting shrinks every residual",
             fontsize=11.6, fontweight="bold", color=C["ink"])
a1.legend(fontsize=9, loc="lower right", frameon=False)
a1.grid(axis="y", alpha=0.25)

# ---- right: the deck's leaves vs a fitted tree's ----
bt = best_tree(RESID1)
a2.plot(idx, RESID1, "o", ms=11, color=C["ink"], zorder=6,
        label="the residuals to fit")
a2.bar(idx - w/2, H1, w, color=C["red"], alpha=0.85,
       label="the deck's leaf value")
a2.bar(idx + w/2, bt, w, color=C["green"], alpha=0.85,
       label="a fitted tree's leaf value")
a2.axhline(0, color=C["ink"], lw=1.4)
# highlight the bad leaf
a2.annotate("", xy=(1, 4.8), xytext=(2, -15.2),
            arrowprops=dict(arrowstyle="<->", color=C["red"], lw=2.0))
a2.text(1.5, -5.2, "these two share\na leaf, averaging\n$-5.2$",
        ha="center", va="center", fontsize=8.6, color=C["red"],
        fontweight="bold",
        bbox=dict(boxstyle="round,pad=0.3", fc="white", ec=C["red"], lw=1.2))
a2.set_xticks(idx)
a2.set_xticklabels(lab, fontsize=8.4)
a2.set_ylim(-20.5, 22.5)
a2.set_title("the deck's tree is not a fitted tree",
             fontsize=11.6, fontweight="bold", color=C["ink"])
a2.legend(fontsize=8.4, loc="upper right", frameon=False)
a2.grid(axis="y", alpha=0.25)

fig.subplots_adjust(bottom=0.16)
fig.text(0.5, -0.24,
         "Left: the residual is what the current model still gets wrong, and "
         "each round shrinks it. Right: the residuals (black dots) against\n"
         "the leaf value each tree assigns. The deck puts rows 2 and 3 "
         "\u2014 residuals $+4.8$ and $-15.2$ \u2014 into one leaf averaging "
         "$-5.2$, a leaf whose\nmembers disagree by twenty kilograms. Its "
         "training SSE is $208$ against a fitted tree's $5$. Every number on "
         "the slides is\narithmetically right; the TREE they come from was "
         "drawn, not fitted.",
         ha="center", fontsize=9.4, color=C["muted"], linespacing=1.55)

save(fig, "resid")
