exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE
import numpy as np
fig, ax = plt.subplots(figsize=(10.6, 4.4))
xs = np.linspace(40, 100, 900)
for cls, col in (("Yes", C["green"]), ("No", C["red"])):
    mu, s = mean(HUM[cls]), sd(HUM[cls], 0)
    ys = [gauss(x, mu, s) for x in xs]
    ax.plot(xs, ys, lw=2.6, color=col, label="%s:  $\\mu=%.2f$, $\\sigma=%.4f$" % (cls, mu, s))
    ax.fill_between(xs, 0, ys, color=col, alpha=0.10)
    for v in HUM[cls]:
        ax.plot([v], [0], "|", ms=16, mew=2.4, color=col)
ax.axvline(QHUM, color=C["amber"], ls="--", lw=2.2)
ax.text(QHUM + 1.0, 0.385, "the query\n$x=60$", fontsize=10, fontweight="bold",
        color=C["amber"], linespacing=1.4)
dy = gauss(QHUM, mean(HUM["Yes"]), sd(HUM["Yes"], 0))
dn = gauss(QHUM, mean(HUM["No"]),  sd(HUM["No"], 0))
ax.plot([QHUM], [dn], "o", ms=8, color=C["red"])
ax.annotate("Yes density here is\n$\\approx 10^{-146}$",
            xy=(QHUM - 0.5, 0.006), xytext=(50.0, 0.105), fontsize=9.6,
            fontweight="bold", color=C["green"], linespacing=1.5,
            arrowprops=dict(arrowstyle="->", color=C["green"], lw=1.6))
ax.set_ylim(-0.015, 0.475)
ax.set_xlim(40, 100)
ax.legend(fontsize=9.4, loc="upper left")
ax.set_ylabel("probability density", fontsize=10)
ax.set_xlabel("Humidity\n\n"
  "One Gaussian fitted per class, from that class's rows alone. The three Yes days (85, 83, 85) are tightly\n"
  "clustered, so their curve is tall and narrow; the four No days (80, 70, 90, 50) are spread out, so theirs is\n"
  "low and wide. The query sits at 60 \u2014 ordinary for a No day, and about 26 standard deviations from the Yes mean.",
  fontsize=9.5, linespacing=1.6)
ax.set_title("fitting a Gaussian to each class, one feature at a time",
             fontsize=11.5, fontweight="bold")
save(fig, "fit")
