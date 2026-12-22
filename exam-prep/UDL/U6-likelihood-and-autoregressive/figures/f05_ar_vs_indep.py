from _hdr import *
use_house_style()
import numpy as np
names=['independent\n(8 params)','first-order Markov\n(15 params)',
       'full-history AR\n(255 params)','true entropy\n(the floor)']
vals=[5.546289,3.689553,3.722274,3.652111]
cols=[PALETTE['red'],PALETTE['green'],PALETTE['amber'],PALETTE['muted']]
fig,ax=plt.subplots(figsize=(6.2,2.9))
x=np.arange(4)
ax.bar(x,vals,color=cols,width=.62)
ax.axhline(3.652111,color=PALETTE['muted'],lw=1.2,ls='--')
for i,v in enumerate(vals):
    ax.text(i,v+0.09,'%.3f'%v,ha='center',fontsize=8.5,color=PALETTE['ink'])
ax.set_xticks(x); ax.set_xticklabels(names,fontsize=7.5)
ax.set_ylabel('held-out NLL per image\n(nats, lower is better)',fontsize=8.5)
ax.set_ylim(0,6.5); ax.tick_params(labelsize=7.5)
ax.annotate('wastes 1.86 nats\n= 2.7 bits per image',xy=(0.42,4.8),
            fontsize=7.5,color=PALETTE['red'])
ax.annotate('17x the parameters,\nand WORSE',xy=(2.55,4.55),
            fontsize=7.5,color=PALETTE['amber'],ha='center')
ax.set_title('8 correlated bits: modelling the dependence is worth 2.7 bits',
             fontsize=9.5,color=PALETTE['ink'])
save(fig,'f05_ar_vs_indep')
