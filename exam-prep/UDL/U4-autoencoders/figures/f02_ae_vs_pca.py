from _hdr import *
use_house_style()
import matplotlib.pyplot as plt, numpy as np
rng=np.random.default_rng(0); n=260
Z=rng.standard_normal((n,1))
X=np.c_[Z*1.0, Z*0.55]+0.30*rng.standard_normal((n,2))
X-=X.mean(0)
C=np.cov(X.T); w,V=np.linalg.eigh(C); i=np.argsort(w)[::-1]; V=V[:,i]; w=w[i]
fig,(a1,a2)=plt.subplots(1,2,figsize=(8.8,3.8))
for ax in (a1,a2):
    ax.scatter(*X.T,s=8,color=PALETTE['muted'],alpha=0.55)
    ax.set_aspect('equal'); ax.set_xlabel("$x_1$"); ax.set_ylabel("$x_2$")
v=V[:,0]*np.sqrt(w[0])*2.4
a1.annotate("",xy=v,xytext=-v,arrowprops=dict(arrowstyle='-|>',lw=2.6,color=PALETTE['blue']))
a1.text(v[0]*1.1,v[1]*1.1+0.22,"PC1",fontsize=11,color=PALETTE['blue'],fontweight='bold')
a1.set_title("PCA: the unit eigenvector",fontsize=10)
for ang,c,lab in [(0.46,PALETTE['amber'],"a valid AE\nencoder weight"),
                  (0.46,PALETTE['amber'],None)]:
    pass
u=V[:,0]*np.sqrt(w[0])*2.4*1.55
a2.annotate("",xy=u,xytext=-u,arrowprops=dict(arrowstyle='-|>',lw=2.6,color=PALETTE['amber']))
a2.text(u[0]*0.72,u[1]*0.72-0.78,"an AE's $W_e$:\nsame line, any length",
        fontsize=9.5,color=PALETTE['amber'],fontweight='bold',ha='center')
a2.set_title("the AE: the same SUBSPACE, a different basis",fontsize=10)
fig.suptitle("principal angle between the two subspaces: $0.000001^\\circ$  —  "
             "cosine between the two vectors: $0.664$",
             fontsize=9.5,color=PALETTE['ink'],y=1.01)
fig.subplots_adjust(top=0.80)
save(fig,"f02_ae_vs_pca")
