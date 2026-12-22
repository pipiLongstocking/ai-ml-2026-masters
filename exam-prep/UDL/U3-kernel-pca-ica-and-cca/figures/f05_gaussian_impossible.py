from _hdr import *
use_house_style()
import matplotlib.pyplot as plt, numpy as np
rng=np.random.default_rng(11); n=3000
G=rng.standard_normal((n,2))
U=rng.uniform(-np.sqrt(3),np.sqrt(3),(n,2))
fig,axs=plt.subplots(2,3,figsize=(8.8,5.4))
for row,(D,name,c) in enumerate([(G,"two GAUSSIANS",PALETTE['red']),
                                 (U,"two UNIFORMS",PALETTE['green'])]):
    for col,th in enumerate([0,25,45]):
        t=np.radians(th); R=np.array([[np.cos(t),-np.sin(t)],[np.sin(t),np.cos(t)]])
        Z=D@R.T
        ax=axs[row,col]
        ax.scatter(*Z.T,s=3,color=c,alpha=0.35)
        ax.set_aspect('equal'); ax.set_xticks([]); ax.set_yticks([])
        ax.set_xlim(-4.2,4.2); ax.set_ylim(-4.2,4.2)
        m22=(Z[:,0]**2*Z[:,1]**2).mean()-(Z[:,0]**2).mean()*(Z[:,1]**2).mean()
        ax.set_title(f"rotated ${th}^\\circ$",fontsize=9.5)
        ax.text(0.5,0.03,f"$E[x^2y^2]-E[x^2]E[y^2] = {m22:+.3f}$",
                transform=ax.transAxes,ha='center',fontsize=8.5,
                color=PALETTE['ink'])
    axs[row,0].set_ylabel(name,fontsize=10,color=c,fontweight='bold')
fig.text(0.5,0.515,"every rotation is identical — nothing to recover",
         ha='center',fontsize=10,color=PALETTE['red'],fontweight='bold')
fig.text(0.5,0.018,"the shape changes — and so does the statistic ICA maximizes",
         ha='center',fontsize=10,color=PALETTE['green'],fontweight='bold')
fig.subplots_adjust(hspace=0.42,bottom=0.09)
save(fig,"f05_gaussian_impossible")
