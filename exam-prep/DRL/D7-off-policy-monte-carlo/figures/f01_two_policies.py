from _hdr import *
use_house_style()
import matplotlib.pyplot as plt
fig,ax=plt.subplots(figsize=(8.4,3.5)); ax.axis('off')
ax.set_xlim(0,10); ax.set_ylim(0,4.2)
rbox(ax,0.2,3.0,4.5,0.85,"TARGET POLICY  $\\pi$",PALETTE['blue'],fs=11.5)
ax.text(2.45,2.55,"the policy we want to KNOW ABOUT",ha='center',va='center',
        fontsize=9.5,color=PALETTE['ink'])
ax.text(2.45,2.18,"usually greedy  —  never actually run",ha='center',va='center',
        fontsize=9,color=PALETTE['muted'],style='italic')
rbox(ax,5.3,3.0,4.5,0.85,"BEHAVIOUR POLICY  $b$",PALETTE['amber'],fs=11.5)
ax.text(7.55,2.55,"the policy that GENERATES the data",ha='center',va='center',
        fontsize=9.5,color=PALETTE['ink'])
ax.text(7.55,2.18,"must be soft  —  this is what runs",ha='center',va='center',
        fontsize=9,color=PALETTE['muted'],style='italic')
rbox(ax,5.3,1.15,4.5,0.7,"episodes:  $S_0,A_0,R_1,\\dots$",PALETTE['green'],fs=10.5)
arrow(ax,(9.45,2.95),(9.45,1.92),PALETTE['amber'],1.6,'-|>')
arrow(ax,(5.25,1.5),(3.2,1.5),PALETTE['green'],1.8,'-|>')
rbox(ax,0.2,1.15,2.9,0.7,"reweight by  $\\rho$",PALETTE['purple'],fs=10.5)
arrow(ax,(1.65,1.1),(1.65,0.6),PALETTE['purple'],1.6,'-|>')
ax.text(1.65,0.33,"an estimate OF $\\pi$, FROM $b$'s data",ha='center',va='center',
        fontsize=9.5,color=PALETTE['ink'],fontweight='bold')
ax.text(5.0,0.33,"coverage:  $\\pi(a|s)>0 \\Rightarrow b(a|s)>0$",ha='left',va='center',
        fontsize=9.5,color=PALETTE['red'])
save(fig,"f01_two_policies")
