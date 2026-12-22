from _hdr import *
use_house_style()
import numpy as np
fig,ax=plt.subplots(1,2,figsize=(6.6,2.7))
labels=['KL\n'+r'$\beta=0.5$','KL\n'+r'$\beta=3$','L1\n'+r'$\beta=0.5$','L1\n'+r'$\beta=3$']
act=[0.1999,0.2000,0.0519,0.0235]
dead=[0,0,13,15]
cols=[PALETTE['blue'],PALETTE['blue'],PALETTE['red'],PALETTE['red']]
x=np.arange(4)
a=ax[0]
a.bar(x,act,color=cols,width=.6)
a.axhline(0.2,color=PALETTE['green'],lw=1.3,ls='--')
a.annotate(r'target $\rho=0.2$',xy=(1.5,0.215),fontsize=7,color=PALETTE['green'],ha='center')
a.set_xticks(x); a.set_xticklabels(labels,fontsize=7)
a.set_ylabel('mean activation',fontsize=8); a.set_ylim(0,0.26)
a.tick_params(labelsize=7); a.set_title('KL hits the target; L1 overshoots',fontsize=8.5)
for i,v in enumerate(act): a.text(i,v+0.006,f'{v:.4f}',ha='center',fontsize=7)
b=ax[1]
b.bar(x,dead,color=cols,width=.6)
b.set_xticks(x); b.set_xticklabels(labels,fontsize=7)
b.set_ylabel('dead units (of 24)',fontsize=8); b.set_ylim(0,18)
b.tick_params(labelsize=7); b.set_title('and L1 kills units',fontsize=8.5)
for i,v in enumerate(dead): b.text(i,v+0.4,str(v),ha='center',fontsize=7)
b.annotate('none',xy=(0.5,1.1),fontsize=7,color=PALETTE['blue'],ha='center')
fig.suptitle(r'$-\rho/\hat\rho$ diverges as $\hat\rho\to 0$, so KL punishes '
             'a unit for being too QUIET too',fontsize=8.5,color=PALETTE['ink'],y=1.00)
fig.subplots_adjust(top=0.74)
save(fig,'f03_kl_vs_l1')
