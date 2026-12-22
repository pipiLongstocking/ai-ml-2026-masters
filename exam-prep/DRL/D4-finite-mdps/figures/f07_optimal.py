from _hdr import *
import numpy as np
use_house_style()
P=PALETTE
N,g=5,0.9
A,Ap,B,Bp=(0,1),(4,1),(0,3),(2,3)
def step(r,c,d):
    if (r,c)==A: return Ap[0],Ap[1],10.0
    if (r,c)==B: return Bp[0],Bp[1],5.0
    nr,nc=r+d[0],c+d[1]
    if not(0<=nr<N and 0<=nc<N): return r,c,-1.0
    return nr,nc,0.0
D=[(-1,0),(1,0),(0,1),(0,-1)]
V=np.zeros((N,N))
for _ in range(3000):
    nv=np.array([[max(rw+g*V[a,b] for a,b,rw in (step(r,c,d) for d in D))
                  for c in range(N)] for r in range(N)])
    if np.abs(nv-V).max()<1e-12: V=nv; break
    V=nv
fig,axes=plt.subplots(1,2,figsize=(8.8,4.2))
Vr=np.array([[3.3,8.8,4.4,5.3,1.5],[1.5,3.0,2.3,1.9,0.5],
             [0.1,0.7,0.7,0.4,-0.4],[-1.0,-0.4,-0.4,-0.6,-1.2],
             [-1.9,-1.3,-1.2,-1.4,-2.0]])
for ax,M,tit in [(axes[0],Vr,r"$v_\pi$  —  random policy"),
                 (axes[1],V,r"$v_*$  —  optimal policy")]:
    ax.set_xlim(-0.1,5.1); ax.set_ylim(-0.1,5.1); ax.axis("off"); ax.set_aspect("equal")
    hi=M.max()
    for r in range(N):
        for c in range(N):
            v=M[r,c]
            fc=P['green'] if v>=0 else P['red']
            al=0.08+0.52*abs(v)/max(hi,abs(M.min()))
            ax.add_patch(Rectangle((c,4-r),1,1,facecolor=fc,alpha=al,
                                   edgecolor=P['grid'],lw=1.0))
            ax.text(c+0.5,4-r+0.5,f"{v:.1f}",ha="center",va="center",
                    fontsize=11,color=P['ink'],fontweight="bold")
    ax.set_title(tit,fontsize=11,color=P['ink'])
axes[1].text(2.5,-0.05,"the SMALLEST optimal value (11.7) beats the LARGEST random-policy value (8.8):\n"
                       "mean value rises from 0.91 to 17.33, and 11 of 25 cells stop being negative",
             ha="center",va="top",fontsize=8.6,color=P['muted'])
axes[0].text(2.5,-0.05,r"$v_\pi(A)=8.8$ and $v_*(A)=%.1f$" % V[0,1]+"\n"
                       "same state, same dynamics, different behaviour",
             ha="center",va="top",fontsize=9,color=P['muted'])
fig.tight_layout()
save(fig,"f07_optimal.png")
print("v* table:"); print(np.round(V,1))
