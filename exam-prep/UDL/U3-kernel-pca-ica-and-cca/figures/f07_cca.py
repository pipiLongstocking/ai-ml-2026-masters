from _hdr import *
use_house_style()
import matplotlib.pyplot as plt, numpy as np
r=np.random.default_rng(5); n=600
z1=r.standard_normal(n); z2=r.standard_normal(n)
X=np.stack([z1+0.3*r.standard_normal(n), -z1+0.5*z2+0.3*r.standard_normal(n),
            0.7*z2+0.4*r.standard_normal(n), r.standard_normal(n)],1)
Y=np.stack([2*z1+0.4*r.standard_normal(n), z2+0.3*r.standard_normal(n),
            r.standard_normal(n)],1)
X-=X.mean(0); Y-=Y.mean(0)
def invsqrt(M):
    w,V=np.linalg.eigh(M); return V@np.diag(w**-0.5)@V.T
Sxx=np.cov(X.T); Syy=np.cov(Y.T); Sxy=X.T@Y/(n-1)
M=invsqrt(Sxx)@Sxy@invsqrt(Syy)
U,sv,Vt=np.linalg.svd(M)
best=max(abs(np.corrcoef(X[:,i],Y[:,j])[0,1])
         for i in range(4) for j in range(3))
fig,(a1,a2)=plt.subplots(1,2,figsize=(8.8,3.7))
bi,bj=max(((i,j) for i in range(4) for j in range(3)),
          key=lambda p:abs(np.corrcoef(X[:,p[0]],Y[:,p[1]])[0,1]))
a1.scatter(X[:,bi],Y[:,bj],s=7,color=PALETTE['muted'],alpha=0.6)
a1.set_xlabel(f"best single feature of view X ($x_{bi+1}$)")
a1.set_ylabel(f"best single feature of view Y ($y_{bj+1}$)")
a1.set_title(f"best raw pair: $r = {best:.4f}$",fontsize=10)
u=X@(invsqrt(Sxx)@U[:,0]); v=Y@(invsqrt(Syy)@Vt[0])
a2.scatter(u,v,s=7,color=PALETTE['green'],alpha=0.6)
a2.set_xlabel("first canonical variate of X"); a2.set_ylabel("first canonical variate of Y")
a2.set_title(f"CCA's combination: $r = {sv[0]:.4f}$",fontsize=10)
for ax in (a1,a2):
    ax.set_aspect('auto')
fig.suptitle(f"canonical correlations: "
             f"{sv[0]:.4f}, {sv[1]:.4f}, {sv[2]:.4f}  —  the third is the noise pair",
             fontsize=10,color=PALETTE['ink'],y=1.00)
fig.subplots_adjust(top=0.80)
save(fig,"f07_cca")
