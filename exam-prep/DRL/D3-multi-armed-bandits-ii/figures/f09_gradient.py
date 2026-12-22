exec(open("_hdr.py").read())
import numpy as np
P=PALETTE
fig,(a1,a2)=plt.subplots(1,2,figsize=(9.8,3.8))
# case 1: reward above baseline
pi1=np.array([1/3,1/3,1/3]); al=0.1; d1=1.0; A1=1
dH1=np.where(np.arange(3)==A1, al*d1*(1-pi1), -al*d1*pi1)
# case 2: reward below baseline
pi2=np.array([0.5,0.3,0.2]); d2=-0.6; A2=0
dH2=np.where(np.arange(3)==A2, al*d2*(1-pi2), -al*d2*pi2)
for ax,pi,dH,A,d,ttl in [(a1,pi1,dH1,A1,d1,"$R_t - \\bar{R}_t = +1.0$  (above baseline)"),
                         (a2,pi2,dH2,A2,d2,"$R_t - \\bar{R}_t = -0.6$  (below baseline)")]:
    x=np.arange(3)
    cols=[P['green'] if v>0 else P['red'] for v in dH]
    ax.bar(x,dH,color=cols,width=0.56,zorder=3)
    for i,v in enumerate(dH):
        ax.text(i,v+(0.004 if v>=0 else -0.009),f"{v:+.4f}",ha='center',
                fontsize=9.5,color=cols[i],
                va='bottom' if v>=0 else 'top')
        ax.text(i,-0.098,f"$\\pi={pi[i]:.2f}$",ha='center',fontsize=9,color=P['muted'])
    ax.axhline(0,color=P['ink'],lw=1.0)
    ax.bar([A],[dH[A]],color='none',edgecolor=P['ink'],lw=2.0,width=0.56,zorder=5)
    ax.set_xticks(x); ax.set_xticklabels(["$a_1$","$a_2$","$a_3$"],fontsize=11)
    ax.set_ylim(-0.11,0.095)
    ax.set_title(ttl,fontsize=10.5,color=P['ink'])
    ax.grid(axis='y',color=P['grid'],lw=0.7,zorder=0); ax.set_axisbelow(True)
    for s in ('top','right'): ax.spines[s].set_visible(False)
    ax.text(1,0.082,f"sum of changes = {dH.sum():+.1e}",ha='center',fontsize=9,
            color=P['purple'],style='italic')
a1.set_ylabel("$\\Delta H(a)$",fontsize=10.5)
a1.text(1,-0.072,"selected arm boxed",ha='center',fontsize=9,color=P['ink'])
a2.text(1,-0.072,"selected arm boxed",ha='center',fontsize=9,color=P['ink'])
fig.tight_layout(); save(fig,"f09_gradient.png")
print("case1 dH:",np.round(dH1,4),"sum",round(dH1.sum(),12))
print("case2 dH:",np.round(dH2,4),"sum",round(dH2.sum(),12))
