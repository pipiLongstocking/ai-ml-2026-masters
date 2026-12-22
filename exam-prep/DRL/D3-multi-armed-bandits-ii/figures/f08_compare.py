exec(open("_hdr.py").read())
import numpy as np, math
P=PALETTE
def run(kind,eps=0.0,q0=0.0,alpha=None,c=None,runs=1500,steps=1000,seed=9):
    rng=np.random.default_rng(seed)
    qs=rng.normal(0,1,(runs,10)); best=qs.argmax(1)
    Q=np.full((runs,10),float(q0)); N=np.zeros((runs,10))
    O=np.zeros(steps); ar=np.arange(runs)
    for t in range(steps):
        if c is not None:
            with np.errstate(divide='ignore',invalid='ignore'):
                bon=c*np.sqrt(np.log(t+1)/N)
            bon[N==0]=1e9
            a=(Q+bon).argmax(1)
        else:
            a=(Q+rng.random((runs,10))*1e-12*(Q==Q.max(1,keepdims=True))).argmax(1)
            if eps>0:
                m=rng.random(runs)<eps
                a=np.where(m,rng.integers(0,10,runs),a)
        r=rng.normal(qs[ar,a],1); N[ar,a]+=1
        st=alpha if alpha else 1/N[ar,a]
        Q[ar,a]+=st*(r-Q[ar,a])
        O[t]=(a==best).mean()*100
    return O
cfg=[("realistic greedy, $Q_1=0$,\n$\\epsilon=0.1$",dict(eps=0.1,alpha=0.1),P['blue']),
     ("optimistic greedy,\n$Q_1=5$, $\\epsilon=0$",dict(eps=0.0,q0=5.0,alpha=0.1),P['green']),
     ("UCB, $c=2$",dict(c=2.0),P['amber'])]
fig,ax=plt.subplots(figsize=(9.4,4.1))
res={}
for lbl,kw,col in cfg:
    O=run(None,**kw); res[lbl]=O
    ax.plot(O,lw=1.5,color=col,label=lbl)
ax.set_xlabel("steps",fontsize=10.5); ax.set_ylabel("% optimal action",fontsize=10.5)
ax.set_ylim(0,100)
ax.set_title("Three ways to explore, on the 10-armed testbed",fontsize=12,color=P['ink'])
ax.legend(fontsize=9,frameon=False,loc='lower right')
ax.grid(color=P['grid'],lw=0.7,zorder=0); ax.set_axisbelow(True)
for s in ('top','right'): ax.spines[s].set_visible(False)
opt=res[cfg[1][0]]
ax.annotate("the optimistic spike: it cycles through\nall ten arms, so early on it is WORSE",
    xy=(14,opt[13]),xytext=(150,16),fontsize=9,color=P['green'],
    arrowprops=dict(arrowstyle='-|>',color=P['green'],lw=1.2))
fig.tight_layout(); save(fig,"f08_compare.png")
for lbl,kw,col in cfg:
    O=res[lbl]
    print(f"  {lbl[:28]:30s} s20={O[19]:5.1f}  s100={O[99]:5.1f}  s500={O[499]:5.1f}  s1000={O[-1]:5.1f}")
