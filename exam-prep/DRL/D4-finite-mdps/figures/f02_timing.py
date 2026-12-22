from _hdr import *
use_house_style()
fig,ax=plt.subplots(figsize=(8.6,2.9)); ax.set_xlim(0,10); ax.set_ylim(0,3.2); ax.axis("off")
P=PALETTE
xs=[1.0,3.4,5.8,8.2]
for k,x in enumerate(xs):
    rbox(ax,x-0.52,1.75,1.04,0.62,r"$S_%d$"%k,P['green'],fs=12)
    if k<3:
        rbox(ax,x+0.68,1.75,1.04,0.62,r"$A_%d$"%k,P['blue'],fs=12)
        arrow(ax,(x+0.54,2.06),(x+0.66,2.06),P['muted'],1.4)
        arrow(ax,(x+1.74,2.06),(xs[k+1]-0.54,2.06),P['muted'],1.4)
        ax.annotate("",xy=(xs[k+1]-0.1,1.72),xytext=(x+1.2,1.72),
                    arrowprops=dict(arrowstyle="-|>",color=P['amber'],lw=1.6,
                                    connectionstyle="arc3,rad=0.42",mutation_scale=14))
        ax.text((x+1.2+xs[k+1])/2-0.05,0.95,r"$R_%d$"%(k+1),ha="center",
                fontsize=11.5,color=P['amber'],fontweight="bold")
ax.text(5.0,2.82,"the reward that follows $A_t$ is written $R_{t+1}$, not $R_t$",
        ha="center",fontsize=11,color=P['ink'],fontweight="bold")
ax.text(5.0,0.42,"the subscript names the TIME STEP the quantity belongs to, "
                 "not the action that caused it",
        ha="center",fontsize=9,color=P['muted'])
save(fig,"f02_timing.png")
