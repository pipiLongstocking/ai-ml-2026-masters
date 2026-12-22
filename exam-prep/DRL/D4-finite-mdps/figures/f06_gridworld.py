from _hdr import *
import numpy as np
use_house_style()
P=PALETTE
V=np.array([[3.3,8.8,4.4,5.3,1.5],[1.5,3.0,2.3,1.9,0.5],
            [0.1,0.7,0.7,0.4,-0.4],[-1.0,-0.4,-0.4,-0.6,-1.2],
            [-1.9,-1.3,-1.2,-1.4,-2.0]])
fig,axes=plt.subplots(1,2,figsize=(8.8,4.2))
ax=axes[0]
ax.set_xlim(-0.1,5.1); ax.set_ylim(-0.1,5.1); ax.axis("off"); ax.set_aspect("equal")
for r in range(5):
    for c in range(5):
        ax.add_patch(Rectangle((c,4-r),1,1,facecolor="white",edgecolor=P['grid'],lw=1.2))
for (r,c),lab,col in [((0,1),"A",P['red']),((4,1),"A'",P['red']),
                      ((0,3),"B",P['purple']),((2,3),"B'",P['purple'])]:
    ax.add_patch(Rectangle((c,4-r),1,1,facecolor=col,alpha=0.17,edgecolor=col,lw=2.0))
    ax.text(c+0.5,4-r+0.5,lab,ha="center",va="center",fontsize=15,
            color=col,fontweight="bold")
ax.annotate("",xy=(1.5,0.78),xytext=(1.5,4.22),
            arrowprops=dict(arrowstyle="-|>",color=P['red'],lw=2.0,
                            connectionstyle="arc3,rad=0.42",mutation_scale=15))
ax.text(2.55,2.5,"+10\nany action",ha="center",va="center",fontsize=9.5,
        color=P['red'],fontweight="bold")
ax.annotate("",xy=(3.5,2.78),xytext=(3.5,4.22),
            arrowprops=dict(arrowstyle="-|>",color=P['purple'],lw=2.0,
                            connectionstyle="arc3,rad=-0.4",mutation_scale=15))
ax.text(4.52,3.6,"+5\nany\naction",ha="center",va="center",fontsize=9.5,
        color=P['purple'],fontweight="bold")
ax.set_title("the two exceptional states",fontsize=11,color=P['ink'])
ax.text(2.5,-0.05,"all other moves: reward 0;  off the edge: reward $-1$, stay put",
        ha="center",va="top",fontsize=9,color=P['muted'])
ax=axes[1]
ax.set_xlim(-0.1,5.1); ax.set_ylim(-0.1,5.1); ax.axis("off"); ax.set_aspect("equal")
lo,hi=V.min(),V.max()
for r in range(5):
    for c in range(5):
        v=V[r,c]
        if v>=0: fc,al=P['green'],0.10+0.55*(v/hi)
        else:    fc,al=P['red'],0.10+0.55*(v/lo)
        ax.add_patch(Rectangle((c,4-r),1,1,facecolor=fc,alpha=al,edgecolor=P['grid'],lw=1.0))
        ax.text(c+0.5,4-r+0.5,f"{v:.1f}",ha="center",va="center",fontsize=11.5,
                color=P['ink'],fontweight="bold")
ax.add_patch(Rectangle((2,2),1,1,facecolor="none",edgecolor=P['blue'],lw=2.6,zorder=5))
ax.set_title(r"$v_\pi$ under the random policy, $\gamma=0.9$",fontsize=11,color=P['ink'])
ax.text(2.5,-0.05,"outlined cell is the worked interior case; the bottom rows are negative\n"
                  "because random movement often walks into the edge",
        ha="center",va="top",fontsize=9,color=P['muted'])
fig.tight_layout()
save(fig,"f06_gridworld.png")
