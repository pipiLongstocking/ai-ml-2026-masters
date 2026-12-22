from _hdr import *
fig, ax = plt.subplots(figsize=(7.4,3.4))
labels = ["uniform-cost\n$h=0$", "A* with straight-line\ndistance"]
vals = [13, 6]
cols = [PALETTE['red'], PALETTE['green']]
bars = ax.barh(labels, vals, color=cols, height=0.5)
for b,v in zip(bars, vals):
    ax.text(v+0.25, b.get_y()+b.get_height()/2, f"{v} nodes expanded",
            va='center', fontsize=10, color=PALETTE['ink'], weight='bold')
ax.set_xlim(0, 17)
ax.set_xlabel("nodes expanded, Arad $\\to$ Bucharest")
ax.set_title("Both return the same 418 km path. One does less than half the work.",
             fontsize=10.5, color=PALETTE['ink'], pad=12)
ax.spines['left'].set_visible(False)
ax.tick_params(axis='y', length=0, labelsize=9.5)
fig.tight_layout()
save(fig,"f04_expansion_saving.png")
