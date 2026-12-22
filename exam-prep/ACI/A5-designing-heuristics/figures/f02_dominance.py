from _hdr import *
fig, ax = plt.subplots(figsize=(7.4,3.4))
labels=["$h = 0$\n(uniform-cost)","$h_1$\nmisplaced tiles","$h_2$\nManhattan"]
vals=[1814,90,36]; cols=[PALETTE['red'],PALETTE['amber'],PALETTE['green']]
bars=ax.barh(labels,vals,color=cols,height=0.56)
ax.set_xscale('log'); ax.set_xlim(8,6000)
for b,v,bs in zip(bars,vals,[1.7405,1.2900,1.1608]):
    ax.text(v*1.22,b.get_y()+b.get_height()/2,
            f"{v} nodes     $b^{{*}} = {bs:.2f}$",
            va='center',fontsize=10,color=PALETTE['ink'],weight='bold')
ax.set_xlabel("nodes expanded (log scale)")
ax.set_title("One 8-puzzle, solution at depth 12. All three return depth 12.",
             fontsize=10.5,color=PALETTE['ink'],pad=12)
ax.spines['left'].set_visible(False)
ax.tick_params(axis='y',length=0,labelsize=9)
fig.tight_layout()
save(fig,"f02_dominance.png")
