from _hdr import *
use_house_style()
import matplotlib.pyplot as plt, numpy as np
from math import comb
fig,(a1,a2)=plt.subplots(1,2,figsize=(8.8,3.6))
rng=np.random.default_rng(7); n=200
t=rng.uniform(0,2*np.pi,n)
inner=np.stack([np.cos(t[:100]),np.sin(t[:100])],1)+rng.normal(0,0.08,(100,2))
outer=np.stack([np.cos(t[100:])*3,np.sin(t[100:])*3],1)+rng.normal(0,0.14,(100,2))
a1.scatter(*inner.T,s=12,color=PALETTE['blue'],label="class A")
a1.scatter(*outer.T,s=12,color=PALETTE['red'],label="class B")
a1.set_aspect('equal'); a1.legend(frameon=False,fontsize=9)
a1.set_title("in the original plane: no line works",fontsize=10)
a1.set_xlabel("$x_1$"); a1.set_ylabel("$x_2$")
X=np.vstack([inner,outer])
rad=(X**2).sum(1)
y=np.r_[np.zeros(100),np.ones(100)]
a2.scatter(X[y==0,0],rad[y==0],s=12,color=PALETTE['blue'])
a2.scatter(X[y==1,0],rad[y==1],s=12,color=PALETTE['red'])
thr=(rad[y==0].max()+rad[y==1].min())/2
a2.axhline(thr,ls='--',lw=2,color=PALETTE['green'])
a2.text(0.02,0.52,f"a single threshold at ${thr:.1f}$\nseparates them perfectly",
        transform=a2.transAxes,fontsize=9.5,color=PALETTE['green'],fontweight='bold')
a2.set_xlabel("$x_1$"); a2.set_ylabel("$x_1^2 + x_2^2$")
a2.set_title("add one feature: a line works",fontsize=10)
save(fig,"f01_kernel_trick")
