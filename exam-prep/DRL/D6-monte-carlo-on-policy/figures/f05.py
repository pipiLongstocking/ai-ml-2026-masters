from _hdr import *
use_house_style()
import matplotlib.pyplot as plt
import numpy as np
fig,ax=plt.subplots(figsize=(8.6,3.6))
P=PALETTE
S=list("ABCDEG")
fv=[4.6297,4.7269,4.6485,7.3419,6.6364,10.0]
ev=[4.6297,5.3972,5.6164,7.4690,7.7282,10.0]
x=np.arange(len(S)); w=0.36
ax.bar(x-w/2,fv,w,color=P['blue'],alpha=0.85,label='first-visit (5 returns each)')
ax.bar(x+w/2,ev,w,color=P['amber'],alpha=0.85,label='every-visit (10 returns for B,C,D,E)')
for i,(a,b) in enumerate(zip(fv,ev)):
    ax.text(i-w/2,a+0.18,f"{a:.2f}",ha='center',fontsize=7.8,color=P['blue'])
    ax.text(i+w/2,b+0.18,f"{b:.2f}",ha='center',fontsize=7.8,color=P['amber'])
    if abs(b-a)>0.01:
        ax.text(i,max(a,b)+0.95,f"+{b-a:.2f}",ha='center',fontsize=7.6,color=P['red'],fontweight='bold')
ax.set_xticks(x); ax.set_xticklabels(S); ax.set_ylim(0,12.2)
ax.set_ylabel("estimated value"); ax.legend(fontsize=8,loc='upper left',frameon=False)
ax.set_title("five episodes, gamma = 0.9 -- every-visit is HIGHER wherever a state repeats",
             fontsize=10,color=P['ink'])
ax.text(0.5,-0.155,"A and G never repeat, so the two methods agree exactly. The gap is not noise: "
                   "repeats happen on the way to G.",
        transform=ax.transAxes,ha='center',fontsize=8.2,color=P['muted'],style='italic')
save(fig,"f05_fv_vs_ev")
