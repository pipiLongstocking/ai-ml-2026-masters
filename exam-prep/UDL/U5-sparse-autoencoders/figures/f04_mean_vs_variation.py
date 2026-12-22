from _hdr import *
use_house_style()
import numpy as np
beta=[0.0,0.5,2.0,8.0]
act=[0.4962,0.2012,0.2001,0.2000]
sd=[0.1566,0.1503,0.1539,0.1572]
err=[0.001769,0.000787,0.000439,0.000458]
x=np.arange(4)
fig,ax=plt.subplots(1,3,figsize=(7.0,2.7))
a=ax[0]
a.bar(x,act,color=PALETTE['blue'],width=.6)
a.axhline(0.2,color=PALETTE['green'],lw=1.2,ls='--')
a.set_title('mean activation',fontsize=8.5); a.set_ylim(0,0.6)
a.annotate(r'$\rho$',xy=(3.45,0.21),fontsize=8,color=PALETTE['green'])
a.annotate('falls to\nthe target',xy=(1.6,0.40),fontsize=7,
           color=PALETTE['blue'],ha='center')
b=ax[1]
b.bar(x,sd,color=PALETTE['amber'],width=.6)
b.set_title('variation (SD)',fontsize=8.5); b.set_ylim(0,0.6)
b.annotate('UNCHANGED',xy=(1.5,0.33),fontsize=8,color=PALETTE['red'],
           ha='center',weight='bold')
c=ax[2]
c.bar(x,err,color=PALETTE['purple'],width=.6)
c.set_title('recon. of PURE NOISE',fontsize=8.5)
c.set_ylim(0,0.0024)
c.annotate('still\nessentially\nperfect',xy=(2.5,0.00135),fontsize=7,
           color=PALETTE['red'],ha='center')
for a_ in ax:
    a_.set_xticks(x); a_.set_xticklabels([r'$\beta$='+str(b) for b in beta],fontsize=7)
    a_.tick_params(labelsize=7)
fig.suptitle('The KL penalty moves where each sigmoid SITS. It does not '
             'close any channel.',fontsize=8.5,color=PALETTE['ink'],y=1.00)
fig.subplots_adjust(top=0.74,wspace=0.42)
save(fig,'f04_mean_vs_variation')
