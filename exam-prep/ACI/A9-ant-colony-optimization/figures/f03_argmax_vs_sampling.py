from _hdr import *
import itertools, random
import numpy as np
D={(1,2):65,(1,3):52,(1,4):69,(1,5):72,(2,3):39,(2,4):28,(2,5):43,
   (3,4):72,(3,5):62,(4,5):49}
def d(i,j): return D[(min(i,j),max(i,j))]
def L(t): return sum(d(t[i],t[i+1]) for i in range(len(t)-1))
tours=sorted((L([4]+list(p)+[4]),[4]+list(p)+[4])
             for p in itertools.permutations([1,2,3,5]))
fig,(a1,a2)=plt.subplots(1,2,figsize=(10.4,4.0),
                         gridspec_kw={'width_ratios':[1.25,1]})
# left: all 24 tours ranked
vals=[t[0] for t in tours]
cols=[PALETTE['grid']]*24
for i,v in enumerate(vals):
    if v==240: cols[i]=PALETTE['green']
    if v==270: cols[i]=PALETTE['red']
a1.bar(range(24),vals,color=cols,width=0.74)
a1.set_ylim(220,320)
a1.set_xlabel("all 24 tours from city 4, sorted by length",fontsize=8.9)
a1.set_ylabel("tour length",fontsize=9)
a1.set_xticks([])
a1.annotate("optimal 240\n4-2-3-1-5-4",xy=(0,242),xytext=(2.6,300),
            fontsize=8.2,color=PALETTE['green'],weight='bold',ha='left',
            arrowprops=dict(arrowstyle='->',color=PALETTE['green'],lw=1.2))
first270=vals.index(270)
a1.annotate("the slide's tour, 270\nranks 11th of 24",
            xy=(first270,272),xytext=(12.6,296),
            fontsize=8.2,color=PALETTE['red'],weight='bold',ha='left',
            arrowprops=dict(arrowstyle='->',color=PALETTE['red'],lw=1.2))
a1.axhline(275.5,color=PALETTE['muted'],ls='--',lw=1.0)
a1.text(23.4,277,"mean of all 24 = 275.5",fontsize=7.8,ha='right',
        color=PALETTE['muted'])
a1.set_title("Taking the biggest probability every step is a GREEDY WALK",
             fontsize=10.0,color=PALETTE['ink'],weight='bold')
a1.text(0.5,-0.22,"every length appears twice \u2014 each tour and its "
        "reverse.  nearest neighbour from city 4\nalso gives "
        "4-2-3-1-5-4 = 240, the optimum.",
        transform=a1.transAxes,ha='center',va='top',
        fontsize=8.0,color=PALETTE['muted'],style='italic')
# right: what sampling does
bars=[("the slide's\ngreedy walk",270,PALETTE['red']),
      ("one sampled ant\n(mean of 2000)",270.6,PALETTE['amber']),
      ("best of 2000\nsampled ants",240,PALETTE['green']),
      ("real ACO,\n5 ants x 30 iters",240,PALETTE['green'])]
a2.bar(range(4),[b[1] for b in bars],color=[b[2] for b in bars],width=0.6)
for i,(lab,v,c) in enumerate(bars):
    a2.text(i,v+1.6,f"{v}",ha='center',fontsize=9.4,color=c,weight='bold')
a2.axhline(240,color=PALETTE['green'],ls='--',lw=1.1)
a2.text(3.46,241.4,"optimal = 240",fontsize=7.6,ha='right',va='bottom',
        color=PALETTE['green'],weight='bold')
a2.set_xticks(range(4)); a2.set_xticklabels([b[0] for b in bars],fontsize=7.0)
a2.set_ylim(230,288); a2.set_ylabel("tour length",fontsize=9)
a2.set_title("Sampling is not a detail — it is the algorithm",
             fontsize=10.0,color=PALETTE['ink'],weight='bold')
a2.text(0.5,-0.22,"one sampled ant hits the optimum 11.9% of the time;\n"
        "real ACO found it in 60 of 60 seeds",
        transform=a2.transAxes,ha='center',va='top',fontsize=8.0,
        color=PALETTE['muted'],style='italic')
save(fig,"f03_argmax_vs_sampling")
