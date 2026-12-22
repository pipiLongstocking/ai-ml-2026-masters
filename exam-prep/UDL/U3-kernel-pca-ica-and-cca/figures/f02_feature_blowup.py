from _hdr import *
use_house_style()
import matplotlib.pyplot as plt, numpy as np
from math import comb
fig,ax=plt.subplots(figsize=(8.6,3.5))
degs=np.arange(1,11)
for d_in,c,mk in [(10,PALETTE['green'],'o'),(100,PALETTE['amber'],'s'),(784,PALETTE['red'],'^')]:
    dims=[comb(d_in+p-1,p) for p in degs]
    ax.semilogy(degs,dims,'-'+mk,lw=2.2,ms=5.5,color=c,label=f"input $d={d_in}$")
ax.axhline(1e9,ls=':',lw=1.5,color=PALETTE['muted'])
ax.text(1.1,1.6e9,"a billion numbers",fontsize=9,color=PALETTE['muted'])
ax.set_xlabel("polynomial degree $p$")
ax.set_ylabel("dimension of the feature space (log)")
ax.set_xticks(degs)
ax.legend(frameon=False,fontsize=9.5,loc='lower right')
ax.set_title("the feature space you never build",fontsize=10.5)
ax.annotate("degree 10 on a $100$-D input:\n$4.3\\times10^{13}$ features",
            (10,comb(109,10)),xytext=(-186,-30),textcoords="offset points",
            fontsize=9,color=PALETTE['amber'],
            arrowprops=dict(arrowstyle='->',color=PALETTE['amber'],lw=1.2))
ax.set_ylim(1,1e26)
save(fig,"f02_feature_blowup")
