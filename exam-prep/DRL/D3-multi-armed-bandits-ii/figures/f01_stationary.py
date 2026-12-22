exec(open("_hdr.py").read())
import numpy as np
P=PALETTE; rng=np.random.default_rng(12)
fig,(a1,a2)=plt.subplots(1,2,figsize=(9.6,3.7),sharey=True)
T=600; t=np.arange(T)
for ax,title,drift in [(a1,"STATIONARY  — $q_*$ fixed",False),
                       (a2,"NONSTATIONARY  — $q_*$ drifts",True)]:
    for i,(q0,c) in enumerate([(1.4,P['green']),(0.6,P['blue']),(-0.3,P['amber'])]):
        if drift:
            w=np.cumsum(rng.normal(0,0.035,T)); q=q0+w-w[0]
        else:
            q=np.full(T,q0)
        r=q+rng.normal(0,1,T)
        ax.scatter(t[::6],r[::6],s=2.5,alpha=0.17,color=c,zorder=2)
        ax.plot(t,q,color=c,lw=2.4,zorder=4)
    ax.set_title(title,fontsize=11,color=P['ink'])
    ax.set_xlabel("step",fontsize=10.5)
    ax.grid(color=P['grid'],lw=0.7,zorder=0); ax.set_axisbelow(True)
    for s in ('top','right'): ax.spines[s].set_visible(False)
a1.set_ylabel("reward",fontsize=10.5)
a1.text(20,-3.4,"the averages converge,\nand converging is enough",fontsize=9.5,
        color=P['muted'])
a2.text(20,-3.4,"an average over ALL history\ndescribes an arm that no\nlonger exists",
        fontsize=9.5,color=P['red'])
fig.tight_layout(); save(fig,"f01_stationary.png")
