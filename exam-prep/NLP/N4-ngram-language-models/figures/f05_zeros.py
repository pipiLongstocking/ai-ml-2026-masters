import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_hdr.py")).read())
import matplotlib.pyplot as plt
fig, ax = plt.subplots(figsize=(6.2, 2.6))
ax.axis("off")
train = ["denied the allegations", "denied the reports",
         "denied the claims", "denied the request"]
test  = ["denied the offer", "denied the loan"]
ax.text(0.24, 0.92, "TRAINING SET", ha="center", fontsize=8.6,
        color=PALETTE['green'], fontweight="bold")
for i, t in enumerate(train):
    ax.text(0.24, 0.76 - i * 0.12, "… " + t, ha="center", fontsize=8,
            color=PALETTE['ink'])
ax.text(0.76, 0.92, "TEST SET", ha="center", fontsize=8.6,
        color=PALETTE['red'], fontweight="bold")
for i, t in enumerate(test):
    ax.text(0.76, 0.76 - i * 0.12, "… " + t, ha="center", fontsize=8,
            color=PALETTE['red'], fontweight="bold")
ax.annotate("", xy=(0.58, 0.70), xytext=(0.42, 0.70),
            arrowprops=dict(arrowstyle="->", lw=1.4, color=PALETTE['muted']))
ax.add_patch(plt.Rectangle((0.08, 0.06), 0.84, 0.26, fc="#FBEAEC",
             ec=PALETTE['red'], lw=1.2))
ax.text(0.5, 0.245, r"$P(\mathrm{offer}\,|\,\mathrm{denied\ the})=\dfrac{0}{4}=0$",
        ha="center", fontsize=10, color=PALETTE['red'])
ax.text(0.5, 0.115,
        "One zero bigram sets the probability of the WHOLE test set to zero,\n"
        "and perplexity becomes undefined. Smoothing exists for this.",
        ha="center", fontsize=7.4, color=PALETTE['ink'])
ax.set_xlim(0, 1); ax.set_ylim(0, 1)
save(fig, "f05_zeros.png")
