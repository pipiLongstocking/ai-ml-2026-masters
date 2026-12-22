from _hdr import *
use_house_style()
import matplotlib.pyplot as plt
fig,ax=plt.subplots(figsize=(8.6,3.9)); ax.axis('off')
ax.set_xlim(0,12); ax.set_ylim(-0.45,5.0)
specs=[("DP",PALETTE['blue'],0.3,"$\\mathbb{E}_\\pi[R_{t+1}+\\gamma V(S_{t+1})]$",
        "WIDE, shallow","needs the model"),
       ("MC",PALETTE['green'],4.2,"$G_t$","narrow, DEEP","needs a whole episode"),
       ("TD(0)",PALETTE['amber'],8.1,"$R_{t+1}+\\gamma V(S_{t+1})$",
        "narrow, shallow","needs ONE transition")]
for name,c,x,tgt,wd,need in specs:
    rbox(ax,x,4.0,3.5,0.72,name,c,fs=13)
    ax.text(x+1.75,3.55,tgt,ha='center',va='center',fontsize=10.5,color=PALETTE['ink'])
    ax.text(x+1.75,3.10,wd,ha='center',va='center',fontsize=9.5,color=c,fontweight='bold')
    ax.text(x+1.75,2.70,need,ha='center',va='center',fontsize=9,color=PALETTE['muted'])
# the backup diagrams
for name,c,x,_,_,_ in specs:
    cx=x+1.75
    ax.plot([cx],[2.10],'o',ms=8,color=c)
    if name=="DP":
        for dx in (-0.75,-0.25,0.25,0.75):
            ax.plot([cx,cx+dx],[2.10,1.35],lw=1.0,color=c,alpha=0.75)
            ax.plot([cx+dx],[1.35],'o',ms=5,color=c,alpha=0.75)
    elif name=="MC":
        ys=[2.10,1.60,1.10,0.60]
        for i in range(3):
            ax.plot([cx,cx],[ys[i],ys[i+1]],lw=1.2,color=c)
            ax.plot([cx],[ys[i+1]],'o',ms=5,color=c)
        ax.plot([cx],[0.28],marker='s',ms=7,color=c)
        ax.text(cx+0.35,0.28,"T",fontsize=9,color=c,va='center')
    else:
        ax.plot([cx,cx],[2.10,1.35],lw=1.6,color=c)
        ax.plot([cx],[1.35],'o',ms=6,color=c)
ax.text(2.05,0.70,"bootstraps",ha='center',fontsize=9.5,color=PALETTE['blue'])
ax.text(9.85,0.70,"bootstraps",ha='center',fontsize=9.5,color=PALETTE['amber'])
ax.text(5.95,-0.35,"does NOT bootstrap",ha='center',fontsize=9.5,color=PALETTE['green'])
ax.text(6.0,4.85,"TD is the only one that is BOTH sample-based and bootstrapping",
        ha='center',fontsize=10.5,color=PALETTE['ink'],fontweight='bold')
save(fig,"f01_three_targets")
