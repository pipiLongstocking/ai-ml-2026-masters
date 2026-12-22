from _hdr import *
use_house_style()
import matplotlib.pyplot as plt
fig,ax=plt.subplots(figsize=(8.6,3.4)); ax.axis('off')
ax.set_xlim(0,11); ax.set_ylim(0,4.0)
rbox(ax,0.3,2.95,4.6,0.70,"$Q_1$  SELECTS",PALETTE['blue'],fs=12)
ax.text(2.6,2.55,"$a^* = \\arg\\max_a Q_1(S',a)$",ha='center',fontsize=10.5,color=PALETTE['ink'])
ax.text(2.6,2.12,"$Q_1(S',a_1)=5$,   $Q_1(S',a_2)=3$",ha='center',fontsize=10,
        color=PALETTE['muted'])
ax.text(2.6,1.72,"so $a^* = a_1$",ha='center',fontsize=10.5,color=PALETTE['blue'],
        fontweight='bold')
rbox(ax,6.1,2.95,4.6,0.70,"$Q_2$  EVALUATES",PALETTE['green'],fs=12)
ax.text(8.4,2.55,"the target uses $Q_2(S',a^*)$",ha='center',fontsize=10.5,color=PALETTE['ink'])
ax.text(8.4,2.12,"$Q_2(S',a_1)=1$,   $Q_2(S',a_2)=4$",ha='center',fontsize=10,
        color=PALETTE['muted'])
ax.text(8.4,1.72,"so the target uses $1$",ha='center',fontsize=10.5,color=PALETTE['green'],
        fontweight='bold')
arrow(ax,(4.95,3.30),(6.05,3.30),PALETTE['muted'],1.6,'-|>')
ax.text(5.5,3.62,"$a^*$",ha='center',fontsize=10,color=PALETTE['muted'])
ax.text(5.5,1.08,"NOT $4$ (the max of $Q_2$) and NOT $5$ (the max of $Q_1$).",
        ha='center',fontsize=10.5,color=PALETTE['red'],fontweight='bold')
ax.text(5.5,0.64,"One table says WHICH action; the other says WHAT IT IS WORTH.",
        ha='center',fontsize=10,color=PALETTE['ink'])
ax.text(5.5,0.22,"The same noise can no longer both choose an action and inflate its value.",
        ha='center',fontsize=9.5,color=PALETTE['muted'],style='italic')
save(fig,"f08_double_q")
