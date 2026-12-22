from _hdr import *
use_house_style()
import numpy as np
L=np.arange(1,13); k=3
plain=L*(k-1)+1; dil=(k-1)*(2**L-1)+1
fig,ax=plt.subplots(1,2,figsize=(6.9,2.7))
a=ax[0]
a.plot(L,plain,'o-',color=PALETTE['red'],lw=2,ms=4,label='plain causal')
a.plot(L,dil,'s-',color=PALETTE['green'],lw=2,ms=4,label='dilated 1,2,4,...')
a.set_yscale('log'); a.set_xlabel('layers',fontsize=8)
a.set_ylabel('receptive field (samples)',fontsize=8)
a.legend(fontsize=7,frameon=False,loc='upper left')
a.tick_params(labelsize=7)
a.set_title(r'$1+L(k{-}1)$  vs  $1+(k{-}1)(2^L{-}1)$',fontsize=8.5,
            color=PALETTE['ink'])
a.annotate('linear',xy=(8.4,5.2),fontsize=7.5,color=PALETTE['red'])
a.annotate('exponential',xy=(5.6,900),fontsize=7.5,color=PALETTE['green'])
b=ax[1]; b.axis('off'); b.set_xlim(0,11.6); b.set_ylim(0,10)
DILS=[1,2,4,8]
NS=17
for r in range(4):
    y=8.4-r*2.0
    for i in range(NS):
        b.add_patch(plt.Circle((0.45+i*0.56,y),0.115,color=PALETTE['grid'],zorder=1))
    reach=[NS-1]
    for dd in reversed(DILS[:r+1]):
        nr=set()
        for pt in reach:
            for t in range(k):
                q=pt-t*dd
                if q>=0: nr.add(q)
        reach=sorted(nr)
    for i in reach:
        b.add_patch(plt.Circle((0.45+i*0.56,y),0.115,color=PALETTE['blue'],zorder=2))
    b.text(9.95,y,'after %d layer%s\n(d up to %d)'%(r+1,'' if r==0 else 's',DILS[r]),
           fontsize=6.5,va='center',color=PALETTE['muted'])
b.text(5.6,9.6,'each layer doubles the reach',
       ha='center',fontsize=8,color=PALETTE['ink'])
b.text(4.6,0.5,'after 4 layers: 31 inputs, contiguous, no holes',
       ha='center',fontsize=7.5,color=PALETTE['green'])
b.text(4.6,-0.2,'drop the dilation-1 layer and the span develops 14 holes',
       ha='center',fontsize=7.5,color=PALETTE['red'])
b.set_ylim(-0.6,10)
save(fig,'f02_dilation')
