from _hdr import *
use_house_style()
import matplotlib.pyplot as plt, numpy as np
rng=np.random.default_rng(11)
n=26
t=rng.normal(0,1,n)
X=np.stack([t*0.95+rng.normal(0,0.26,n), t*0.45+rng.normal(0,0.26,n)],1)
X-=X.mean(0)
S=np.cov(X.T); w,V=np.linalg.eigh(S); i=np.argsort(w)[::-1]; w=w[i]; V=V[:,i]
if V[0,0]<0: V[:,0]*=-1
u=V[:,0]
proj=(X@u)[:,None]*u[None,:]
fig,(a1,a2)=plt.subplots(1,2,figsize=(8.8,3.7))
for ax,title in [(a1,"MAXIMIZE the spread along the line"),
                 (a2,"MINIMIZE the distance to the line")]:
    ax.plot([-2.4*u[0],2.4*u[0]],[-2.4*u[1],2.4*u[1]],lw=2.4,color=PALETTE['green'])
    ax.scatter(X[:,0],X[:,1],s=22,color=PALETTE['muted'],zorder=3)
    ax.set_aspect('equal'); ax.set_title(title,fontsize=10)
    ax.set_xlim(-2.6,2.6); ax.set_ylim(-1.9,1.9)
a1.scatter(proj[:,0],proj[:,1],s=26,color=PALETTE['green'],zorder=4,marker='|')
for p in proj:
    a1.plot([0,p[0]],[0,p[1]],lw=0.8,color=PALETTE['green'],alpha=0.35)
for x,p in zip(X,proj):
    a2.plot([x[0],p[0]],[x[1],p[1]],lw=1.5,color=PALETTE['red'],alpha=0.85)
a2.scatter(proj[:,0],proj[:,1],s=18,color=PALETTE['green'],zorder=4)
spread=np.var(X@u); err=np.mean(((X-proj)**2).sum(1))
a1.text(0.5,0.035,f"variance along the line = {spread:.3f}",transform=a1.transAxes,
        ha='center',fontsize=9.5,color=PALETTE['green'],fontweight='bold')
a2.text(0.5,0.035,f"mean squared distance = {err:.3f}",transform=a2.transAxes,
        ha='center',fontsize=9.5,color=PALETTE['red'],fontweight='bold')
fig.suptitle(f"the same line: {spread:.3f} + {err:.3f} = {spread+err:.3f} = total variance",
             fontsize=10.5,color=PALETTE['ink'],y=1.0)
save(fig,"f02_two_views")
