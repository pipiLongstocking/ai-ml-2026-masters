from _hdr import *
import numpy as np
use_house_style()
P=PALETTE
def sweeps(pL,n=12):
    V={1:0.,2:0.,3:0.,4:0.,5:0.}; out=[(0.,0.,0.)]
    pR=1-pL
    for _ in range(n):
        src=dict(V)
        for s in (2,3,4):
            t=0.
            for p,ns in ((pL,s-1),(pR,s+1)):
                r=-1. if ns==1 else (1. if ns==5 else 0.)
                t+=p*(r+(0. if ns in (1,5) else src[ns]))
            V[s]=t
        out.append((V[2],V[3],V[4]))
    return out
fig,axes=plt.subplots(1,3,figsize=(9.0,3.3),sharey=True)
for ax,(pL,name) in zip(axes,[(0.8,r"A: $\pi(L)=0.8$"),(0.5,r"B: $\pi(L)=0.5$"),
                              (0.2,r"C: $\pi(L)=0.2$")]):
    H=sweeps(pL)
    for j,(lab,col) in enumerate([("$V(2)$",P['red']),("$V(3)$",P['blue']),
                                  ("$V(4)$",P['green'])]):
        ax.plot(range(len(H)),[h[j] for h in H],'o-',color=col,lw=1.8,ms=3.2,label=lab)
    ax.axhline(0,color=P['grid'],lw=0.9)
    ax.axvline(4,color=P['muted'],lw=0.9,ls=(0,(3,3)))
    ax.set_title(name,fontsize=10.5,color=P['ink'])
    ax.set_xlabel("sweep"); ax.grid(True,color=P['grid'],lw=0.5)
    ax.set_xlim(0,12); ax.set_ylim(-1.05,1.05)
axes[0].set_ylabel("value")
axes[0].legend(fontsize=8,frameon=False,loc="lower left")
axes[1].text(6,0.08,"already exact\nafter 1 sweep",fontsize=8.5,color=P['blue'],ha="center")
fig.text(0.5,0.015,"the dashed line is sweep 4, where the notes stop. "
                   "B is symmetric and converges immediately; A and C are still moving.",
         ha="center",fontsize=9,color=P['muted'])
fig.tight_layout(rect=(0,0.055,1,1))
save(fig,"f03_sweeps.png")
