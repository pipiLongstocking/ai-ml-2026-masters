exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE
import numpy as np
fig, axes = plt.subplots(1, 2, figsize=(11.4, 4.0))
d = gauss(QHUM, mean(HUM["Yes"]), sd(HUM["Yes"], 0))
ks = np.arange(1, 9)
prod, lg, under = [], [], None
for k in ks:
    p = d ** int(k)
    prod.append(p); lg.append(int(k) * math.log10(d))
    if p == 0.0 and under is None: under = int(k)
ax = axes[0]
ok = [i for i, p in enumerate(prod) if p > 0]
ax.plot(ks[ok], [math.log10(prod[i]) for i in ok], "o-", lw=2.6, ms=8,
        color=C["red"], label="what float64 computes")
ax.plot(ks, lg, "s--", lw=2.2, ms=6, color=C["green"],
        label="the true value (log space)")
ax.axhline(math.log10(5e-324), color=C["ink"], ls=":", lw=1.8)
ax.text(1.05, math.log10(5e-324) + 26, "float64 underflows to 0 below here",
        fontsize=9.0, fontweight="bold", color=C["ink"])
for i in range(len(ks)):
    if prod[i] == 0.0:
        ax.plot([ks[i]], [-790], "x", ms=10, mew=2.6, color=C["red"])
ax.text(6.6, -640, "silently 0.0\nfrom here on", ha="center", fontsize=9.2,
        fontweight="bold", color=C["red"], linespacing=1.4)
ax.set_ylim(-860, 40)
ax.set_xlabel("number of such factors multiplied", fontsize=10)
ax.set_ylabel("$\\log_{10}$ of the product", fontsize=10)
ax.set_title("multiplying tiny densities destroys the answer",
             fontsize=10.8, fontweight="bold")
ax.legend(fontsize=8.8, loc="upper right")
ax = axes[1]
vals = [log_score("Yes", 0), log_score("No", 0)]
cols = [C["green"], C["red"]]
ax.bar([0, 1], vals, color=cols, width=0.46)
for i, v in enumerate(vals):
    ax.text(i, v - 15, "%.2f" % v, ha="center", va="top", fontsize=12,
            fontweight="bold", color=cols[i])
ax.set_xticks([0, 1]); ax.set_xticklabels(["Yes", "No"], fontsize=12)
ax.set_xlim(-0.6, 1.6)
ax.set_ylim(-408, 64)
ax.axhline(0, color=C["ink"], lw=1.2)
ax.set_ylabel("log score", fontsize=10)
ax.set_title("in log space the same decision is trivial",
             fontsize=10.8, fontweight="bold")
ax.text(0.5, 36, "$\\log P(y) + \\sum_i \\log P(x_i \\mid y)$",
        ha="center", fontsize=10.5, color=C["muted"])
ax.annotate("", xy=(1.35, vals[1]), xytext=(1.35, vals[0]),
            arrowprops=dict(arrowstyle="<->", color=C["ink"], lw=1.6))
ax.text(1.42, (vals[0] + vals[1]) / 2,
        "No wins by\n%.0f log units,\nabout $10^{%d}$ to 1"
        % (vals[1] - vals[0], round((vals[1] - vals[0]) / math.log(10))),
        va="center", fontsize=9.0, fontweight="bold", color=C["ink"],
        linespacing=1.5)
fig.text(0.5, -0.31,
  "The Yes density at $x=60$ is about $10^{-145}$. Multiply three such factors and float64 reaches exactly 0.0 \u2014\n"
  "not a small number, zero, and the comparison silently becomes meaningless. Taking logs turns the product\n"
  "into a sum that never underflows: this is why every real naive Bayes implementation scores in log space.",
  ha="center", fontsize=9.3, color=C["muted"], linespacing=1.6)
save(fig, "log")
