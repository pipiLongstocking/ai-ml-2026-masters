from _hdr import *
use_house_style()
import matplotlib.pyplot as plt, numpy as np
rs=np.random.default_rng(0)
A=rs.standard_normal((400,120))@np.diag(np.linspace(10,0.05,120))@rs.standard_normal((120,120))
A-=A.mean(0)
true=np.sort(np.linalg.svd(A,compute_uv=False)**2)[::-1]
def rsvd(k,p,q,seed):
    r=np.random.default_rng(seed)
    O=r.standard_normal((A.shape[1],k+p)); Y=A@O
    for _ in range(q): Y=A@(A.T@Y)
    Q,_=np.linalg.qr(Y); B=Q.T@A
    return np.linalg.svd(B,compute_uv=False)[:k]**2
fig,(a1,a2)=plt.subplots(1,2,figsize=(8.8,3.6))
k=10
a1.semilogy(range(1,k+1),true[:k],'-o',lw=2.6,ms=6,color=PALETTE['ink'],label="exact")
for q,c in [(0,PALETTE['red']),(1,PALETTE['amber']),(2,PALETTE['green'])]:
    e=rsvd(k,5,q,1)
    a1.semilogy(range(1,k+1),e,'--s',lw=1.8,ms=4.5,color=c,label=f"randomized, $q={q}$")
a1.set_xlabel("component"); a1.set_ylabel("eigenvalue (log)")
a1.legend(frameon=False,fontsize=8.5)
a1.set_title("power iterations sharpen the estimate",fontsize=10)
qs=[0,1,2,3,4]
errs=[max(abs(rsvd(k,5,q,1)-true[:k])/true[:k]) for q in qs]
a2.semilogy(qs,errs,'-o',lw=2.4,ms=6,color=PALETTE['purple'])
for q,e in zip(qs,errs):
    a2.annotate(f"{100*e:.1f}%",(q,e),xytext=(7,5),textcoords="offset points",
                fontsize=9,color=PALETTE['purple'])
a2.set_xlabel("power iterations $q$")
a2.set_ylabel("max relative error, top 10 (log)")
a2.set_xticks(qs)
a2.set_title("each pass costs one more sweep of the data",fontsize=10)
a2.set_xlim(-0.3,4.6)
save(fig,"f05_randomized")
