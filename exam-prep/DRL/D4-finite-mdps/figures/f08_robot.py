from _hdr import *
use_house_style()
fig,ax=plt.subplots(figsize=(8.6,4.2)); ax.set_xlim(0,10); ax.set_ylim(0,4.6); ax.axis("off")
P=PALETTE
ax.add_patch(Circle((2.4,2.9),0.62,facecolor="white",edgecolor=P['green'],lw=2.4,zorder=3))
ax.text(2.4,2.9,"high",ha="center",va="center",fontsize=12,color=P['green'],fontweight="bold")
ax.add_patch(Circle((7.4,2.9),0.62,facecolor="white",edgecolor=P['amber'],lw=2.4,zorder=3))
ax.text(7.4,2.9,"low",ha="center",va="center",fontsize=12,color=P['amber'],fontweight="bold")
ax.annotate("",xy=(6.76,3.05),xytext=(3.04,3.05),
            arrowprops=dict(arrowstyle="-|>",color=P['blue'],lw=1.9,
                            connectionstyle="arc3,rad=-0.28",mutation_scale=15))
ax.text(4.9,4.02,r"search,  $1-\alpha$,  $r_{\mathrm{search}}$",ha="center",
        fontsize=10.5,color=P['blue'],fontweight="bold")
ax.annotate("",xy=(3.04,2.72),xytext=(6.76,2.72),
            arrowprops=dict(arrowstyle="-|>",color=P['red'],lw=1.9,
                            connectionstyle="arc3,rad=-0.28",mutation_scale=15))
ax.text(4.9,1.62,r"search,  $1-\beta$,  reward $-3$   (rescued, battery flat)",ha="center",
        fontsize=10.5,color=P['red'],fontweight="bold")
ax.annotate("",xy=(2.0,3.48),xytext=(2.0,3.48),
            arrowprops=dict(arrowstyle="-|>",color=P['green'],lw=1.8,
                            connectionstyle="arc3,rad=3.0",mutation_scale=14))
ax.text(1.5,4.02,r"search, $\alpha$",ha="center",fontsize=10,color=P['green'],fontweight="bold")
ax.text(8.6,4.02,r"search, $\beta$",ha="center",fontsize=10,color=P['amber'],fontweight="bold")
ax.annotate("",xy=(7.9,3.48),xytext=(7.9,3.48),
            arrowprops=dict(arrowstyle="-|>",color=P['amber'],lw=1.8,
                            connectionstyle="arc3,rad=3.0",mutation_scale=14))
ax.text(2.4,2.08,r"wait: stay, $r_{\mathrm{wait}}$",ha="center",fontsize=10,color=P['muted'])
ax.text(7.4,2.08,r"wait: stay, $r_{\mathrm{wait}}$"+"\n"+r"recharge: $\to$ high, $0$",
        ha="center",va="top",fontsize=10,color=P['muted'])
ax.text(5.0,0.78,"THE SAME ACTION, DIFFERENT CONSEQUENCES",
        ha="center",fontsize=11,color=P['ink'],fontweight="bold")
ax.text(5.0,0.36,"searching while high is simply good; searching while low risks the $-3$. "
                 "That is what a STATE is for.",
        ha="center",fontsize=9,color=P['muted'])
save(fig,"f08_robot.png")
