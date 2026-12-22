from _hdr import *
use_house_style()
import matplotlib.pyplot as plt
fig,ax=plt.subplots(figsize=(8.4,3.5))
data=[(2,5),(1,2),(3,4)]
C=0.0;V=0.0; xs=[0];Vs=[0.0];steps=[]
for i,(W,G) in enumerate(data,1):
    C+=W; V=V+W/C*(G-V); xs.append(i);Vs.append(V); steps.append((W,G,C,W/C,V))
ax.plot(xs,Vs,'-o',color=PALETTE['blue'],lw=2.1,ms=9)
ax.axhline(4.0,color=PALETTE['green'],lw=1.6,ls='--')
ax.text(3.08,4.0,"batch weighted\naverage $=4$",fontsize=9.5,color=PALETTE['green'],va='center')
for i,(W,G,Cv,step,Vv) in enumerate(steps,1):
    ax.annotate(f"$(W,G)=({W},{G})$\n$C={Cv:.0f}$,  step $=W/C={step:.3g}$",
                (i,Vv),textcoords="offset points",xytext=(0,16),ha='center',
                fontsize=8.5,color=PALETTE['ink'])
ax.set_xticks([0,1,2,3]); ax.set_xticklabels(["start","update 1","update 2","update 3"])
ax.set_ylim(-0.5,7.4); ax.set_xlim(-0.3,3.0)
ax.set_ylabel("$V$")
ax.set_title("$C \\leftarrow C+W$,   $V \\leftarrow V + \\dfrac{W}{C}(G-V)$ — the step shrinks as evidence grows",
             fontsize=10.5,color=PALETTE['muted'])
save(fig,"f06_incremental")
