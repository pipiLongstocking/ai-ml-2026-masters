from _hdr import *
use_house_style()
fig,ax=plt.subplots(figsize=(8.6,3.4)); ax.set_xlim(0,10); ax.set_ylim(0,4); ax.axis("off")
P=PALETTE
rbox(ax,0.6,2.4,2.6,1.0,"AGENT",P['blue'],fs=13)
rbox(ax,6.8,2.4,2.6,1.0,"ENVIRONMENT",P['green'],fs=13)
ax.text(1.9,2.1,"learner & decision maker",ha="center",va="top",fontsize=8.5,color=P['muted'])
ax.text(8.1,2.1,"everything outside the agent",ha="center",va="top",fontsize=8.5,color=P['muted'])
arrow(ax,(3.3,3.1),(6.7,3.1),P['blue'],2.0)
ax.text(5.0,3.25,r"action $A_t$",ha="center",fontsize=11,color=P['blue'],fontweight="bold")
arrow(ax,(6.7,2.65),(3.3,2.65),P['amber'],2.0)
ax.text(5.0,2.78,r"reward $R_{t+1}$",ha="center",fontsize=11,color=P['amber'],fontweight="bold")
arrow(ax,(6.7,1.9),(3.3,1.9),P['green'],2.0)
ax.text(5.0,2.03,r"state $S_{t+1}$",ha="center",fontsize=11,color=P['green'],fontweight="bold")
ax.text(5.0,1.15,r"$S_0,\ A_0,\ R_1,\ S_1,\ A_1,\ R_2,\ S_2,\ A_2,\ R_3,\ \dots$",
        ha="center",fontsize=12,color=P['ink'],fontweight="bold")
ax.text(5.0,0.62,"the action changes not only the reward but the next situation\n"
                 "— and so the rewards available later",
        ha="center",va="top",fontsize=9,color=P['muted'])
save(fig,"f01_interface.png")
