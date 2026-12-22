from _hdr import *
use_house_style()
import matplotlib.pyplot as plt, numpy as np
fig,(a1,a2)=plt.subplots(1,2,figsize=(8.6,3.4))
W=np.array([6.6667,0.1250,1.5000])
neff=W.sum()**2/(W**2).sum()
a1.bar(range(1,4),W,color=[PALETTE['red'],PALETTE['blue'],PALETTE['blue']],alpha=0.85)
a1.set_xticks([1,2,3]); a1.set_xticklabels(["ep 1","ep 2","ep 3"])
a1.set_ylabel("$\\rho$")
a1.set_title(f"$N_{{\\mathrm{{eff}}}} = {neff:.3f}$ out of 3",fontsize=10.5)
for i,w in enumerate(W,1): a1.text(i,w+0.2,f"{w:.4g}",ha='center',fontsize=9,color=PALETTE['ink'])
a1.text(2.55,5.4,"one trajectory\ncarries 80%\nof the weight",ha='center',fontsize=9.5,
        color=PALETTE['red'])
a1.set_ylim(0,7.6)
fracs=np.linspace(0.34,0.999,250)
ne=[]
for f in fracs:
    w=np.array([f,(1-f)/2,(1-f)/2]); ne.append(w.sum()**2/(w**2).sum())
a2.plot(fracs,ne,lw=2.1,color=PALETTE['purple'])
a2.axhline(3,color=PALETTE['green'],ls='--',lw=1.4)
a2.text(0.36,2.86,"balanced: $N_{\\mathrm{eff}}=n$",fontsize=9,color=PALETTE['green'])
a2.axhline(1,color=PALETTE['red'],ls='--',lw=1.4)
a2.text(0.36,1.12,"one dominates: $N_{\\mathrm{eff}}\\to 1$",fontsize=9,color=PALETTE['red'])
cur=W.max()/W.sum()
a2.plot([cur],[neff],'o',ms=9,color=PALETTE['red'])
a2.annotate(f"our three episodes\n({cur*100:.0f}% on one)",(cur,neff),
            textcoords="offset points",xytext=(-58,30),ha='center',fontsize=8.5,
            color=PALETTE['ink'])
a2.set_xlabel("share of total weight on the largest $\\rho$")
a2.set_ylabel("$N_{\\mathrm{eff}}$")
a2.set_ylim(0.6,3.35)
save(fig,"f09_neff")
