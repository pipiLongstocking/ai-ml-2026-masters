exec(open("_hdr.py").read())
import numpy as np
P=PALETTE
def run(eps,runs=2000,steps=1000,seed=1):
    rng=np.random.default_rng(seed)
    qs=rng.normal(0,1,(runs,10)); best=qs.argmax(1)
    Q=np.zeros((runs,10)); N=np.zeros((runs,10)); R=np.zeros(steps); O=np.zeros(steps)
    ar=np.arange(runs)
    for t in range(steps):
        # random tie-breaking, as in Sutton & Barto; plain argmax would always
        # take the lowest index and act like a mild optimistic initialisation
        a=(Q+rng.random((runs,10))*1e-12*(Q==Q.max(1,keepdims=True))).argmax(1)
        if eps>0:
            m=rng.random(runs)<eps
            a=np.where(m,rng.integers(0,10,runs),a)
        r=rng.normal(qs[ar,a],1)
        N[ar,a]+=1; Q[ar,a]+=(r-Q[ar,a])/N[ar,a]
        R[t]=r.mean(); O[t]=(a==best).mean()*100
    return R,O
fig,(a1,a2)=plt.subplots(1,2,figsize=(9.8,3.9))
for eps,c,lbl in [(0.0,P['green'],"greedy  ($\\epsilon=0$)"),
                  (0.01,P['red'],"$\\epsilon=0.01$"),
                  (0.1,P['blue'],"$\\epsilon=0.1$")]:
    R,O=run(eps)
    a1.plot(R,color=c,lw=1.3,label=lbl); a2.plot(O,color=c,lw=1.3,label=lbl)
a1.set_xlabel("steps",fontsize=10.5); a1.set_ylabel("average reward",fontsize=10.5)
a2.set_xlabel("steps",fontsize=10.5); a2.set_ylabel("% optimal action",fontsize=10.5)
a2.set_ylim(0,100)
a1.set_title("average reward",fontsize=11,color=P['ink'])
a2.set_title("how often the best arm is chosen",fontsize=11,color=P['ink'])
for ax in (a1,a2):
    ax.legend(fontsize=9,frameon=False,loc='lower right')
    ax.grid(color=P['grid'],lw=0.7,zorder=0); ax.set_axisbelow(True)
    for s in ('top','right'): ax.spines[s].set_visible(False)
a1.annotate("greedy climbs fast…",xy=(120,1.02),xytext=(300,0.62),fontsize=9,
    color=P['green'],arrowprops=dict(arrowstyle='-|>',color=P['green'],lw=1.2))
a1.annotate("…then stops",xy=(800,1.06),xytext=(430,0.78),fontsize=9,
    color=P['green'],arrowprops=dict(arrowstyle='-|>',color=P['green'],lw=1.2))
a2.annotate("$\\epsilon=0.01$ still rising\nat step 1000",xy=(980,59),xytext=(430,25),
    fontsize=9,color=P['red'],arrowprops=dict(arrowstyle='-|>',color=P['red'],lw=1.2))
fig.tight_layout(); save(fig,"f08_curves.png")
