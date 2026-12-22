from _hdr import *
fig, (a1,a2) = plt.subplots(1,2,figsize=(7.4,3.5),
                            gridspec_kw={'width_ratios':[1,1.25]})
labels=["plain\nhill climbing","allowing\nsideways moves"]
vals=[14.6,95.7]; cols=[PALETTE['red'],PALETTE['green']]
bars=a1.bar(labels,vals,color=cols,width=0.56)
for b,v in zip(bars,vals):
    a1.text(b.get_x()+b.get_width()/2,v+2.5,f"{v}%",ha='center',
            fontsize=11,color=PALETTE['ink'],weight='bold')
a1.set_ylim(0,112); a1.set_ylabel("8-queens solved, %")
a1.tick_params(axis='x',labelsize=8.5)
a1.set_title("1000 random starts",fontsize=9.6,color=PALETTE['ink'],pad=8)
import numpy as np
k=np.arange(1,26); p=0.146
a2.plot(k,1-(1-p)**k,color=PALETTE['blue'],lw=2.4,marker='o',ms=3.5)
a2.axhline(0.95,color=PALETTE['grid'],ls='--',lw=1.2)
a2.text(1.2,0.905,"95%",fontsize=8.2,color=PALETTE['muted'],ha='left')
a2.set_ylim(0,1.05); a2.set_xlim(0,26)
a2.set_xlabel("random restarts, $k$")
a2.set_ylabel("P(at least one success)")
a2.set_title("$1-(1-p)^{k}$  with  $p = 0.146$",fontsize=9.6,
             color=PALETTE['ink'],pad=8)
a2.annotate("$1/p \\approx 6.9$ runs\non average",
            xy=(7,1-(1-p)**7),xytext=(11,0.42),fontsize=8.4,
            color=PALETTE['ink'],
            arrowprops=dict(arrowstyle='->',color=PALETTE['muted'],lw=1.1))
fig.tight_layout()
save(fig,"f03_success_rate.png")
