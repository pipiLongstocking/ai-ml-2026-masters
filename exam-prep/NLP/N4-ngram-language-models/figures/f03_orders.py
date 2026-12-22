import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_hdr.py")).read())
import matplotlib.pyplot as plt
fig, ax = plt.subplots(figsize=(6.4, 3.0))
ax.axis("off")
s = ["I", "want", "to", "eat", "food"]
rows = [
  ("Unigram  N=1", [r"$P(\mathrm{%s})$" % w for w in s], PALETTE['red']),
  ("Bigram   N=2", [r"$P(\mathrm{I}|\langle s\rangle)$"] +
                   [r"$P(\mathrm{%s}|\mathrm{%s})$" % (s[i], s[i-1]) for i in range(1, 5)],
   PALETTE['blue']),
  ("Trigram  N=3", [r"$P(\mathrm{I}|\langle s\rangle)$",
                    r"$P(\mathrm{want}|\langle s\rangle\,\mathrm{I})$"] +
                   [r"$P(\mathrm{%s}|\mathrm{%s\ %s})$" % (s[i], s[i-2], s[i-1])
                    for i in range(2, 5)], PALETTE['green']),
]
for r, (name, terms, col) in enumerate(rows):
    y = 0.74 - r * 0.25
    ax.text(0.015, y, name, fontsize=8.6, color=col, fontweight="bold", va="center")
    for i, t in enumerate(terms):
        dy = 0.052 if i % 2 == 0 else -0.052
        ax.text(0.255 + i * 0.152, y + dy, t, fontsize=7.2, color=PALETTE['ink'],
                ha="center", va="center")
        ax.plot([0.255 + i * 0.152, 0.255 + i * 0.152], [y + dy * 0.45, y],
                lw=0.6, color=col, alpha=0.35)
    ax.plot([0.20, 0.98], [y, y], lw=0.7, color=col, alpha=0.30)
ax.text(0.5, 0.955, 'P("I want to eat food") under three orders',
        ha="center", fontsize=10, color=PALETTE['ink'], fontweight="bold")
ax.text(0.5, 0.045,
        "more context  →  better prediction, but exponentially more\nparameters and far more zeros",
        ha="center", fontsize=7.8, color=PALETTE['muted'], style="italic")
ax.set_xlim(0, 1); ax.set_ylim(0, 1)
save(fig, "f03_orders.png")
