from _hdr import *
use_house_style()
import numpy as np
fig,ax=plt.subplots(figsize=(6.4,2.7)); ax.axis('off')
ax.set_xlim(0,10); ax.set_ylim(0,4.6)
items=[('binary MNIST\n'+r'$28\times28$', r'$2^{784}\approx 10^{236}$',
        'bins to estimate', PALETTE['blue']),
       ('atoms in the\nobservable universe', r'$\approx 10^{80}$',
        'for comparison', PALETTE['muted']),
       ('a 60,000-image\ntraining set', r'covers $10^{-231}$',
        'of the bins', PALETTE['red'])]
for i,(a,b,c,col) in enumerate(items):
    x=0.4+i*3.3
    rbox(ax,x,3.3,2.7,0.55,a.replace('\n',' '),col,fs=8)
    ax.text(x+1.35,2.95,b,ha='center',va='top',fontsize=12,color=col)
    ax.text(x+1.35,2.05,c,ha='center',va='top',fontsize=8,
            color=PALETTE['muted'])
ax.text(5.0,0.95,'Counting cannot work here. Every training image lands in\n'
        'its own empty bin, and every unseen image gets probability zero.',
        ha='center',va='center',fontsize=8.5,color=PALETTE['ink'],
        linespacing=1.7)
ax.text(5.0,0.15,'This is the curse of dimensionality, stated as a '
        'counting problem.',ha='center',fontsize=7.5,color=PALETTE['muted'])
save(fig,'f02_curse')
