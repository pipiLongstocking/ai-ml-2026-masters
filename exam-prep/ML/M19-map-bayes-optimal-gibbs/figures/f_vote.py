exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE
import numpy as np
fig, axes = plt.subplots(1, 2, figsize=(11.4, 4.0))
hs = ["h1", "h2", "h3"]
# ---- left: the three hypotheses, their posteriors and their votes ----
ax = axes[0]
cols = [C["green"] if HVOTE[h]["+"] == 1 else C["red"] for h in hs]
ax.bar(range(3), [HPOST[h] for h in hs], color=cols, width=0.56)
for i, h in enumerate(hs):
    v = "+" if HVOTE[h]["+"] == 1 else "\u2212"
    ax.text(i, HPOST[h] + 0.012, "P=%.1f\nvotes %s" % (HPOST[h], v),
            ha="center", fontsize=10, fontweight="bold", color=cols[i])
ax.plot([0], [HPOST["h1"]], marker="v", ms=11, color=C["purple"])
ax.text(0, HPOST["h1"] + 0.082, "$h_{MAP}$", ha="center", fontsize=10.5,
        fontweight="bold", color=C["purple"])
ax.set_xticks(range(3)); ax.set_xticklabels(["$h_1$", "$h_2$", "$h_3$"], fontsize=11)
ax.set_ylim(0, 0.56)
ax.set_ylabel("$P(h_i \\mid D)$", fontsize=10)
ax.set_title("the single most probable hypothesis votes $+$",
             fontsize=11, fontweight="bold")
# ---- right: the weighted vote over all of them -----------------------
ax = axes[1]
sc = class_scores()
ax.bar([0, 1], [sc["+"], sc["-"]], color=[C["green"], C["red"]], width=0.5)
ax.text(0, sc["+"] + 0.015, "%.1f" % sc["+"], ha="center", fontsize=13,
        fontweight="bold", color=C["green"])
ax.text(1, sc["-"] + 0.015, "%.1f" % sc["-"], ha="center", fontsize=13,
        fontweight="bold", color=C["red"])
ax.axhline(0.5, color=C["muted"], ls=":", lw=1.4)
ax.text(1.38, 0.505, "half", fontsize=9, color=C["muted"])
ax.set_xticks([0, 1]); ax.set_xticklabels(["$+$", "$-$"], fontsize=13)
ax.set_xlim(-0.6, 1.75); ax.set_ylim(0, 0.76)
ax.set_ylabel("$\\sum_i P(v_j \\mid h_i)\\,P(h_i \\mid D)$", fontsize=10)
ax.set_title("but the weighted vote of ALL of them says $-$",
             fontsize=11, fontweight="bold")
fig.text(0.5, -0.33,
  "The trap on slide 8, resolved on slide 11. $h_{MAP}$ is $h_1$, and $h_1$ votes $+$. But $h_2$ and $h_3$ each\n"
  "vote $-$, and together they carry $0.3+0.3=0.6$ of the posterior against $h_1$'s $0.4$. The most probable\n"
  "HYPOTHESIS and the most probable CLASSIFICATION are different questions with different answers.",
  ha="center", fontsize=9.3, color=C["muted"], linespacing=1.6)
save(fig, "vote")
