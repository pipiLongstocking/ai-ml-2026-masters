from _hdr import *
use_house_style()
fig,axes=plt.subplots(1,2,figsize=(8.8,3.9))
P=PALETTE
def node(ax,x,y,kind,col,r=0.16):
    if kind=="s": ax.add_patch(Circle((x,y),r,facecolor="white",edgecolor=col,lw=2.0,zorder=3))
    else: ax.add_patch(Circle((x,y),r*0.62,facecolor=col,edgecolor=col,lw=1.6,zorder=3))
def arc(ax,p0,p1,c,lw=1.5):
    ax.annotate("",xy=p1,xytext=p0,arrowprops=dict(arrowstyle="-",color=c,lw=lw),zorder=1)

for ax,tit,maxlbl in [(axes[0],r"backup for $v_\pi(s)$","average"),
                      (axes[1],r"backup for $v_*(s)$","max")]:
    ax.set_xlim(-1.5,1.5); ax.set_ylim(-0.3,2.5); ax.axis("off")
    node(ax,0,2.1,"s",P['green'])
    ax.text(0,2.38,r"$s$",ha="center",fontsize=12,color=P['ink'])
    for dx in (-0.7,0.7):
        arc(ax,(0,2.1),(dx,1.35),P['muted'])
        node(ax,dx,1.35,"a",P['blue'])
        for dx2 in (-0.3,0.3):
            arc(ax,(dx,1.35),(dx+dx2,0.5),P['muted'],1.1)
            node(ax,dx+dx2,0.5,"s",P['green'],0.12)
    ax.text(-1.32,1.72,maxlbl,fontsize=10,color=P['red'] if maxlbl=="max" else P['blue'],
            fontweight="bold",ha="left")
    if maxlbl=="max":
        ax.annotate("",xy=(0.55,1.52),xytext=(-0.55,1.52),
                    arrowprops=dict(arrowstyle="-",color=P['red'],lw=1.6,
                                    connectionstyle="arc3,rad=-0.4"))
    ax.text(1.38,0.95,"average\n(dynamics)",fontsize=9,color=P['green'],ha="right")
    ax.set_title(tit,fontsize=11.5,color=P['ink'])
fig.text(0.5,0.045,"hollow = state node    solid = action node    "
                   "the ONLY difference is average-over-actions vs max-over-actions",
         ha="center",fontsize=9,color=P['muted'])
fig.tight_layout(rect=(0,0.06,1,1))
save(fig,"f05_backup.png")
