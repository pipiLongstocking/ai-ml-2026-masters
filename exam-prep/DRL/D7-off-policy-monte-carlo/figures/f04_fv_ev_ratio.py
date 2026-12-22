from _hdr import *
use_house_style()
import matplotlib.pyplot as plt
fig,ax=plt.subplots(figsize=(8.4,3.6)); ax.axis('off')
ax.set_xlim(0,10); ax.set_ylim(0,4.3)
seq=[("A","$a_0$,1",PALETTE['blue']),("B","$b_0$,0",PALETTE['muted']),
     ("A","$a_1$,2",PALETTE['blue']),("T","",PALETTE['green'])]
for i,(s,lab,c) in enumerate(seq):
    x=0.9+i*2.3
    circ=Circle((x,3.3),0.33,fill=False,ec=c,lw=2.0); ax.add_patch(circ)
    ax.text(x,3.3,s,ha='center',va='center',fontsize=12,fontweight='bold',color=c)
    if lab:
        arrow(ax,(x+0.36,3.3),(x+1.94,3.3),PALETTE['muted'],1.3,'-|>')
        ax.text(x+1.15,3.62,lab,ha='center',va='center',fontsize=9,color=PALETTE['ink'])
for i,(x,r) in enumerate([(0.9,"2"),(3.2,"0.5"),(5.5,"1.5")]):
    ax.text(x+1.15,2.92,f"$\\rho={r}$",ha='center',va='center',fontsize=9,color=PALETTE['purple'])
ax.text(0.9,2.35,"$t=0$:  $G_0=3$,   $\\rho_{0:2}=2(0.5)(1.5)=1.5$",
        ha='left',va='center',fontsize=10.5,color=PALETTE['ink'])
ax.text(0.9,1.95,"$t=2$:  $G_2=2$,   $\\rho_{2:2}=1.5$",
        ha='left',va='center',fontsize=10.5,color=PALETTE['ink'])
rbox(ax,0.6,0.95,4.2,0.62,"FIRST VISIT",PALETTE['blue'],fs=10.5)
ax.text(2.7,0.60,"$1.5(3)=4.5$,  then $4.5/1.5 = 3$",ha='center',va='center',
        fontsize=10,color=PALETTE['ink'])
ax.text(2.7,0.22,"one sample",ha='center',va='center',fontsize=9,color=PALETTE['muted'])
rbox(ax,5.2,0.95,4.2,0.62,"EVERY VISIT",PALETTE['amber'],fs=10.5)
ax.text(7.3,0.60,"$(4.5+3)/(1.5+1.5) = 2.5$",ha='center',va='center',
        fontsize=10,color=PALETTE['ink'])
ax.text(7.3,0.22,"two samples, but CORRELATED",ha='center',va='center',
        fontsize=9,color=PALETTE['muted'])
save(fig,"f04_fv_ev_ratio")
