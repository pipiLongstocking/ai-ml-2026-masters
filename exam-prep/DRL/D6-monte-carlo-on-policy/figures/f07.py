from _hdr import *
use_house_style()
import matplotlib.pyplot as plt, numpy as np
fig,ax=plt.subplots(figsize=(8.6,3.6))
P=PALETTE
eps=np.linspace(0,1,200)
for k,c,lab in [(2,P['blue'],'|A| = 2'),(3,P['green'],'|A| = 3'),(4,P['amber'],'|A| = 4')]:
    ax.plot(eps,1-eps+eps/k,color=c,lw=2.0,label=lab)
    ax.plot(eps,eps/k,color=c,lw=1.1,ls='--')
    ax.text(1.012,1-1+1/k,f"1/{k}",fontsize=7.6,color=c,va='center')
for e,k,c,xt,yt in [(0.2,2,P['blue'],0.37,1.045),(0.2,4,P['amber'],0.05,0.615),(0.3,3,P['green'],0.55,0.885)]:
    y=1-e+e/k
    ax.plot([e],[y],'o',color=c,ms=6,zorder=6)
    ax.annotate(f"$\\epsilon$={e}, |A|={k}:  greedy {y:.2f},  others {e/k:.2f}",
                xy=(e,y),xytext=(xt,yt),fontsize=7.9,color=c,
                arrowprops=dict(arrowstyle='-',color=c,lw=0.8,shrinkA=0,shrinkB=3))
ax.set_xlabel(r"$\epsilon$"); ax.set_ylabel("probability")
ax.set_xlim(0,1.0); ax.set_ylim(0,1.10)
ax.legend(fontsize=8.5,loc='center left',bbox_to_anchor=(0.012,0.30),frameon=False)
ax.set_title(r"$\epsilon$-greedy: solid = the greedy action, dashed = each other action",
             fontsize=10,color=P['ink'])
ax.text(0.5,-0.21,r"Every solid line ENDS at $1/|A|$, where the greedy action has become just another action. "
                  r"It never falls to $1-\epsilon$, because the greedy action also collects its own $\epsilon/|A|$ share.",
        transform=ax.transAxes,ha='center',fontsize=8.0,color=P['muted'],style='italic')
save(fig,"f07_epsilon")
