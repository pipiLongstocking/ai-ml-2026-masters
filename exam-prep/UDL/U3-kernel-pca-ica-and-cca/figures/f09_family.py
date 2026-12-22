from _hdr import *
use_house_style()
import matplotlib.pyplot as plt
fig,ax=plt.subplots(figsize=(8.8,4.3)); ax.axis('off')
ax.set_xlim(0,12); ax.set_ylim(0,6.4)
ax.text(6,6.15,"WHAT EACH METHOD ASKS FOR",ha='center',fontsize=11.5,
        color=PALETTE['ink'],fontweight='bold')
rows=[("PCA","uncorrelated, max variance","2nd order","orthogonal",PALETTE['blue'],5.15),
      ("Kernel PCA","the same, in feature space","2nd order there","orthogonal there",PALETTE['purple'],4.15),
      ("ICA","statistically INDEPENDENT","higher order","NOT orthogonal",PALETTE['green'],3.15),
      ("CCA","max correlation ACROSS views","2nd order, cross","per view",PALETTE['amber'],2.15),
      ("LLE","keep local neighbourhoods","local geometry","nonlinear",PALETTE['red'],1.15)]
ax.text(1.6,5.80,"method",ha='center',fontsize=9.5,color=PALETTE['muted'],fontweight='bold')
ax.text(5.1,5.80,"what it maximizes / preserves",ha='center',fontsize=9.5,
        color=PALETTE['muted'],fontweight='bold')
ax.text(8.5,5.80,"statistics used",ha='center',fontsize=9.5,color=PALETTE['muted'],fontweight='bold')
ax.text(10.8,5.80,"axes",ha='center',fontsize=9.5,color=PALETTE['muted'],fontweight='bold')
for name,what,stat,ax_kind,c,y in rows:
    rbox(ax,0.3,y-0.26,2.6,0.56,name,c,fs=10.5)
    ax.text(5.1,y+0.02,what,ha='center',va='center',fontsize=10,color=PALETTE['ink'])
    ax.text(8.5,y+0.02,stat,ha='center',va='center',fontsize=9.5,color=PALETTE['muted'])
    ax.text(10.8,y+0.02,ax_kind,ha='center',va='center',fontsize=9.5,color=PALETTE['muted'])
ax.plot([0.2,11.8],[0.78,0.78],lw=1.0,color=PALETTE['grid'])
ax.text(6,0.40,"Every one of them is still a LINEAR map — except Kernel PCA and LLE,",
        ha='center',fontsize=9.5,color=PALETTE['ink'])
ax.text(6,0.06,"which buy nonlinearity in two completely different ways.",
        ha='center',fontsize=9.5,color=PALETTE['ink'])
save(fig,"f09_family")
