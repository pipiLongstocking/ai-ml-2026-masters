from _hdr import *
use_house_style()
import numpy as np
bins=[4,8,16,32,64,128,200,400]
train=[-0.1064,-0.2764,-0.3471,-0.3872,-0.4645,-0.6618,-0.8892,-1.2560]
held =[-0.1225,-0.2781,None,None,None,None,None,None]
x=np.arange(len(bins))
fig,ax=plt.subplots(figsize=(6.2,3.0))
ax.plot(x,train,'o-',color=PALETTE['blue'],lw=2,ms=5,label='training NLL')
fin=[i for i,v in enumerate(held) if v is not None]
ax.plot([x[i] for i in fin],[held[i] for i in fin],'s-',
        color=PALETTE['green'],lw=2,ms=5,label='held-out NLL')
TOP=0.62
for i,v in enumerate(held):
    if v is None:
        ax.annotate('',xy=(x[i],TOP),xytext=(x[i],-0.33),
                    arrowprops=dict(arrowstyle='-|>',color=PALETTE['red'],lw=1.5))
ax.axhline(-0.3357,color=PALETTE['muted'],lw=1.2,ls='--')
ax.annotate('the true density itself',xy=(0.15,-0.46),fontsize=7.5,
            color=PALETTE['muted'])
ax.text(4.6,TOP+0.03,r'held-out NLL $=+\infty$   (real data called impossible)',
        ha='center',va='bottom',fontsize=8.5,color=PALETTE['red'],weight='bold')
ax.annotate('training NLL keeps\nfalling — the model is\nmemorising',
            xy=(5.75,-1.02),fontsize=7.5,color=PALETTE['blue'],ha='right')
ax.set_xticks(x); ax.set_xticklabels(bins,fontsize=8)
ax.set_xlabel('histogram bins (200 training points)',fontsize=8.5)
ax.set_ylabel('negative log-likelihood\n(lower is better)',fontsize=8.5)
ax.set_ylim(-1.42,TOP+0.02); ax.set_xlim(-0.5,7.5)
ax.legend(fontsize=7.5,frameon=False,loc='lower left')
ax.tick_params(labelsize=7.5)
ax.set_title('A histogram memorises the training set',
             fontsize=9.5,color=PALETTE['ink'],pad=18)
save(fig,'f01_histogram_fails')
