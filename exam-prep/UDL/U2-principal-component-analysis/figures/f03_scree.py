from _hdr import *
use_house_style()
import matplotlib.pyplot as plt, numpy as np
fig,(a1,a2)=plt.subplots(1,2,figsize=(8.8,3.5))
lam=np.array([10.,3.,1.])
names=["PC1","PC2","PC3"]
a1.bar(names,lam,color=[PALETTE['green'],PALETTE['blue'],PALETTE['muted']],width=0.6)
for i,v in enumerate(lam):
    a1.text(i,v+0.25,f"$\\lambda={v:.0f}$\n{100*v/14:.1f}%",ha='center',
            fontsize=9.5,color=PALETTE['ink'])
a1.set_ylabel("eigenvalue = variance along that axis")
a1.set_ylim(0,12.6)
a1.set_title("scree plot: $\\lambda = 10, 3, 1$   (trace $= 14$)",fontsize=10)
cum=np.cumsum(lam)/lam.sum()*100
a2.plot(range(1,4),cum,'-o',lw=2.4,ms=7,color=PALETTE['blue'])
for i,v in enumerate(cum):
    a2.annotate(f"{v:.1f}%",(i+1,v),xytext=(8,-13),textcoords="offset points",
                fontsize=9.5,color=PALETTE['blue'])
a2.axhline(90,ls='--',lw=1.5,color=PALETTE['amber'])
a2.text(1.06,91.4,"a 90% threshold",fontsize=9,color=PALETTE['amber'])
a2.axhline(95,ls=':',lw=1.5,color=PALETTE['red'])
a2.text(1.06,96.2,"a 95% threshold would force all three",fontsize=8.5,color=PALETTE['red'])
a2.set_xticks([1,2,3]); a2.set_xlabel("components kept $k$")
a2.set_ylabel("cumulative variance explained (%)")
a2.set_ylim(62,104)
a2.set_title("the threshold decides $k$, not the data",fontsize=10)
save(fig,"f03_scree")
