from _hdr import *
use_house_style()
import matplotlib.pyplot as plt, numpy as np
rng=np.random.default_rng(3); n=1400
S=np.stack([rng.uniform(-1,1,n),rng.uniform(-1,1,n)],1)
A=np.array([[1.0,0.72],[0.45,1.0]])
X=S@A.T; X-=X.mean(0)
w,V=np.linalg.eigh(np.cov(X.T)); i=np.argsort(w)[::-1]; w=w[i]; V=V[:,i]
fig,(a1,a2)=plt.subplots(1,2,figsize=(8.8,4.0))
for ax in (a1,a2):
    ax.scatter(*X.T,s=5,color=PALETTE['muted'],alpha=0.5)
    ax.set_aspect('equal'); ax.set_xlabel("$x_1$"); ax.set_ylabel("$x_2$")
for k,(c,lab) in enumerate([(PALETTE['green'],'PC1'),(PALETTE['red'],'PC2')]):
    v=V[:,k]*np.sqrt(w[k])*2.4
    a1.annotate("",xy=v,xytext=(0,0),
                arrowprops=dict(arrowstyle='-|>',lw=2.6,color=c))
    a1.text(v[0]*1.14,v[1]*1.14,lab,fontsize=10.5,color=c,fontweight='bold',
            ha='center',va='center')
a1.set_title("PCA: orthogonal, and wrong here",fontsize=10)
for k,(c,lab) in enumerate([(PALETTE['blue'],'$a_1$'),(PALETTE['purple'],'$a_2$')]):
    v=A[:,k]/np.linalg.norm(A[:,k])*2.4
    a2.annotate("",xy=v,xytext=(0,0),
                arrowprops=dict(arrowstyle='-|>',lw=2.6,color=c))
    a2.text(v[0]*1.16,v[1]*1.16,lab,fontsize=11.5,color=c,fontweight='bold',
            ha='center',va='center')
ang=np.degrees(np.arccos(abs(A[:,0]@A[:,1]/(np.linalg.norm(A[:,0])*np.linalg.norm(A[:,1])))))
a2.set_title(f"ICA: non-orthogonal ({ang:.0f}$^\\circ$), and right",fontsize=10)
a1.text(0.5,0.02,"forced to be perpendicular,\nso it cuts across the corners",
        transform=a1.transAxes,ha='center',fontsize=9,color=PALETTE['red'])
a2.text(0.5,0.02,"free to follow the edges\nof the actual square",
        transform=a2.transAxes,ha='center',fontsize=9,color=PALETTE['blue'])
save(fig,"f04_pca_vs_ica")
