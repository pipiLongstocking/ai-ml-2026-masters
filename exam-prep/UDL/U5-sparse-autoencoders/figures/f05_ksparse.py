from _hdr import *
use_house_style()
import numpy as np
k=[1,2,4,6,8,12,16]
e=[0.452121,0.277304,0.079917,0.015311,0.006252,0.003489,0.001769]
fig,ax=plt.subplots(figsize=(5.4,2.7))
ax.plot(k,e,'o-',color=PALETTE['blue'],lw=2,ms=5)
ax.axhline(0.000439,color=PALETTE['red'],lw=1.4,ls='--')
ax.annotate('KL penalty, however hard applied:  0.000439',
            xy=(2.0,0.00050),fontsize=7.5,color=PALETTE['red'],va='bottom')
ax.axvline(8,color=PALETTE['muted'],lw=1,ls=':')
ax.annotate('k = input dimension',xy=(8.3,0.22),fontsize=7,color=PALETTE['muted'])
ax.set_yscale('log')
ax.set_xlabel('units allowed to fire per sample (code width 16)',fontsize=8)
ax.set_ylabel('reconstruction error\n(pure 8-D noise)',fontsize=8)
ax.tick_params(labelsize=7)
ax.set_title('A hard top-$k$ constraint DOES restrict capacity',
             fontsize=9,color=PALETTE['ink'])
save(fig,'f05_ksparse')
