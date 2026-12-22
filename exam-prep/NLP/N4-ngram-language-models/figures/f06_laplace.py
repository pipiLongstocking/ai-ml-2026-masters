import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_hdr.py")).read())
import matplotlib.pyplot as plt
import numpy as np
fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.6, 2.7))
pairs = ["i want", "want to", "to eat", "chinese food"]
raw   = np.array([827.0, 608.0, 686.0, 82.0])
rec   = np.array([527.1, 237.9, 429.8, 8.2])
x = np.arange(4); w = 0.38
a1.bar(x - w/2, raw, w, color=PALETTE['blue'], label="raw count C")
a1.bar(x + w/2, rec, w, color=PALETTE['amber'], label=r"reconstituted $c^{*}$")
for i in range(4):
    a1.text(i - w/2, raw[i] + 16, f"{raw[i]:.0f}", ha="center", fontsize=6.4,
            color=PALETTE['blue'])
    a1.text(i + w/2, rec[i] + 16, f"{rec[i]:.0f}", ha="center", fontsize=6.4,
            color=PALETTE['amber'])
a1.set_xticks(x); a1.set_xticklabels(pairs, fontsize=6.8, rotation=12)
a1.set_ylabel("count", fontsize=7.6); a1.set_ylim(0, 950)
a1.legend(fontsize=6.4, frameon=False, loc="upper right")
a1.set_title("Add-1 moves mass AWAY from what you saw",
             fontsize=8.2, color=PALETTE['ink'], pad=6)
d = rec / raw
a2.bar(x, d, 0.55, color=[PALETTE['green'] if v > 0.4 else PALETTE['red'] for v in d])
for i, v in enumerate(d):
    a2.text(i, v + 0.025, f"{v:.2f}", ha="center", fontsize=7.4,
            color=PALETTE['ink'], fontweight="bold")
a2.axhline(1.0, color=PALETTE['muted'], lw=0.9, ls="--")
a2.text(3.4, 1.02, "no change", fontsize=6.2, color=PALETTE['muted'], ha="right")
a2.set_xticks(x); a2.set_xticklabels(pairs, fontsize=6.8, rotation=12)
a2.set_ylabel(r"discount  $d=c^{*}/c$", fontsize=7.6); a2.set_ylim(0, 1.15)
a2.set_title("A 10× reduction for 'chinese food'",
             fontsize=8.2, color=PALETTE['ink'], pad=6)
fig.suptitle("Why add-1 is a blunt instrument", fontsize=10,
             color=PALETTE['ink'], fontweight="bold", y=1.03)
save(fig, "f06_laplace.png")
