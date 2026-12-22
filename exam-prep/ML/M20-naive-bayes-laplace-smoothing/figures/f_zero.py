exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE
import numpy as np
fig, axes = plt.subplots(1, 2, figsize=(11.4, 4.2))
labels = ["$P($Rainy$)$", "$P($Warm$)$", "$P($Normal$)$",
          "$P($Breeze$)$", "$P($Same$)$"]
for ax, alpha, title in zip(axes, (0, 1),
        ("unsmoothed: one factor is zero", "Laplace $\\alpha=1$: nothing is zero")):
    ty = [float(term("Yes", i, alpha)) for i in range(5)]
    tn = [float(term("No",  i, alpha)) for i in range(5)]
    x = np.arange(5)
    ax.bar(x - 0.19, ty, 0.36, color=C["green"], label="given Yes")
    ax.bar(x + 0.19, tn, 0.36, color=C["red"],   label="given No")
    for i, v in enumerate(ty):
        ax.text(i - 0.19, v + 0.02, ("%.2f" % v) if v else "0",
                ha="center", fontsize=9,
                fontweight="bold", color=C["red"] if v == 0 else C["green"])
    if alpha == 0:
        ax.text(2.0, 1.16,
                "the 0 on the left is $P($Rainy$\\mid$Yes$)=0/3$,\n"
                "and it kills the whole product",
                ha="center", fontsize=9.4, fontweight="bold", color=C["red"],
                linespacing=1.5)
    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=8.6, rotation=16, ha="right")
    ax.set_ylim(0, 1.34)
    sy0, sn0 = float(score("Yes", alpha)), float(score("No", alpha))
    ax.set_title("%s\nYes %.5f      No %.5f      $\\Rightarrow$ %s"
                 % (title, sy0, sn0, predict(alpha)),
                 fontsize=11, fontweight="bold")

h, l = axes[0].get_legend_handles_labels()
fig.legend(h, l, loc="lower center", bbox_to_anchor=(0.5, -0.09),
           ncol=2, fontsize=9.4, frameon=False)
fig.text(0.5, -0.40,
  "The same query, the same table, two estimators. Unsmoothed, no Yes row in the data is Rainy, so\n"
  "$P($Rainy$\\mid$Yes$)=0/3$ and the Yes score is exactly zero no matter how well the other four factors fit.\n"
  "Adding one pseudo-count to every cell removes the zero -- and the prediction flips from No to Yes.",
  ha="center", fontsize=9.3, color=C["muted"], linespacing=1.6)
save(fig, "zero")
