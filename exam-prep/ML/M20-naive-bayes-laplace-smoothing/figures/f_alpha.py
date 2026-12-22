exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE
import numpy as np
xs, ys, ns = alpha_curve(0.0, 12.0, 700)
lo, hi = crossings()
fig, ax = plt.subplots(figsize=(10.4, 4.4))
ax.plot(xs, ys, lw=2.8, color=C["green"], label="score for Yes")
ax.plot(xs, ns, lw=2.8, color=C["red"],   label="score for No")
ax.fill_between(xs, ys, ns, where=(ys > ns), color=C["green"], alpha=0.10)
ax.fill_between(xs, ys, ns, where=(ys <= ns), color=C["red"], alpha=0.10)
for xv, lab in ((lo, "$\\alpha=%.3f$" % lo), (hi, "$\\alpha=%.2f$" % hi)):
    ax.axvline(xv, color=C["ink"], ls="--", lw=1.6)
    ax.text(xv + 0.12, 0.0092 if xv < 1 else 0.0106, lab,
            fontsize=9.5, fontweight="bold", color=C["ink"])
ax.axvline(1.0, color=C["purple"], ls=":", lw=2.2)
ax.text(1.1, 0.0022, "the deck's\n$\\alpha=1$", fontsize=9.5,
        fontweight="bold", color=C["purple"])
ax.plot([0], [0], "o", ms=8, color=C["red"])
ax.annotate("$\\alpha=0$: the Yes score\nis exactly zero", xy=(0, 0),
            xytext=(1.5, 0.0005), fontsize=9.3, color=C["red"],
            arrowprops=dict(arrowstyle="->", color=C["red"], lw=1.6))
for x0, x1, lab, col in ((lo, hi, "predicts Yes", C["green"]),
                         (hi, 12, "No", C["red"])):
    ax.text((x0 + x1) / 2, 0.0118, lab, ha="center", fontsize=11,
            fontweight="bold", color=col)
ax.annotate("predicts No", xy=(lo / 2, 0.0109), xytext=(1.15, 0.01175),
            fontsize=10.5, fontweight="bold", color=C["red"],
            arrowprops=dict(arrowstyle="->", color=C["red"], lw=1.5))
ax.set_ylim(0, 0.0126)
ax.set_xlim(0, 12)
ax.set_ylabel("unnormalised score", fontsize=10)
ax.legend(fontsize=9, loc="lower right")
ax.set_xlabel("smoothing strength $\\alpha$\n\n"
  "$\\alpha$ is not a free knob. Too little and the zero survives, so the Yes score stays at or near zero.\n"
  "Too much and every estimate is dragged towards $1/d$, identical for both classes, which hands the\n"
  "decision to the prior -- and the prior favours No, $4/7$ against $3/7$. The usable band is in between.",
  fontsize=9.6, linespacing=1.6)
ax.set_title("the same query, classified three different ways",
             fontsize=11.5, fontweight="bold")
save(fig, "alpha")
