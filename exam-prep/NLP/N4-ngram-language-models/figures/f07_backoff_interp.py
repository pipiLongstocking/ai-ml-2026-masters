import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_hdr.py")).read())
import matplotlib.pyplot as plt
fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.6, 2.7))
for ax in (a1, a2):
    ax.axis("off"); ax.set_xlim(0, 1); ax.set_ylim(0, 1)
levels = [("trigram", PALETTE['green']), ("bigram", PALETTE['blue']),
          ("unigram", PALETTE['amber'])]
# backoff
a1.set_title("Backoff — pick ONE level", fontsize=8.8,
             color=PALETTE['ink'], pad=4)
for i, (n, c) in enumerate(levels):
    y = 0.74 - i * 0.24
    a1.add_patch(plt.Rectangle((0.18, y - 0.075), 0.44, 0.15, fc=c, alpha=0.20,
                 ec=c, lw=1.2))
    a1.text(0.40, y, n, ha="center", va="center", fontsize=8.4, color=c,
            fontweight="bold")
    if i < 2:
        a1.annotate("", xy=(0.40, y - 0.158), xytext=(0.40, y - 0.085),
                    arrowprops=dict(arrowstyle="->", lw=1.3, color=PALETTE['red']))
        a1.text(0.455, y - 0.122, "no evidence?", fontsize=6.0,
                color=PALETTE['red'], va="center")
a1.text(0.40, 0.055, "use the highest level that has\ngood evidence, then stop",
        ha="center", fontsize=7.0, color=PALETTE['muted'], style="italic")
# interpolation
a2.set_title("Interpolation — MIX every level", fontsize=8.8,
             color=PALETTE['ink'], pad=4)
lam = [0.6, 0.3, 0.1]
for i, ((n, c), L) in enumerate(zip(levels, lam)):
    y = 0.74 - i * 0.24
    a2.add_patch(plt.Rectangle((0.06, y - 0.075), 0.34, 0.15, fc=c, alpha=0.20,
                 ec=c, lw=1.2))
    a2.text(0.23, y, n, ha="center", va="center", fontsize=8.4, color=c,
            fontweight="bold")
    a2.text(0.52, y, r"$\times\,\lambda_%d=%.1f$" % (i + 1, L), fontsize=7.6,
            color=PALETTE['ink'], va="center")
    sx = 0.735 if abs(y - 0.50) < 0.02 else 0.665
    a2.annotate("", xy=(0.785, 0.50), xytext=(sx, y),
                arrowprops=dict(arrowstyle="->", lw=1.2, color=c, alpha=0.75,
                                connectionstyle="arc3,rad=0.18"))
a2.add_patch(plt.Circle((0.855, 0.50), 0.062, fc=PALETTE['fill'],
             ec=PALETTE['ink'], lw=1.3))
a2.text(0.855, 0.50, r"$\hat{P}$", ha="center", va="center", fontsize=9,
        color=PALETTE['ink'])
a2.text(0.50, 0.055, r"$\sum_i \lambda_i = 1$,  set on a HELD-OUT corpus",
        ha="center", fontsize=7.0, color=PALETTE['muted'])
fig.suptitle("Two ways to use less context — interpolation works better",
             fontsize=9.6, color=PALETTE['ink'], fontweight="bold", y=1.02)
save(fig, "f07_backoff_interp.png")
