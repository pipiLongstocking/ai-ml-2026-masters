exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE
import numpy as np
fig, axes = plt.subplots(1, 2, figsize=(11.4, 4.0))
ax = axes[0]
ns = np.arange(1, 21)
full = 2.0 ** ns - 1
nb = ns.astype(float)
ax.semilogy(ns, full, "o-", lw=2.6, ms=5, color=C["red"], label="full joint  $2^n-1$")
ax.semilogy(ns, nb, "s-", lw=2.6, ms=5, color=C["green"], label="naive Bayes  $n$")
ax.set_xlabel("number of binary attributes $n$", fontsize=10)
ax.set_ylabel("free parameters per class", fontsize=10)
ax.set_title("the assumption buys you this", fontsize=11, fontweight="bold")
ax.legend(fontsize=9)
ax.annotate("1,048,575", xy=(20, 2**20-1), xytext=(12.5, 2.2e5),
            fontsize=9.5, fontweight="bold", color=C["red"])
ax.annotate("20", xy=(20, 20), xytext=(17.6, 42),
            fontsize=9.5, fontweight="bold", color=C["green"])
# right: this deck's own table
ax = axes[1]
fj, nbp = n_params()
bars = ax.bar([0, 1], [fj, nbp], color=[C["red"], C["green"]], width=0.5)
for i, v in enumerate([fj, nbp]):
    ax.text(i, v + 1.2, str(v), ha="center", fontsize=14, fontweight="bold",
            color=[C["red"], C["green"]][i])
ax.set_xticks([0, 1])
ax.set_xticklabels(["full joint\n$P(X_1..X_5\\mid Y)$", "naive Bayes\n$\\prod_i P(X_i\\mid Y)$"],
                   fontsize=9.5)
ax.set_ylim(0, 56)
ax.set_ylabel("free parameters per class", fontsize=10)
ax.set_title("on the deck's own 5-attribute table", fontsize=11, fontweight="bold")
fig.text(0.5, -0.30,
  "With 7 training rows you cannot estimate 47 numbers per class, let alone a million. The independence\n"
  "assumption is how a model with more parameters than data becomes a model with fewer parameters than rows.\n"
  "You buy that with an assumption you already know is false.",
  ha="center", fontsize=9.3, color=C["muted"], linespacing=1.6)
save(fig, "explode")
