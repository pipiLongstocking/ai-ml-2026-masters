from _hdr import *
use_house_style()
import matplotlib.pyplot as plt, numpy as np
rs=np.random.default_rng(3)
B=rs.standard_normal((2000,40))@np.diag(np.linspace(5,0.2,40)); B-=B.mean(0)
fw,fV=np.linalg.eigh(np.cov(B.T)); i=np.argsort(fw)[::-1]; fw=fw[i]; fV=fV[:,i]
def exact_batched(bs):
    tot=np.zeros((40,40)); cnt=0; mean=np.zeros(40)
    for s in range(0,len(B),bs):
        blk=B[s:s+bs]; m=blk.mean(0); nb=len(blk); d=m-mean
        tot+=(blk-m).T@(blk-m)+np.outer(d,d)*cnt*nb/(cnt+nb)
        mean=(mean*cnt+m*nb)/(cnt+nb); cnt+=nb
    return tot/(cnt-1)
def truncated(bs,k):
    U=None;S=None;mean=np.zeros(40);cnt=0
    for s in range(0,len(B),bs):
        blk=B[s:s+bs]; nb=len(blk); m=blk.mean(0); d=m-mean
        nm=(mean*cnt+m*nb)/(cnt+nb); blkc=blk-m
        M=blkc if U is None else np.vstack([S[:,None]*U,blkc,
            (np.sqrt(cnt*nb/(cnt+nb))*d)[None,:]])
        _,sv,Vt=np.linalg.svd(M,full_matrices=False)
        U=Vt[:k]; S=sv[:k]; mean=nm; cnt+=nb
    return U,S,cnt
bss=[50,100,200,500,1000]
ex_ang,tr_ang=[],[]
for bs in bss:
    Ce=exact_batched(bs); we,Ve=np.linalg.eigh(Ce); j=np.argsort(we)[::-1]
    ex_ang.append(np.degrees(np.arccos(min(1,abs(Ve[:,j[0]]@fV[:,0])))))
    U,S,cnt=truncated(bs,10)
    tr_ang.append(np.degrees(np.arccos(min(1,abs(U[0]@fV[:,0])))))
fig,(a1,a2)=plt.subplots(1,2,figsize=(8.8,3.6))
a1.semilogy(bss,[max(a,1e-14) for a in ex_ang],'-o',lw=2.4,ms=6,
            color=PALETTE['green'],label="keep the FULL covariance")
a1.semilogy(bss,tr_ang,'-s',lw=2.4,ms=6,color=PALETTE['red'],
            label="keep only the top 10")
a1.set_xlabel("batch size"); a1.set_ylabel("angle to the true PC1 (degrees, log)")
a1.legend(frameon=False,fontsize=8.5,loc='lower left')
a1.set_title("where the approximation actually comes from",fontsize=10)
a1.set_ylim(1e-15,30)
mem_full=40*40
ks=np.arange(1,41)
a2.plot(ks,[40*40]*40,lw=2.4,color=PALETTE['green'],label="full covariance: $d^2$")
a2.plot(ks,40*ks,lw=2.4,color=PALETTE['red'],label="top $k$ only: $dk$")
a2.fill_between(ks,40*ks,40*40,color=PALETTE['fill'],alpha=0.6)
a2.set_xlabel("components kept $k$"); a2.set_ylabel("numbers held in memory")
a2.legend(frameon=False,fontsize=9)
a2.set_title("and what it buys ($d=40$)",fontsize=10)
a2.text(20,900,"the saving",ha='center',fontsize=9.5,color=PALETTE['muted'],style='italic')
save(fig,"f06_incremental")
