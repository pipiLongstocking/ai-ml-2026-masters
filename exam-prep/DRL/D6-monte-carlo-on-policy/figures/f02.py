from _hdr import *
use_house_style()
import matplotlib.pyplot as plt
fig,ax=plt.subplots(figsize=(9.0,3.1)); ax.set_xlim(0,10.4); ax.set_ylim(0,3.1); ax.axis('off')
P=PALETTE
xs=[0.6,2.4,4.2,6.0,7.8,9.3]
labs=["S0","S1","S2","...","S$_{T-1}$","T"]
cols=[P['blue']]*5+[P['muted']]
for x,l,c in zip(xs,labs,cols):
    ax.add_patch(Circle((x,2.05),0.33,facecolor=P['fill'],edgecolor=c,lw=1.6,zorder=4))
    ax.text(x,2.05,l,ha="center",va="center",fontsize=8.5 if len(l)<4 else 7.6,color=c,fontweight='bold',zorder=5)
for i in range(5):
    arrow(ax,(xs[i]+0.36,2.05),(xs[i+1]-0.36,2.05),P['muted'],1.2,'-|>')
    ax.text((xs[i]+xs[i+1])/2,2.40,f"R{i+1}",ha='center',fontsize=8,color=P['amber'])
ax.annotate("",xy=(9.3,1.42),xytext=(0.6,1.42),
            arrowprops=dict(arrowstyle='<|-',color=P['green'],lw=1.8))
ax.text(5.0,1.08,"G(t) is computed BACKWARD:   G <- gamma*G + R(t+1)",
        ha='center',fontsize=9.5,color=P['green'],fontweight='bold')
ax.text(5.0,0.70,"nothing can be computed until T is reached -- that is the whole cost of Monte Carlo",
        ha='center',fontsize=8.8,color=P['muted'],style='italic')
ax.text(5.0,0.30,"G(t) = R(t+1) + gamma R(t+2) + ... + gamma^(T-t-1) R(T)",
        ha='center',fontsize=9,color=P['ink'])
ax.text(0.6,2.72,"start",ha='center',fontsize=8,color=P['muted'])
ax.text(9.3,2.72,"terminal",ha='center',fontsize=8,color=P['muted'])
save(fig,"f02_episode")
