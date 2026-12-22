from _hdr import *
use_house_style()
import numpy as np
fig,ax=plt.subplots(figsize=(6.6,3.0)); ax.axis('off')
ax.set_xlim(0,10); ax.set_ylim(-0.55,5)
def col(x,n,vals,lab,r=0.13):
    ys=np.linspace(4.25,1.15,n)
    for y,v in zip(ys,vals):
        c=PALETTE['amber'] if v>0.5 else PALETTE['grid']
        ax.add_patch(plt.Circle((x,y),r,color=c,ec=PALETTE['muted'],lw=.5))
    ax.text(x,0.78,lab,ha='center',va='top',fontsize=8,
            color=PALETTE['ink'],linespacing=1.5)
col(1.1,6,np.ones(6)*0.3,'input\n6 units')
H=np.zeros(14); H[[2,9]]=1.0
col(3.5,14,H,'code\n14 units\n(OVERCOMPLETE)',r=0.10)
col(5.9,6,np.ones(6)*0.3,'output\n6 units')
ax.text(3.5,4.68,'only 2 of 14 strongly on for THIS input',ha='center',
        fontsize=8,color=PALETTE['amber'],weight='bold')
ax.text(6.9,4.1,'A different input lights\na different pair.',ha='left',
        va='top',fontsize=7.5,color=PALETTE['muted'],linespacing=1.6)
ax.text(6.9,3.0,r'$\hat\rho_j=\frac{1}{m}\sum_i h_j(x_i)$',ha='left',
        va='top',fontsize=9,color=PALETTE['ink'])
ax.text(6.9,2.25,'is a BATCH statistic:\none number per unit,\nacross the whole batch\n'
        '-- never per sample.',ha='left',va='top',fontsize=7.5,
        color=PALETTE['muted'],linespacing=1.6)
arrow(ax,(1.45,2.7),(3.05,2.7),PALETTE['muted'],1.2,'-|>')
arrow(ax,(3.95,2.7),(5.45,2.7),PALETTE['muted'],1.2,'-|>')
ax.text(0.15,-0.38,'A wide code behaving like a narrow one -- but a DIFFERENT '
        'narrow one per input.',fontsize=7.5,color=PALETTE['muted'])
save(fig,'f06_sparse_anatomy')
