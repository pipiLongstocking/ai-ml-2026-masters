from _hdr import *
use_house_style()
import matplotlib.pyplot as plt
fig,ax=plt.subplots(figsize=(8.6,3.7)); ax.set_xlim(0,8.6); ax.set_ylim(0,3.7); ax.axis('off')
P=PALETTE
rbox(ax,0.55,2.45,3.1,0.78,"EVALUATION\naverage the returns",P['blue'],fs=9.5)
rbox(ax,4.95,2.45,3.1,0.78,"IMPROVEMENT\nmake pi eps-greedy in Q",P['green'],fs=9.5)
arrow(ax,(3.75,2.95),(4.85,2.95),P['amber'],1.8,'-|>')
arrow(ax,(4.85,2.60),(3.75,2.60),P['amber'],1.8,'-|>')
ax.text(4.30,3.18,"Q",ha='center',fontsize=9,color=P['amber'],fontweight='bold')
ax.text(4.30,2.30,"pi",ha='center',fontsize=9,color=P['amber'],fontweight='bold')
ax.text(2.10,2.20,"ONE episode\nis one evaluation step",ha='center',va='top',fontsize=8.3,color=P['blue'])
ax.text(6.50,2.20,"done pair by pair,\nas each return lands",ha='center',va='top',fontsize=8.3,color=P['green'])
rbox(ax,0.55,0.62,7.5,0.78,
     "SAME LOOP AS D5. Only the evaluation step changed: an averaged sampled return\n"
     "has replaced an expected backup, and Q has replaced V.",P['purple'],fs=9)
ax.text(4.30,0.30,"neither side ever finishes -- and that is the point of GPI",
        ha='center',fontsize=8.4,color=P['muted'],style='italic')
ax.text(4.30,1.62,"the policy that is improved is the SAME one generating episodes: ON-policy",
        ha='center',fontsize=8.8,color=P['ink'],fontweight='bold')
save(fig,"f08_mc_gpi")
