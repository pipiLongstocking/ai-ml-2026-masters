exec(open("_hdr.py").read())
import numpy as np
P=PALETTE; rng=np.random.default_rng(3)
qs=np.array([0.4,1.5,-0.3,0.8,0.1]); k=5
fig,ax=plt.subplots(figsize=(9.4,4.2))
Q=np.full(k,5.0); N=np.zeros(k); hist=[Q.copy()]; picks=[]
for t in range(26):
    a=int(np.argmax(Q + rng.random(k)*1e-9*(Q==Q.max())))
    r=rng.normal(qs[a],1); N[a]+=1; Q[a]+=(r-Q[a])/N[a]
    picks.append(a); hist.append(Q.copy())
H=np.array(hist)
cols=[P['blue'],P['green'],P['red'],P['amber'],P['purple']]
for i in range(k):
    ax.plot(H[:,i],color=cols[i],lw=1.7,label=f"arm {i+1}  ($q_*$={qs[i]:+.1f})")
    ax.axhline(qs[i],color=cols[i],lw=1.0,ls=':',alpha=0.55)
ax.axhline(5.0,color=P['muted'],lw=1.1,ls='--')
ax.text(0.3,5.12,"$Q_1(a) = 5$ for every arm — wildly optimistic",
        fontsize=10,color=P['muted'])
ax.set_xlabel("step",fontsize=10.5); ax.set_ylabel("$Q(a)$",fontsize=10.5)
ax.set_title("Optimistic initialisation: greedy explores without any randomness",
             fontsize=12,color=P['ink'])
ax.legend(fontsize=8.5,frameon=False,loc='lower right',ncol=2)
ax.grid(color=P['grid'],lw=0.7,zorder=0); ax.set_axisbelow(True)
for s in ('top','right'): ax.spines[s].set_visible(False)
first=picks[:k+3]
ax.annotate("every arm is tried in the first few steps:\n"
            "arms "+" → ".join(str(p+1) for p in first[:7]),
    xy=(3,4.1),xytext=(7.5,3.0),fontsize=9,color=P['ink'],
    arrowprops=dict(arrowstyle='-|>',color=P['ink'],lw=1.1))
fig.tight_layout(); save(fig,"f06_optimistic.png")
print("first picks:",[p+1 for p in picks[:10]])
print("distinct arms in first 5 steps:",len(set(picks[:5])))
