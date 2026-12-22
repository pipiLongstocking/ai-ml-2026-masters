from _hdr import *
use_house_style()
fig,ax=plt.subplots(figsize=(6.8,3.0)); ax.axis('off')
ax.set_xlim(0,10); ax.set_ylim(0,6.2)
rbox(ax,0.3,4.9,2.5,0.6,'input image',PALETTE['muted'],fs=8)
rbox(ax,3.6,4.9,2.9,0.6,'VERTICAL stack',PALETTE['blue'],fs=8)
rbox(ax,3.6,3.1,2.9,0.6,'HORIZONTAL stack',PALETTE['green'],fs=8)
rbox(ax,7.4,3.1,2.3,0.6,'next layer',PALETTE['amber'],fs=8)
arrow(ax,(2.9,5.2),(3.5,5.2),PALETTE['muted'],1.2,'-|>')
arrow(ax,(1.55,4.85),(1.55,3.45),PALETTE['muted'],1.2,'-|>')
arrow(ax,(1.55,3.4),(3.5,3.4),PALETTE['muted'],1.2,'-|>')
arrow(ax,(5.05,4.85),(5.05,3.75),PALETTE['red'],1.6,'-|>')
ax.text(5.2,4.33,'the vertical stream feeds in',fontsize=7,color=PALETTE['red'])
arrow(ax,(6.6,3.4),(7.3,3.4),PALETTE['muted'],1.2,'-|>')
ax.text(3.6,4.60,'every row STRICTLY ABOVE — a $\\lceil k/2\\rceil\\times k$ conv,\n'
        'shifted down one row so row $i$ cannot see itself',
        fontsize=7,color=PALETTE['blue'],va='top',linespacing=1.5)
ax.text(3.6,2.80,'the CURRENT ROW, left of centre only —\n'
        'a $1\\times\\lceil k/2\\rceil$ masked conv',
        fontsize=7,color=PALETTE['green'],va='top',linespacing=1.5)
ax.text(5.0,1.45,'Between them the two streams cover EXACTLY the causal set:\n'
        'every row above, plus the current row to the left.',
        ha='center',fontsize=8.5,color=PALETTE['ink'],linespacing=1.7)
ax.text(5.0,0.45,'Measured at 6 layers: 0 blind spots, 0 future pixels leaked, '
        '312 pixels seen\nagainst the single stack\'s 282 with 30 blind.',
        ha='center',fontsize=7.5,color=PALETTE['green'],linespacing=1.6)
ax.set_ylim(-0.25,6.2)
save(fig,'f05_twostream')
