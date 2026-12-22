from _hdr import *
use_house_style()
import matplotlib.pyplot as plt
fig,ax=plt.subplots(figsize=(8.6,3.6)); ax.set_xlim(0,8.6); ax.set_ylim(0,3.6); ax.axis('off')
P=PALETTE
rbox(ax,0.35,2.90,3.75,0.52,"ON-POLICY",P['blue'],fs=11)
rbox(ax,4.50,2.90,3.75,0.52,"OFF-POLICY",P['purple'],fs=11)
for x,c,lines in [(2.22,P['blue'],["behaviour = target",
                                   "one eps-soft policy does both",
                                   "returns need NO correction"]),
                  (6.37,P['purple'],["behaviour  !=  target",
                                     "explore with b, learn about pi",
                                     "returns NEED importance sampling"])]:
    for i,l in enumerate(lines):
        ax.text(x,2.62-i*0.30,l,ha='center',fontsize=8.4,color=c)
ax.text(2.22,1.58,"you can only learn about the\nbehaviour you are willing to follow",
        ha='center',va='top',fontsize=8.3,color=P['muted'],style='italic')
ax.text(6.37,1.58,"you can learn about a GREEDY policy\nwhile still behaving exploratorily",
        ha='center',va='top',fontsize=8.3,color=P['muted'],style='italic')
rbox(ax,0.35,0.42,7.9,0.62,
     "A return collected under b is NOT an unbiased return for pi.\nThat single fact is all of D7.",
     P['red'],fs=9.5)
ax.text(4.30,0.14,"this unit is entirely on-policy; the correction terms come next",
        ha='center',fontsize=8.3,color=P['muted'],style='italic')
save(fig,"f09_on_vs_off")
