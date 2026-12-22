from _hdr import *
use_house_style()
fig,ax=plt.subplots(figsize=(8.6,3.8)); ax.set_xlim(0,10); ax.set_ylim(0,4.1); ax.axis("off")
P=PALETTE
# bandit
ax.text(1.65,3.82,"BANDIT",ha="center",fontsize=11.5,color=P['blue'],fontweight="bold")
for i in range(4):
    y=2.9-i*0.62
    ax.add_patch(Circle((0.95,y),0.17,facecolor="white",edgecolor=P['blue'],lw=1.8,zorder=3))
    ax.text(0.95,y,"s",ha="center",va="center",fontsize=8,color=P['blue'])
    arrow(ax,(1.14,y),(2.2,y),P['muted'],1.1)
    ax.text(2.42,y,r"$R$",ha="center",va="center",fontsize=9.5,color=P['amber'])
ax.text(1.65,0.46,"the same situation,\nover and over",ha="center",va="top",
        fontsize=9,color=P['muted'])
# contextual
ax.text(5.0,3.82,"CONTEXTUAL BANDIT",ha="center",fontsize=11.5,color=P['purple'],fontweight="bold")
for i,lab in enumerate(["$x_1$","$x_2$","$x_3$","$x_4$"]):
    y=2.9-i*0.62
    ax.add_patch(Circle((4.3,y),0.17,facecolor="white",edgecolor=P['purple'],lw=1.8,zorder=3))
    ax.text(4.3,y,lab,ha="center",va="center",fontsize=7.5,color=P['purple'])
    arrow(ax,(4.49,y),(5.55,y),P['muted'],1.1)
    ax.text(5.77,y,r"$R$",ha="center",va="center",fontsize=9.5,color=P['amber'])
ax.text(5.0,0.46,"different situations — but YOUR action\ndoes not pick the next one",
        ha="center",va="top",fontsize=9,color=P['muted'])
# full RL
ax.text(8.35,3.82,"FULL RL",ha="center",fontsize=11.5,color=P['green'],fontweight="bold")
pos=[(7.55,2.9),(8.9,2.6),(7.8,1.75),(9.0,1.35)]
for i,(x,y) in enumerate(pos):
    ax.add_patch(Circle((x,y),0.19,facecolor="white",edgecolor=P['green'],lw=1.8,zorder=3))
    ax.text(x,y,r"$s_%d$"%(i+1),ha="center",va="center",fontsize=8,color=P['green'])
for a,b in [(0,1),(0,2),(1,3),(2,3),(2,1)]:
    ax.annotate("",xy=pos[b],xytext=pos[a],
                arrowprops=dict(arrowstyle="-|>",color=P['green'],lw=1.2,
                                shrinkA=12,shrinkB=12,mutation_scale=11,
                                connectionstyle="arc3,rad=0.2"))
ax.text(8.35,0.46,"your action decides WHICH\nsituation comes next",ha="center",va="top",
        fontsize=9,color=P['muted'])
for x in (3.3,6.65):
    ax.plot([x,x],[0.2,3.6],color=P['grid'],lw=1.1,ls=(0,(3,3)))
save(fig,"f09_bandit_vs_mdp.png")
