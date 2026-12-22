from _hdr import *
use_house_style()
import matplotlib.pyplot as plt, numpy as np
fig,(a1,a2)=plt.subplots(1,2,figsize=(8.8,3.5))
names="ABCDE"; true=[(i+1)/6 for i in range(5)]
rng=np.random.default_rng(11)
def episode():
    s=2; traj=[]
    while True:
        nxt=s+(1 if rng.random()<0.5 else -1)
        R=1.0 if nxt==5 else 0.0
        traj.append((s,nxt,R))
        if nxt<0 or nxt>4: break
        s=nxt
    return traj
V={k:0.5 for k in range(5)}
snaps={0:[V[k] for k in range(5)]}
NOTES_EP=[(2,1,0.0),(1,0,0.0),(0,-1,0.0)]   # C -> B -> A -> left terminal
for ep in range(1,101):
    for (s,nxt,R) in (NOTES_EP if ep==1 else episode()):
        tgt=R+(0.0 if (nxt<0 or nxt>4) else V[nxt])
        V[s]=V[s]+0.1*(tgt-V[s])
    if ep in (1,10,100): snaps[ep]=[V[k] for k in range(5)]
for k,st in [('0',PALETTE['muted']),('1',PALETTE['blue']),
             ('10',PALETTE['amber']),('100',PALETTE['green'])]:
    a1.plot(range(5),snaps[int(k)],'-o',ms=5,color=st,
            label=("start" if k=='0' else f"{k} episode"+("" if k=='1' else "s")),lw=1.8)
a1.plot(range(5),true,'--',color=PALETTE['ink'],lw=2,label="true $v_\\pi$")
a1.set_xticks(range(5)); a1.set_xticklabels(list(names))
a1.set_ylabel("estimated value"); a1.legend(frameon=False,fontsize=8.5,loc='upper left')
a1.set_title("$\\alpha=0.1$; episode 1 is the notes' $C\\!\\to\\!B\\!\\to\\!A$",fontsize=10)
for al,c in [(0.05,PALETTE['blue']),(0.15,PALETTE['amber']),(0.5,PALETTE['red'])]:
    errs=[]
    for run in range(60):
        rr=np.random.default_rng(900+run)
        Vl={k:0.5 for k in range(5)}
        e=[]
        for ep in range(101):
            s=2
            while True:
                nxt=s+(1 if rr.random()<0.5 else -1)
                R=1.0 if nxt==5 else 0.0
                tgt=R+(0.0 if (nxt<0 or nxt>4) else Vl[nxt])
                Vl[s]=Vl[s]+al*(tgt-Vl[s])
                if nxt<0 or nxt>4: break
                s=nxt
            e.append(np.sqrt(np.mean([(Vl[k]-true[k])**2 for k in range(5)])))
        errs.append(e)
    a2.plot(np.mean(errs,axis=0),color=c,lw=1.9,label=f"$\\alpha={al}$")
a2.set_xlabel("episodes"); a2.set_ylabel("RMS error, averaged over 60 runs")
a2.legend(frameon=False,fontsize=9); a2.set_title("larger $\\alpha$: faster, then noisier",fontsize=10)
save(fig,"f03_random_walk")
