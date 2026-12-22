from _hdr import *
use_house_style()
import numpy as np
fig,ax=plt.subplots(figsize=(6.9,3.2)); ax.axis('off')
ax.set_xlim(0,10); ax.set_ylim(0,10)
rows=[
 ('RNN / char-RNN','O(1)','unlimited','NO',PALETTE['red']),
 ('MADE (masked MLP)','O(D)','full input','YES',PALETTE['green']),
 ('masked 1D conv','O(1)','$1+L(k{-}1)$','YES',PALETTE['amber']),
 ('WaveNet (dilated)','O(1)','$1+(k{-}1)(2^L{-}1)$','YES',PALETTE['green']),
 ('PixelCNN','O(1)','2D, with a BLIND SPOT','YES',PALETTE['red']),
 ('Gated PixelCNN','O(1)','2D, no blind spot','YES',PALETTE['green']),
 ('PixelCNN++','O(1)','+ downsampling','YES',PALETTE['green']),
 ('PixelSNAIL (attention)','O(1)','UNLIMITED','YES',PALETTE['green']),
]
ax.text(0.15,9.5,'model',fontsize=8,color=PALETTE['ink'],weight='bold')
ax.text(3.5,9.5,'params',fontsize=8,color=PALETTE['ink'],weight='bold')
ax.text(5.0,9.5,'receptive field',fontsize=8,color=PALETTE['ink'],weight='bold')
ax.text(8.75,9.5,'parallel train',fontsize=8,color=PALETTE['ink'],
        weight='bold',ha='center')
ax.plot([0.1,9.9],[9.15,9.15],color=PALETTE['grid'],lw=1)
for i,(n,p,rf,par,col) in enumerate(rows):
    y=8.6-i*0.95
    ax.text(0.15,y,n,fontsize=7.5,color=PALETTE['ink'])
    ax.text(3.5,y,p,fontsize=7.5,color=PALETTE['muted'])
    ax.text(5.0,y,rf,fontsize=7.5,color=col)
    ax.text(8.75,y,par,ha='center',fontsize=7.5,color=PALETTE['green'] if par=='YES'
            else PALETTE['red'],weight='bold')
ax.plot([0.1,9.9],[0.78,0.78],color=PALETTE['grid'],lw=1)
ax.text(5.0,0.35,'Every row below the first trains in ONE parallel pass. '
        'Every row, without exception,\nsamples in D sequential passes.',
        ha='center',va='top',fontsize=8,color=PALETTE['ink'],linespacing=1.6)
ax.set_ylim(-0.6,10)
save(fig,'f07_family')
