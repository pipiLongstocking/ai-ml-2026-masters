from _hdr import *
use_house_style()
import matplotlib.pyplot as plt, numpy as np
rng=np.random.default_rng(7); n=200
t=rng.uniform(0,2*np.pi,n)
inner=np.stack([np.cos(t[:100]),np.sin(t[:100])],1)+rng.normal(0,0.08,(100,2))
outer=np.stack([np.cos(t[100:])*3,np.sin(t[100:])*3],1)+rng.normal(0,0.14,(100,2))
X=np.vstack([inner,outer]); y=np.r_[np.zeros(100),np.ones(100)]
def kpca(X,g,k=2):
    D=((X[:,None,:]-X[None,:,:])**2).sum(-1); K=np.exp(-g*D)
    N=len(K); one=np.ones((N,N))/N
    Kc=K-one@K-K@one+one@K@one
    w,V=np.linalg.eigh(Kc); i=np.argsort(w)[::-1]; w=w[i]; V=V[:,i]
    A=V[:,:k]/np.sqrt(np.maximum(w[:k],1e-12))
    return Kc@A, w
fig,axs=plt.subplots(1,4,figsize=(9.6,3.3))
Xc=X-X.mean(0)
wl,Vl=np.linalg.eigh(np.cov(Xc.T)); il=np.argsort(wl)[::-1]
Z=Xc@Vl[:,il[:2]]
def sep(z): return abs(z[y==0].mean()-z[y==1].mean())/np.sqrt(z.var())
for ax,(ttl,Zp) in zip(axs,[("linear PCA",Z)]+
        [(f"RBF, $\\gamma={g}$",kpca(X,g)[0]) for g in (0.05,0.3,1.0)]):
    ax.scatter(Zp[y==0,0],Zp[y==0,1],s=9,color=PALETTE['blue'])
    ax.scatter(Zp[y==1,0],Zp[y==1,1],s=9,color=PALETTE['red'])
    ax.set_title(f"{ttl}\nsep $={sep(Zp[:,0]):.3f}$",fontsize=9)
    ax.set_xticks([]); ax.set_yticks([])
    ax.set_xlabel("component 1",fontsize=8)
axs[0].set_ylabel("component 2",fontsize=8)
fig.suptitle("the same data, four projections",
             fontsize=11,color=PALETTE['ink'],y=1.00)
fig.subplots_adjust(top=0.74)
save(fig,"f03_kpca")
