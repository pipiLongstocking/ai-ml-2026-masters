from _hdr import *
use_house_style()
import matplotlib.pyplot as plt
fig,ax=plt.subplots(figsize=(9.0,3.5)); ax.set_xlim(0,10); ax.set_ylim(0,3.9); ax.axis('off')
P=PALETTE
rbox(ax,0.25,2.55,4.5,1.05,"DYNAMIC PROGRAMMING  (D5)",P['blue'],fs=10.5)
rbox(ax,5.25,2.55,4.5,1.05,"MONTE CARLO  (this unit)",P['green'],fs=10.5)
rows=[("needs  p(s',r|s,a)","needs only EPISODES"),
      ("one-step EXPECTED backup","whole-episode SAMPLED return"),
      ("updates every sweep","updates at the END of an episode"),
      ("bootstraps from V(s')","never bootstraps: real returns only")]
for i,(l,r) in enumerate(rows):
    y=2.15-i*0.52
    ax.text(2.5,y,l,ha='center',va='center',fontsize=9,color=P['ink'])
    ax.text(7.5,y,r,ha='center',va='center',fontsize=9,color=P['ink'])
    if i<len(rows)-1:
        ax.plot([0.25,4.75],[y-0.26]*2,lw=0.6,color=P['grid'])
        ax.plot([5.25,9.75],[y-0.26]*2,lw=0.6,color=P['grid'])
arrow(ax,(4.85,3.07),(5.15,3.07),P['amber'],2.0,'-|>')
ax.text(5.0,3.35,"drop the model",ha='center',fontsize=8.5,color=P['amber'],style='italic')
ax.text(5.0,0.12,"the BACKUP survives; only how the expectation is obtained changes",
        ha='center',fontsize=9,color=P['muted'],style='italic')
save(fig,"f01_dp_vs_mc")
