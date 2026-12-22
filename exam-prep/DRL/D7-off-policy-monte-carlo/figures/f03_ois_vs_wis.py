from _hdr import *
use_house_style()
import matplotlib.pyplot as plt
fig,ax=plt.subplots(figsize=(8.4,3.9))
G=[4.24,2.61,2.33]; W=[6.6667,0.1250,1.5000]
num=sum(w*g for w,g in zip(W,G)); ois=num/3; wis=num/sum(W)
ax.axhspan(min(G),max(G),color=PALETTE['fill'],zorder=0)
ax.text(2.0,1.95,"the observed returns live here",ha='center',va='center',
        fontsize=9.5,color=PALETTE['muted'],style='italic',zorder=3)
for i,(g,w) in enumerate(zip(G,W)):
    ax.plot([i+1],[g],'o',ms=9,color=PALETTE['blue'],zorder=4)
    ax.annotate(f"$G={g}$\n$\\rho={w:.4g}$",(i+1,g),textcoords="offset points",
                xytext=(0,13),ha='center',va='bottom',fontsize=8.5,color=PALETTE['ink'])
ax.axhline(wis,color=PALETTE['green'],lw=2.1,label=f"weighted IS = {wis:.4f}")
ax.axhline(ois,color=PALETTE['red'],lw=2.1,ls='--',label=f"ordinary IS = {ois:.4f}")
ax.annotate("",xy=(3.9,ois),xytext=(3.9,max(G)),
            arrowprops=dict(arrowstyle='<->',color=PALETTE['red'],lw=1.4))
ax.text(3.98,(ois+max(G))/2,"OIS is $6.5$ ABOVE\nevery return it averaged",
        fontsize=9,color=PALETTE['red'],va='center')
ax.set_xlim(0.4,5.6); ax.set_ylim(1.5,12.6)
ax.set_xticks([1,2,3]); ax.set_xticklabels(["episode 1","episode 2","episode 3"])
ax.set_ylabel("estimate of $v_\\pi(X)$")
ax.legend(loc='upper left',frameon=False,fontsize=9.5)
ax.set_title("Dividing by 3 instead of by $\\sum\\rho=8.29$ is the whole difference",
             fontsize=10.5,color=PALETTE['muted'])
save(fig,"f03_ois_vs_wis")
