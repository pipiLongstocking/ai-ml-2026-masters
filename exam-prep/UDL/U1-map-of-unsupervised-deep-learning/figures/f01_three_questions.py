from _hdr import *
use_house_style()
import matplotlib.pyplot as plt
fig,ax=plt.subplots(figsize=(8.6,4.0)); ax.axis('off')
ax.set_xlim(0,12); ax.set_ylim(0,5.2)
ax.text(6,4.95,"THREE THINGS A MODEL OF A DISTRIBUTION MIGHT BE ABLE TO DO",
        ha='center',fontsize=11.5,color=PALETTE['ink'],fontweight='bold')
rows=[("SAMPLE","draw $x \\sim p_\\theta$","generate new data",PALETTE['green'],3.95),
      ("SCORE","evaluate $p_\\theta(x)$","compress, detect anomalies",PALETTE['blue'],2.75),
      ("REPRESENT","map $x \\mapsto z$","features for downstream tasks",PALETTE['amber'],1.55)]
for name,what,why,c,y in rows:
    rbox(ax,0.3,y-0.30,2.9,0.66,name,c,fs=12)
    ax.text(4.3,y+0.02,what,ha='center',va='center',fontsize=11.5,color=PALETTE['ink'])
    ax.text(8.6,y+0.02,why,ha='center',va='center',fontsize=10.5,color=PALETTE['muted'])
ax.plot([0.2,11.8],[1.05,1.05],lw=1.0,color=PALETTE['grid'])
ax.text(6,0.62,"NO SINGLE FAMILY DOES ALL THREE WELL.",ha='center',fontsize=11,
        color=PALETTE['red'],fontweight='bold')
ax.text(6,0.22,"Which two you need is what picks the model.",ha='center',fontsize=10,
        color=PALETTE['muted'],style='italic')
save(fig,"f01_three_questions")
