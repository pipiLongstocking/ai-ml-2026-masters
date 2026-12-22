exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
C = PALETTE
import numpy as np
rng = np.random.default_rng(7)
fig, axes = plt.subplots(1, 3, figsize=(11.2, 3.9))
POP = [("Setosa", C["blue"]), ("Versicolor", C["green"]), ("Virginica", C["purple"])]

def grid(ax, picked, title, sub, subcol):
    ax.set_xlim(-2.9, 13.2); ax.set_ylim(-2.6, 5.2); ax.axis("off")
    for k, (name, col) in enumerate(POP):
        y0 = 4.3 - k*1.75
        for i in range(50):
            x, y = (i % 13)*0.80, y0 - (i // 13)*0.36
            on = picked[k*50 + i]
            ax.plot([x], [y], "o", ms=5.4,
                    color=col if on else "white",
                    mec=col, mew=1.0, alpha=1.0 if on else 0.45, zorder=3)
        ax.text(-0.75, y0 - 0.54, name, fontsize=7.6, color=col, ha="right", va="center")
        ax.text(10.9, y0 - 0.54, f"{int(picked[k*50:(k+1)*50].sum())}/50",
                fontsize=7.6, color=col, ha="left", va="center", fontweight="bold")
    ax.set_title(title, fontsize=9.8, color=C["ink"], pad=8)
    ax.text(5.0, -1.75, sub, ha="center", va="center", fontsize=7.9, color=subcol)

pick = np.zeros(150, bool)
for k, n in enumerate((38, 28, 34)):
    pick[rng.choice(50, n, replace=False) + k*50] = True
grid(axes[0], pick, "Simple random",
     "the deck's own result:\n38 / 28 / 34 into train,\n12 / 22 / 16 into test —\nthe class balance is gone",
     C["red"])

pick = np.zeros(150, bool)
for k in range(3):
    pick[rng.choice(50, 33, replace=False) + k*50] = True
grid(axes[1], pick, "Stratified",
     "33 / 33 / 33 into train.\nthe class mix of the population\nis preserved exactly",
     C["green"])

pick = np.zeros(150, bool)
pick[0:50] = True; pick[100:150] = True
grid(axes[2], pick, "Clustered",
     "whole natural groups taken or left.\ncheap to collect — but a group you\ndid not take is missing entirely",
     C["amber"])
fig.suptitle("the three sampling schemes the deck names, on its own 150-flower IRIS example "
             "(filled = drawn into the training set)",
             fontsize=8.8, color=C["muted"], y=1.0)
fig.tight_layout(rect=(0, 0, 1, 0.94))
save(fig, "sampling")
