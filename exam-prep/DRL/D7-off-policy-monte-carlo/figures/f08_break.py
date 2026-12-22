from _hdr import *
use_house_style()
import matplotlib.pyplot as plt
fig,ax=plt.subplots(figsize=(8.6,3.5)); ax.axis('off')
ax.set_xlim(0,11); ax.set_ylim(0,3.8)
seq=[("$x$","R,0"),("$y$","L,0"),("$x$","R,0"),("$y$","R,0"),("$z$","Exit,+10")]
upd=[False,False,True,True,True]
for i,(s,lab) in enumerate(seq):
    x=0.75+i*2.0
    c=PALETTE['green'] if upd[i] else PALETTE['muted']
    circ=Circle((x,2.55),0.34,fill=False,ec=c,lw=2.2); ax.add_patch(circ)
    ax.text(x,2.55,s,ha='center',va='center',fontsize=12,fontweight='bold',color=c)
    ax.text(x,3.18,f"$t={i}$",ha='center',va='center',fontsize=9,color=PALETTE['muted'])
    if i<4:
        arrow(ax,(x+0.37,2.55),(x+1.61,2.55),PALETTE['muted'],1.2,'-|>')
        ax.text(x+1.0,2.86,lab,ha='center',va='center',fontsize=9,color=PALETTE['ink'])
    else:
        ax.text(x+1.0,2.86,lab,ha='center',va='center',fontsize=9,color=PALETTE['ink'])
ax.plot([3.55,3.55],[1.75,3.4],lw=2.4,color=PALETTE['red'],ls='--')
ax.text(3.45,1.45,"the backward pass STOPS here",ha='center',va='center',
        fontsize=10,color=PALETTE['red'],fontweight='bold')
ax.text(8.0,1.95,"updated: $(z,\\mathrm{Exit})$, $(y,R)$, $(x,R)$",
        ha='center',va='center',fontsize=10,color=PALETTE['green'])
ax.text(8.0,1.55,"then $(y,L)$ is updated too — with $W=1.5625$",
        ha='center',va='center',fontsize=9.5,color=PALETTE['amber'])
ax.text(5.5,0.92,"$A_1 = L \\neq \\pi(y) = R$,  so $\\pi(A_1|S_1)=0$",
        ha='center',va='center',fontsize=11,color=PALETTE['ink'])
ax.text(5.5,0.48,"Every earlier ratio would CONTAIN that zero. Breaking is exact, not a heuristic.",
        ha='center',va='center',fontsize=9.5,color=PALETTE['muted'],style='italic')
ax.text(5.5,0.10,"the $(x,R)$ at $t=0$ gets nothing from this episode",
        ha='center',va='center',fontsize=9.5,color=PALETTE['red'])
save(fig,"f08_break")
