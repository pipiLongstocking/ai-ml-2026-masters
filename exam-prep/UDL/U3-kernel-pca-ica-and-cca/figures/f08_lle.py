from _hdr import *
use_house_style()
import matplotlib.pyplot as plt, numpy as np
from mpl_toolkits.mplot3d import Axes3D  # noqa
r=np.random.default_rng(1); N=700
t=1.5*np.pi*(1+2*r.random(N)); hgt=21*r.random(N)
SR=np.stack([t*np.cos(t),hgt,t*np.sin(t)],1)
def lle(Xd,k,reg=1e-3,d=2):
    n=len(Xd); D=((Xd[:,None,:]-Xd[None,:,:])**2).sum(-1); np.fill_diagonal(D,np.inf)
    nb=np.argsort(D,1)[:,:k]; W=np.zeros((n,n))
    for i in range(n):
        Z=Xd[nb[i]]-Xd[i]; G=Z@Z.T; G=G+np.eye(k)*reg*np.trace(G)
        wg=np.linalg.solve(G,np.ones(k)); wg/=wg.sum(); W[i,nb[i]]=wg
    Mm=np.eye(n)-W; Mm=Mm.T@Mm
    wv,V=np.linalg.eigh(Mm); idx=np.argsort(wv)[1:d+1]
    return V[:,idx]
fig=plt.figure(figsize=(9.4,3.2))
ax0=fig.add_subplot(141,projection='3d')
ax0.scatter(SR[:,0],SR[:,1],SR[:,2],c=t,cmap='viridis',s=5)
ax0.set_title("the swiss roll",fontsize=9.5)
ax0.set_xticks([]);ax0.set_yticks([]);ax0.set_zticks([])
ax0.view_init(12,-72)
Xc=SR-SR.mean(0)
wp,Vp=np.linalg.eigh(np.cov(Xc.T)); ip=np.argsort(wp)[::-1]
P=Xc@Vp[:,ip[:2]]
ax1=fig.add_subplot(142)
ax1.scatter(P[:,0],P[:,1],c=t,cmap='viridis',s=5)
ax1.set_title("linear PCA\n(a shadow)",fontsize=9.5)
for k,pos in ((8,143),(40,144)):
    E=lle(SR,k)
    ax=fig.add_subplot(pos)
    ax.scatter(E[:,0],E[:,1],c=t,cmap='viridis',s=5)
    ax.set_title(f"LLE, $k={k}$\n{'unrolled' if k==8 else 'short-circuited'}",
                 fontsize=9.5)
for ax in fig.axes[1:]:
    ax.set_xticks([]); ax.set_yticks([])
fig.text(0.5,0.015,"colour is position ALONG the roll — a good embedding keeps it ordered",
         ha='center',fontsize=9,color=PALETTE['muted'],style='italic')
fig.subplots_adjust(bottom=0.14,wspace=0.16)
save(fig,"f08_lle")
