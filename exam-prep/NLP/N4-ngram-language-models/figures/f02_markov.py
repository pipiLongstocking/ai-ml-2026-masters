import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_hdr.py")).read())
import matplotlib.pyplot as plt
fig, axes = plt.subplots(1, 3, figsize=(6.6, 2.2))
words = ["its", "water", "is", "so", "transparent", "that"]
titles = ["Full history\n(chain rule)", "Bigram\n(N=2)", "Trigram\n(N=3)"]
keeps  = [99, 1, 2]
cols   = [PALETTE['muted'], PALETTE['blue'], PALETTE['green']]
for ax, title, k, col in zip(axes, titles, keeps, cols):
    ax.axis("off")
    ax.set_title(title, fontsize=8.6, color=PALETTE['ink'], pad=6)
    tgt = len(words) - 1
    for i, w in enumerate(words):
        y = 0.78 - i * 0.135
        used = (i == tgt) or (tgt - i <= k)
        ax.text(0.60, y, w, ha="right", va="center", fontsize=7.8,
                color=col if used else "#C9CFDA",
                fontweight="bold" if used else "normal")
        if used and i != tgt:
            ax.add_patch(plt.Rectangle((0.62, y - 0.045), 0.14, 0.09,
                         fc=col, ec="none", alpha=0.45))
    ax.text(0.60, 0.78 - tgt * 0.135 - 0.13, "predict this",
            ha="right", fontsize=6.6, color=PALETTE['ink'], style="italic")
    kept = "all" if k > 50 else str(k)
    ax.text(0.5, 0.02, "history kept: " + kept, ha="center", fontsize=7.4,
            color=col, fontweight="bold")
    ax.set_xlim(0, 1); ax.set_ylim(0, 1)
fig.suptitle("The Markov assumption: throw the distant history away",
             fontsize=10, color=PALETTE['ink'], fontweight="bold", y=1.03)
save(fig, "f02_markov.png")
