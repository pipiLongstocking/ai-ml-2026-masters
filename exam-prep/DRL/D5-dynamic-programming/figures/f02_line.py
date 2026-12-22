from _hdr import *
use_house_style()
fig,ax=plt.subplots(figsize=(8.6,2.9)); ax.set_xlim(0,10); ax.set_ylim(0,3.0); ax.axis("off")
P=PALETTE
cells=[("1",P['red'],"BAD\n$R=-1$"),("2",P['ink'],""),("3",P['blue'],"START"),
       ("4",P['ink'],""),("5",P['green'],"GOOD\n$R=+1$")]
for i,(lab,col,note) in enumerate(cells):
    x=1.4+i*1.5
    term = i in (0,4)
    ax.add_patch(Rectangle((x,1.25),1.2,0.9,facecolor=col if term else "white",
                           alpha=0.22 if term else 1.0,edgecolor=col,lw=2.2,zorder=3))
    ax.text(x+0.6,1.70,lab,ha="center",va="center",fontsize=14,color=col,
            fontweight="bold",zorder=4)
    if note: ax.text(x+0.6,1.08,note,ha="center",va="top",fontsize=8.5,color=col)
arrow(ax,(4.6,2.45),(3.3,2.45),P['purple'],1.8)
ax.text(3.95,2.60,"Left",ha="center",fontsize=10.5,color=P['purple'],fontweight="bold")
arrow(ax,(5.4,2.45),(6.7,2.45),P['purple'],1.8)
ax.text(6.05,2.60,"Right",ha="center",fontsize=10.5,color=P['purple'],fontweight="bold")
ax.text(5.0,0.55,"deterministic moves · all other rewards 0 · "
                 r"$\gamma = 1$ · three nonterminal states",
        ha="center",fontsize=9.5,color=P['muted'])
ax.text(5.0,0.18,"only states 2, 3 and 4 have values to compute",
        ha="center",fontsize=9.5,color=P['ink'],fontweight="bold")
save(fig,"f02_line.png")
