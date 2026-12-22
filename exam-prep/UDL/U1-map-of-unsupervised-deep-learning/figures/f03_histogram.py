from _hdr import *
use_house_style()
import matplotlib.pyplot as plt, numpy as np
fig,(a1,a2)=plt.subplots(1,2,figsize=(8.8,3.4))
rng=np.random.default_rng(3)
k=8
true=np.array([0.05,0.08,0.14,0.22,0.24,0.15,0.08,0.04])
for n,c,al in [(40,PALETTE['red'],0.9),(400,PALETTE['amber'],0.9),(8000,PALETTE['green'],0.9)]:
    s=rng.choice(k,size=n,p=true)
    est=np.bincount(s,minlength=k)/n
    a1.plot(range(k),est,'-o',ms=4,color=c,lw=1.7,label=f"n = {n}")
a1.plot(range(k),true,'--',color=PALETTE['ink'],lw=2,label="true $p$")
a1.set_xlabel("value"); a1.set_ylabel("probability")
a1.legend(frameon=False,fontsize=8.5)
a1.set_title("$k = 8$: counting works",fontsize=10)
ds=np.arange(1,25)
cells=np.array([2.0**d for d in ds])
need=cells*100
a2.semilogy(ds,cells,'-o',color=PALETTE['blue'],lw=2,label="cells = $2^d$")
a2.semilogy(ds,need,'-s',color=PALETTE['red'],lw=2,label="samples for 100 per cell")
a2.set_xlabel("number of binary pixels $d$")
a2.set_ylabel("count (log scale)")
a2.set_xticks([1,5,10,15,20,24])
a2.legend(frameon=False,fontsize=8.5,loc='lower right')
a2.set_title("and then it does not  ($28\\times28$ binary $\\Rightarrow 2^{784}$ cells)",fontsize=9.5)
a2.axhline(1.28e6,ls=':',lw=1.4,color=PALETTE['muted'])
a2.text(1.3,2.6e6,"all of ImageNet (1.28M)",fontsize=8.5,color=PALETTE['muted'])
a2.annotate("just 14 pixels, and you\nneed more than ImageNet",
            (14,need[13]),xytext=(-116,52),textcoords="offset points",
            fontsize=8.5,color=PALETTE['red'],ha='left',
            arrowprops=dict(arrowstyle='->',color=PALETTE['red'],lw=1.2))
a2.set_ylim(1,1e12)
save(fig,"f03_histogram")
