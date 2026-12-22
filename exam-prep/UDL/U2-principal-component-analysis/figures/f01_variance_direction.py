from _hdr import *
use_house_style()
import matplotlib.pyplot as plt, numpy as np
rng=np.random.default_rng(5)
n=180
t=rng.normal(0,1,n)
X=np.stack([t*0.95+rng.normal(0,0.22,n), t*0.48+rng.normal(0,0.22,n)],1)
X-=X.mean(0)
S=np.cov(X.T); w,V=np.linalg.eigh(S); i=np.argsort(w)[::-1]; w=w[i]; V=V[:,i]
if V[0,0]<0: V[:,0]*=-1
fig,(a1,a2)=plt.subplots(1,2,figsize=(8.8,3.7))
a1.scatter(X[:,0],X[:,1],s=10,color=PALETTE['muted'],alpha=0.6)
th=np.linspace(0,np.pi,220)
var=[np.var(X@np.array([np.cos(q),np.sin(q)])) for q in th]
for q,c,lab in [(np.arctan2(V[1,0],V[0,0]),PALETTE['green'],'PC1: most variance'),
                (np.arctan2(V[1,1],V[0,1]),PALETTE['red'],'PC2: least')]:
    d=np.array([np.cos(q),np.sin(q)])*2.3
    a1.plot([-d[0],d[0]],[-d[1],d[1]],lw=2.6,color=c,label=lab)
a1.set_aspect('equal'); a1.legend(frameon=False,fontsize=8.5,loc='upper left')
a1.set_title("the data and its two axes",fontsize=10)
a1.set_xlabel("$x_1$"); a1.set_ylabel("$x_2$")
a2.plot(np.degrees(th),var,lw=2.4,color=PALETTE['blue'])
qa=np.degrees(np.arctan2(V[1,0],V[0,0]))%180
qb=np.degrees(np.arctan2(V[1,1],V[0,1]))%180
a2.axvline(qa,color=PALETTE['green'],lw=2,ls='--')
a2.axvline(qb,color=PALETTE['red'],lw=2,ls='--')
a2.set_xlabel("direction angle (degrees)")
a2.set_ylabel("variance of the projection")
a2.set_title("variance as the direction turns",fontsize=10)
a2.annotate("PC1: the maximum",(qa,max(var)),xytext=(26,-6),
            textcoords="offset points",fontsize=9,color=PALETTE['green'],
            arrowprops=dict(arrowstyle='->',color=PALETTE['green'],lw=1.2))
a2.annotate("PC2: the minimum,\nand 90$^\\circ$ away",(qb,min(var)),xytext=(14,62),
            textcoords="offset points",fontsize=9,color=PALETTE['red'],
            arrowprops=dict(arrowstyle='->',color=PALETTE['red'],lw=1.2))
a2.set_ylim(min(var)-0.08*(max(var)-min(var)), max(var)*1.22)
save(fig,"f01_variance_direction")
