from _hdr import *
use_house_style()
import matplotlib.pyplot as plt
fig,ax=plt.subplots(figsize=(8.6,3.3)); ax.axis('off')
ax.set_xlim(0,11); ax.set_ylim(0,3.6)
for i,(lab,y) in enumerate([("$(s_1,a_1)$",2.55),("$(s_2,a_2)$",1.25)]):
    rbox(ax,0.3,y-0.28,2.2,0.60,"",PALETTE['blue'],fs=10)
    ax.text(1.4,y+0.02,lab,ha='center',va='center',fontsize=11,color=PALETTE['blue'])
    arrow(ax,(2.55,y+0.02),(3.85,1.92),PALETTE['blue'],1.5,'-|>')
rbox(ax,3.9,1.62,2.0,0.62,"$x^+$",PALETTE['green'],fs=13)
ax.text(4.9,1.28,"the AFTERSTATE",ha='center',fontsize=9.5,color=PALETTE['green'])
ax.text(4.9,0.95,"one shared estimate",ha='center',fontsize=9,color=PALETTE['muted'])
arrow(ax,(5.95,1.93),(7.35,1.93),PALETTE['amber'],1.6,'-|>')
ax.text(6.65,2.30,"environment",ha='center',fontsize=9,color=PALETTE['amber'])
ax.text(6.65,2.02,"response",ha='center',fontsize=9,color=PALETTE['amber'])
rbox(ax,7.4,1.62,2.0,0.62,"$S'$",PALETTE['muted'],fs=13)
ax.text(8.4,1.28,"the next decision state",ha='center',fontsize=9,color=PALETTE['muted'])
ax.text(2.6,3.30,"known action effect",ha='center',fontsize=9.5,color=PALETTE['blue'],
        style='italic')
ax.text(6.65,3.30,"remaining uncertainty",ha='center',fontsize=9.5,color=PALETTE['amber'],
        style='italic')
ax.text(5.5,0.44,"Different state-action pairs reaching the same $x^+$ SHARE their experience.",
        ha='center',fontsize=10,color=PALETTE['ink'])
ax.text(5.5,0.08,"This needs only the DIRECT action effect — not a complete model.",
        ha='center',fontsize=9.5,color=PALETTE['muted'],style='italic')
save(fig,"f09_afterstate")
