from _hdr import *
use_house_style()
fig,axes=plt.subplots(1,2,figsize=(7.4,3.0))
P=PALETTE
for ax,(title,pick,col) in zip(axes,
      [('WHAT STUDENTS DO','chase the +5',P['red']),
       ('WHAT MINIMAX DOES','take the guaranteed +3',P['green'])]):
    ax.set_xlim(0,100); ax.set_ylim(0,56); ax.axis('off')
    ax.text(50,53,title,fontsize=8.8,color=col,ha='center',weight='bold')
    leaves=[('+3',18),('+5',40),('-2',62),('+4',84)]
    for t,x in leaves:
        ax.text(x,6,t,fontsize=9.0,color=P['muted'],ha='center')
    for x0,xm in [(18,29),(40,29),(62,73),(84,73)]:
        ax.plot([x0,xm],[10,22],color=P['grid'],lw=0.9)
    for v,x in [('+3',29),('-2',73)]:
        ax.add_patch(plt.Circle((x,26),4.4,fc=P['fill'],ec=P['red'],lw=1.4))
        ax.text(x,26,v,fontsize=8.4,color=P['red'],ha='center',va='center',
                weight='bold')
        ax.plot([x,51],[31,42],color=P['grid'],lw=0.9)
    ax.add_patch(plt.Rectangle((46,42),10,7,fc=P['fill'],ec=P['blue'],lw=1.6))
    ax.text(51,45.5,'+3',fontsize=8.6,color=P['blue'],ha='center',va='center',
            weight='bold')
    if 'STUDENTS' in title:
        ax.plot([51,29],[42,31],color=P['red'],lw=2.4)
        ax.plot([29,40],[22,10],color=P['red'],lw=2.4,ls='--')
        ax.text(50,16,'"the +5 is over here!"',fontsize=7.6,color=P['red'],
                ha='center',style='italic')
        ax.text(50,1,'but MIN moves next, and MIN plays +3',
                fontsize=7.6,color=P['red'],ha='center',weight='bold')
    else:
        ax.plot([51,29],[42,31],color=P['green'],lw=2.4)
        ax.plot([29,18],[22,10],color=P['green'],lw=2.4)
        ax.text(50,16,'left branch is worth +3',fontsize=7.6,color=P['green'],
                ha='center',style='italic')
        ax.text(50,1,'max(+3, −2) = +3  —  still the right move',
                fontsize=7.6,color=P['green'],ha='center',weight='bold')
fig.suptitle('MAX maximises the MINIMUM — a branch is worth what you get '
             'AFTER the opponent replies',fontsize=8.6,color=P['ink'],y=0.99)
fig.tight_layout(rect=[0,0,1,0.93])
save(fig,'f03_the_mistake')
