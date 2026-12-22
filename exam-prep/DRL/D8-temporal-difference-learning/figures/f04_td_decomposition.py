from _hdr import *
use_house_style()
import matplotlib.pyplot as plt
fig,ax=plt.subplots(figsize=(8.6,3.8))
g=0.9; V=[2.0,3.0,1.0]; rw=[1,-2,5]
G=[0,0,0]; acc=0.0
for t in range(2,-1,-1): acc=g*acc+rw[t]; G[t]=acc
d=[rw[t]+g*(V[t+1] if t<2 else 0.0)-V[t] for t in range(3)]
parts=[d[0],g*d[1],g*g*d[2]]
labs=["$\\delta_0$","$\\gamma\\,\\delta_1$","$\\gamma^2\\delta_2$"]
run=0.0; lefts=[]
for p in parts: lefts.append(run); run+=p
total=G[0]-V[0]
for i,(p,l,lo) in enumerate(zip(parts,labs,lefts)):
    c=PALETTE['green'] if p>0 else PALETTE['red']
    bot=min(lo,lo+p)
    ax.bar([i],[abs(p)],bottom=[bot],color=c,alpha=0.88,width=0.56)
    ax.text(i,max(lo,lo+p)+0.22,f"{l}\n{p:+.3f}",ha='center',va='bottom',
            fontsize=10,color=c,fontweight='bold')
    if i<3: ax.plot([i+0.28,i+0.72],[lo+p,lo+p],lw=1.2,ls=':',color=PALETTE['muted'])
ax.bar([3],[total],color=PALETTE['blue'],alpha=0.9,width=0.56)
ax.text(3,total+0.22,f"$G_0-V(s_0)$\n{total:+.3f}",ha='center',va='bottom',
        fontsize=10,color=PALETTE['blue'],fontweight='bold')
ax.axhline(0,color=PALETTE['ink'],lw=1.3)
ax.axhline(total,ls='--',lw=1.3,color=PALETTE['blue'],alpha=0.6)
ax.set_xticks(range(4))
ax.set_xticklabels(["$\\delta_0 = +1.700$","$\\gamma\\delta_1 = -3.690$",
                    "$\\gamma^2\\delta_2 = +3.240$","their sum"])
ax.set_ylabel("running total")
ax.set_ylim(-3.1,3.1)
ax.set_title("$G_t - V(S_t) = \\sum_{k=t}^{T-1}\\gamma^{k-t}\\delta_k$ "
             "— exact, while $V$ is held fixed",fontsize=11,color=PALETTE['ink'])
ax.text(-0.42,-2.85,"the intermediate $V$ terms cancel in pairs, leaving only the rewards",
        fontsize=9,color=PALETTE['muted'],style='italic')
save(fig,"f04_td_decomposition")
