from _hdr import *
import numpy as np
fig, ax = plt.subplots(figsize=(7.4,3.6))
d=12
N=np.logspace(0.6,4.2,300)
def bstar(Nv,d):
    out=[]
    for n in Nv:
        lo,hi=1.0000001,1000.0
        for _ in range(100):
            m=(lo+hi)/2
            if sum(m**i for i in range(d+1))-(n+1)<0: lo=m
            else: hi=m
        out.append((lo+hi)/2)
    return np.array(out)
ax.plot(N,bstar(N,d),color=PALETTE['blue'],lw=2.2)
ax.set_xscale('log')
pts=[(1814,1.7405,"$h=0$",PALETTE['red'],0.085,0.055,'left'),
     (90,1.2900,"$h_1$",PALETTE['amber'],2.2,0.095,'left'),
     (36,1.1608,"$h_2$",PALETTE['green'],0.085,-0.115,'left')]
for n,b,lab,col,fx,dy,ha in pts:
    ax.plot([n],[b],'o',color=col,ms=9,zorder=5)
    ax.annotate(f"{lab}   $b^{{*}}={b:.2f}$",xy=(n,b),
                xytext=(n*fx,b+dy),fontsize=9.6,color=col,weight='bold',ha=ha)
ax.axhline(1.0,color=PALETTE['grid'],ls='--',lw=1.2)
ax.text(1.2e4,1.02,"$b^{*}=1$: straight to the answer",fontsize=8.4,
        color=PALETTE['muted'],ha='right')
ax.set_xlabel("nodes generated, $N$  (log scale),  solution at depth $d = 12$")
ax.set_ylabel("effective branching factor $b^{*}$")
ax.set_ylim(0.95,2.1)
ax.set_title("$N+1 = 1 + b^{*} + (b^{*})^2 + \\cdots + (b^{*})^d$",
             fontsize=11,color=PALETTE['ink'],pad=12)
fig.tight_layout()
save(fig,"f04_bstar.png")
