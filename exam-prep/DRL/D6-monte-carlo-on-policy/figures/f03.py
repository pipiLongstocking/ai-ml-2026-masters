from _hdr import *
use_house_style()
import matplotlib.pyplot as plt
fig,ax=plt.subplots(figsize=(9.0,3.4)); ax.set_xlim(0,10); ax.set_ylim(0,3.4); ax.axis('off')
P=PALETTE
seq=["A","B","C","B","D","C","E"]
xs=[0.9+i*1.32 for i in range(len(seq))]
for x,s in zip(xs,seq):
    c=P['red'] if s=='B' else P['blue']
    ax.add_patch(Circle((x,2.55),0.30,facecolor=P['fill'],edgecolor=c,lw=1.8 if s=='B' else 1.2,zorder=4))
    ax.text(x,2.55,s,ha='center',va='center',fontsize=9,color=c,fontweight='bold',zorder=5)
for i in range(len(seq)-1):
    arrow(ax,(xs[i]+0.33,2.55),(xs[i+1]-0.33,2.55),P['muted'],1.0,'-|>')
ax.text(xs[-1]+0.6,2.55,"...",fontsize=12,color=P['muted'],va='center')
ax.plot([xs[1],xs[1]],[2.22,1.72],lw=1.2,color=P['green'],ls='--')
ax.plot([xs[3],xs[3]],[2.22,1.72],lw=1.2,color=P['amber'],ls='--')
ax.text(xs[1],1.52,"FIRST visit to B",ha='center',fontsize=8.5,color=P['green'],fontweight='bold')
ax.text(xs[3],1.52,"second visit to B",ha='center',fontsize=8.5,color=P['amber'],fontweight='bold')
rbox(ax,0.5,0.52,4.3,0.72,"FIRST-VISIT MC\nappends ONE return for B",P['green'],fs=9)
rbox(ax,5.2,0.52,4.3,0.72,"EVERY-VISIT MC\nappends BOTH returns for B",P['amber'],fs=9)
ax.text(5.0,0.20,"same episode, same policy -- different number of samples, and the second is correlated with the first",
        ha='center',fontsize=8.3,color=P['muted'],style='italic')
save(fig,"f03_first_vs_every")
