from _hdr import *
use_house_style()
fig,axes=plt.subplots(1,3,figsize=(7.6,2.9),sharey=True)
P=PALETTE
data=[("20,736\nwhole networks",[0.8051,0.8479,0.8842,0.8970],
       [0.8049,0.8746,0.8972,0.9102],0.9105),
      ("1.7 x 10^14",[0.7994,0.8671,0.9209,0.9556],
       [0.7665,0.8546,0.8910,0.9466],0.9705),
      ("4.1 x 10^27",[0.7765,0.8561,0.9156,0.9615],
       [0.7451,0.8301,0.8732,0.9394],0.9861)]
bud=[50,200,400,2000]; x=np.arange(4)
for ax,(title,co,dn,ceil) in zip(axes,data):
    ax.bar(x-0.19,co,0.36,color=P['green'],label='CoDeepNEAT')
    ax.bar(x+0.19,dn,0.36,color=P['muted'],label='DeepNEAT')
    ax.axhline(ceil,color=P['red'],lw=1.1,ls='--')
    ax.text(-0.42,ceil+0.006,'ceiling',fontsize=6.0,color=P['red'],ha='left')
    ax.set_xticks(x); ax.set_xticklabels([str(b) for b in bud],fontsize=6.8)
    ax.set_title(title,fontsize=7.6,color=P['ink'])
    ax.set_ylim(0.70,1.09)
    ax.set_xlabel('evaluation budget',fontsize=7.0)
    win='DeepNEAT wins' if dn[-1]>co[-1] else 'CoDeepNEAT wins'
    ax.text(1.5,1.045,win,fontsize=7.6,ha='center',weight='bold',
            color=P['red'] if dn[-1]>co[-1] else P['green'])
axes[0].set_ylabel('true fitness of best genome found',fontsize=7.4)

fig.suptitle('the decomposition pays only when the whole-network space '
             'is too big to search directly',fontsize=8.4,color=P['ink'],y=1.00)
h,l=axes[0].get_legend_handles_labels()
fig.legend(h,l,fontsize=7.2,loc='lower center',ncol=2,frameon=False,
           bbox_to_anchor=(0.5,-0.015))
fig.tight_layout(rect=[0,0.07,1,0.93])
save(fig,'f04_when_it_pays')
