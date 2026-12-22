from _hdr import *
import numpy as np
use_house_style()
fig,axes=plt.subplots(1,2,figsize=(8.8,3.3))
P=PALETTE
ax=axes[0]
k=np.arange(0,16)
for gam,c,lab in [(0.0,P['red'],r"$\gamma=0$"),(0.5,P['amber'],r"$\gamma=0.5$"),
                  (0.9,P['blue'],r"$\gamma=0.9$"),(0.99,P['green'],r"$\gamma=0.99$")]:
    ax.plot(k,gam**k,'o-',color=c,lw=1.8,ms=3.4,label=lab)
ax.set_xlabel("steps into the future, $k$"); ax.set_ylabel(r"weight $\gamma^k$ on $R_{t+k+1}$")
ax.set_title("how much a future reward counts",fontsize=10.5,color=P['ink'])
ax.legend(fontsize=8.5,frameon=False); ax.set_ylim(-0.05,1.05)
ax.grid(True,color=PALETTE['grid'],lw=0.6)
ax=axes[1]
R=[2,0,3,5]
gams=np.linspace(0,1,201)
G=[sum(r*g**i for i,r in enumerate(R)) for g in gams]
ax.plot(gams,G,color=P['blue'],lw=2.2)
for g,c in [(0.0,P['red']),(0.8,P['amber']),(1.0,P['green'])]:
    v=sum(r*g**i for i,r in enumerate(R))
    ax.plot([g],[v],'o',color=c,ms=7,zorder=5)
    ax.annotate(r"$\gamma=%g$"%g+"\n"+r"$G=%.2f$"%v,(g,v),
                textcoords="offset points",xytext=(-6 if g>0.5 else 8,-22 if g<0.5 else 8),
                fontsize=9,color=c,fontweight="bold",
                ha="right" if g>0.5 else "left")
ax.set_xlabel(r"discount factor $\gamma$"); ax.set_ylabel(r"return $G_t$")
ax.set_title("rewards $2,0,3,5$",fontsize=10.5,color=P['ink'])
ax.grid(True,color=PALETTE['grid'],lw=0.6); ax.set_ylim(0,11)
fig.tight_layout()
save(fig,"f04_discount.png")
