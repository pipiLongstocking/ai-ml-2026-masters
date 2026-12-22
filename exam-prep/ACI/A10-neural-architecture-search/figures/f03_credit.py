from _hdr import *
use_house_style()
fig,ax=plt.subplots(figsize=(7.2,3.5))
ev=[5,10,20,40,80,200,500]
mod=[0.320,0.419,0.566,0.689,0.809,0.894,0.942]
blu=[0.735,0.791,0.828,0.896,0.936,0.964,0.979]
P=PALETTE
ax.semilogx(ev,mod,'o-',color=P['red'],lw=2.0,ms=5,label='MODULE quality')
ax.semilogx(ev,blu,'s-',color=P['blue'],lw=2.0,ms=5,label='BLUEPRINT quality')
ax.axhline(1.0,color=P['muted'],lw=0.8,ls=':')
ax.axvline(5,color=P['amber'],lw=1.4,ls='--')
ax.annotate("the slides' worked\nexamples live here\n(3-5 networks)",
            xy=(5,0.33),xytext=(12,0.22),fontsize=7.0,color=P['amber'],
            arrowprops=dict(arrowstyle='->',color=P['amber'],lw=1.0))
ax.set_xlabel('networks assembled and evaluated per generation',fontsize=8)
ax.set_ylabel('rank correlation with TRUE quality',fontsize=8)
ax.set_ylim(0.0,1.08); ax.set_xticks(ev); ax.set_xticklabels([str(e) for e in ev])
ax.legend(fontsize=7.2,loc='lower right',framealpha=0.95)
ax.set_title('shared fitness recovers blueprints well and modules badly',
             fontsize=8.6,color=P['ink'])
ax.text(5.6,0.76,'0.735',fontsize=6.8,color=P['blue'])
ax.text(5.6,0.28,'0.320',fontsize=6.8,color=P['red'])
ax.text(200,0.52,'one blueprint per network,\nbut FOUR modules share\nthe credit',
        fontsize=6.8,color=P['muted'],ha='center')
save(fig,'f03_credit')
