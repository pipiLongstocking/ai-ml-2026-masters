from _hdr import *
use_house_style()
fig,axes=plt.subplots(1,2,figsize=(7.6,3.0))
P=PALETTE
ax=axes[0]
moves=['Left','Main','Right']
vals=[17,18,18]
cols=[P['muted'],P['green'],P['green']]
ax.bar(moves,vals,color=cols,width=0.56)
ax.axhline(18,color=P['green'],lw=1.2,ls='--')
for i,(m,v) in enumerate(zip(moves,vals)):
    ax.text(i,v+0.15,str(v),ha='center',fontsize=9,color=P['ink'],weight='bold')
ax.set_ylim(15.0,19.6)
ax.set_ylabel('backed-up minimax value',fontsize=7.6)
ax.set_title('the castle answer is a TIE',fontsize=8.6,color=P['ink'])
ax.text(1.0,19.05,'two moves guarantee 18',fontsize=7.6,color=P['green'],
        ha='center',weight='bold')
ax=axes[1]
lbl=['Main','Left','Right']
pct=[76.5,14.3,9.1]
ax.barh(range(3),pct,color=[P['green'],P['amber'],P['red']],height=0.56)
ax.set_yticks(range(3)); ax.set_yticklabels(lbl,fontsize=8)
for i,v in enumerate(pct):
    ax.text(v+1.4,i,f'{v:.1f}%',va='center',fontsize=8,color=P['ink'])
ax.set_xlim(0,100); ax.set_ylim(2.7,-0.95)
ax.set_xlabel('share of 625 integer weightings where this move is best',
              fontsize=7.2)
ax.set_title('and it depends on the weights you invented',
             fontsize=8.6,color=P['ink'])
ax.text(48,2.52,'the slides’ answer is NOT optimal in 16.5% of them',
        fontsize=7.4,color=P['red'],ha='center',weight='bold')
fig.tight_layout()
save(fig,'f04_fragile')
