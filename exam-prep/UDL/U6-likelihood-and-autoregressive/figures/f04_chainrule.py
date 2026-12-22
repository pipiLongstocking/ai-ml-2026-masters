from _hdr import *
use_house_style()
fig,ax=plt.subplots(figsize=(6.6,3.1)); ax.axis('off')
ax.set_xlim(0,10); ax.set_ylim(0,5)
ax.text(5.0,4.62,r'$p(x_1,x_2,x_3,x_4) = p(x_1)\,p(x_2\mid x_1)\,'
        r'p(x_3\mid x_1,x_2)\,p(x_4\mid x_1,x_2,x_3)$',
        ha='center',fontsize=11,color=PALETTE['ink'])
ax.text(5.0,4.12,'an identity, true of EVERY joint distribution. '
        'No independence assumed.',ha='center',fontsize=8,
        color=PALETTE['green'],style='italic')
import numpy as np
xs=[1.2,3.4,5.6,7.8]
for i,x in enumerate(xs):
    rbox(ax,x-0.52,2.55,1.04,0.5,r'$x_%d$'%(i+1),PALETTE['blue'],fs=10)
for i in range(4):
    for j in range(i):
        ax.annotate('',xy=(xs[i]-0.56,2.80-0.06*j),xytext=(xs[j]+0.56,2.80-0.06*j),
                    arrowprops=dict(arrowstyle='-|>',color=PALETTE['muted'],
                                    lw=0.9,connectionstyle='arc3,rad=%.2f'%(-0.22-0.14*j)))
ax.text(5.0,1.62,'every variable conditions on every earlier one:\n'
        'a fully connected Bayes net, which is no constraint at all',
        ha='center',va='top',fontsize=8,color=PALETTE['muted'],linespacing=1.6)
ax.text(5.0,0.80,'The chain rule alone saves NOTHING: unrestricted conditionals\n'
        r'need $2^D-1$ parameters, exactly as many as the full joint table.',
        ha='center',va='top',fontsize=8.5,color=PALETTE['red'],linespacing=1.7)
ax.text(5.0,-0.42,'The saving comes from the CONDITIONAL MODEL — sharing one '
        'network across all of them.',ha='center',va='top',fontsize=8,
        color=PALETTE['ink'])
ax.set_ylim(-0.95,5)
save(fig,'f04_chainrule')
