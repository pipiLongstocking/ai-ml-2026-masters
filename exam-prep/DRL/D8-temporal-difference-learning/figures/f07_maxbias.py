from _hdr import *
use_house_style()
import matplotlib.pyplot as plt, numpy as np
fig,(a1,a2)=plt.subplots(1,2,figsize=(8.8,3.5))
rng=np.random.default_rng(5)
for n,c in [(2,PALETTE['blue']),(5,PALETTE['amber']),(10,PALETTE['red'])]:
    sds=np.linspace(0.05,2.0,40); means=[]
    for sd in sds:
        e=rng.normal(0,sd,(40000,n))
        means.append(e.max(axis=1).mean())
    a1.plot(sds,means,lw=2,color=c,label=f"{n} actions")
a1.axhline(0,color=PALETTE['ink'],ls='--',lw=1.5)
a1.text(0.08,-0.26,"the TRUE maximum = 0",fontsize=9.5,color=PALETTE['ink'])
a1.set_ylim(-0.42,3.35)
a1.set_xlabel("noise in each estimate (std dev)")
a1.set_ylabel("$\\mathbb{E}[\\max_a \\hat{q}(a)]$")
a1.legend(frameon=False,fontsize=9)
a1.set_title("all true values are 0; every estimate is unbiased",fontsize=10)
a1.annotate("$1/\\sqrt{\\pi} = 0.564$",(1.0,0.564),textcoords="offset points",
            xytext=(-96,34),fontsize=9,color=PALETTE['blue'],
            arrowprops=dict(arrowstyle='->',color=PALETTE['blue'],lw=1.2))
e=np.array([0.6,-0.2])
a2.bar([0,1],[0,0],color=PALETTE['grid'],width=0.55,label="true $q(a) = 0$")
a2.bar([0,1],e,color=[PALETTE['red'],PALETTE['blue']],alpha=0.85,width=0.55)
a2.axhline(0,color=PALETTE['ink'],lw=1.4)
a2.plot([-0.4,0.4],[0.6,0.6],lw=2.6,color=PALETTE['red'])
a2.text(0.5,0.86,"the max used as a target: $0.6$",ha='center',fontsize=9.5,
        color=PALETTE['red'],fontweight='bold')
a2.text(1,-0.33,"$-0.2$",ha='center',fontsize=9.5,color=PALETTE['blue'])
a2.text(0.5,-0.72,"Both true values are 0.\nThe maximum PREFERENTIALLY picks\nwhichever error happened to be positive.",
        ha='center',fontsize=9,color=PALETTE['muted'])
a2.set_xticks([0,1]); a2.set_xticklabels(["$a_1$","$a_2$"])
a2.set_ylim(-1.1,1.0); a2.set_ylabel("estimate $\\hat{q}(a)$")
a2.set_title("one sample, two actions",fontsize=10)
save(fig,"f07_maxbias")
