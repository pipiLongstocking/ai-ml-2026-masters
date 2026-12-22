exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE
import numpy as np
fig, axes = plt.subplots(1, 2, figsize=(11.4, 4.2))
# ---- left: MLE returns exactly zero on sparse data ---------------------
ax = axes[0]
ns = [1, 2, 5, 20, 200]
fr = []
for n in ns:
    e = coin_mle(n, 40000)
    fr.append((e == 0).mean())
bars = ax.bar(range(len(ns)), fr,
              color=[C["red"] if v > 0.1 else C["green"] for v in fr],
              width=0.6)
for i, v in enumerate(fr):
    # never round a small NON-ZERO rate down to a flat "0%" -- at n=20 the
    # true rate is 0.7^20 = 0.08%, which is rare but emphatically not never.
    lab = ("%.0f%%" % (100*v)) if v >= 0.01 else (
          ("%.2f%%" % (100*v)) if v > 0 else "0%")
    ax.text(i, v+0.015, lab, ha="center",
            fontsize=10, fontweight="bold",
            color=C["red"] if v > 0.1 else C["green"])
ax.set_xticks(range(len(ns)))
ax.set_xticklabels(["n=%d" % n for n in ns])
ax.set_ylabel("how often MLE returns exactly $\\hat p=0$", fontsize=9.6)
ax.set_ylim(0, 0.82)
ax.set_xlabel("\ntrue $p = 0.3$, 40000 repeats at each $n$", fontsize=9.6)
ax.set_title("MLE with almost no data", fontsize=11.5, fontweight="bold")
ax.axhline(0, color=C["ink"], lw=1)
# ---- right: the variance MLE is biased ---------------------------------
ax = axes[1]
ns2 = [2, 3, 5, 10, 20, 50, 100]
rat = [var_bias(n, reps=8000)/4.0 for n in ns2]
ax.plot(ns2, rat, "o-", color=C["blue"], lw=2.3, ms=7,
        label="measured $E[\\hat\\sigma^2_{MLE}]/\\sigma^2$")
ax.plot(ns2, [(n-1)/n for n in ns2], "s--", color=C["amber"], lw=2,
        ms=6, label="$(n-1)/n$")
ax.axhline(1.0, color=C["green"], lw=1.6, ls=":")
ax.text(55, 1.012, "unbiased would be 1", color=C["green"], fontsize=9.3)
ax.set_xscale("log")
ax.set_xlabel("sample size $n$", fontsize=10)
ax.set_ylabel("ratio to the true $\\sigma^2$", fontsize=9.6)
ax.set_ylim(0.35, 1.07)
ax.legend(fontsize=9, loc="lower right")
ax.set_title("MLE is not automatically unbiased", fontsize=11.5,
             fontweight="bold")
fig.text(0.5, -0.36,
  "Two honest limits. Left: with one or two observations the MLE of a coin's bias comes back as\n"
  "exactly zero most of the time \u2014 and a model that says $p=0$ assigns probability zero to ever\n"
  "seeing a head again. One such zero annihilates a whole product of probabilities. Right: the MLE\n"
  "of a variance is systematically too small, by exactly the factor $(n-1)/n$; the measured points\n"
  "land on that curve. Neither is a bug. Both are why the next two units exist.",
  ha="center", fontsize=9.6, color=C["muted"], linespacing=1.6)
save(fig, "limits")
