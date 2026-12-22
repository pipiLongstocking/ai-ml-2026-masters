from _hdr import *
use_house_style()
fig,ax=plt.subplots(figsize=(7.4,3.2)); ax.set_xlim(0,100); ax.set_ylim(0,50); ax.axis('off')
P=PALETTE
ax.text(32,47,'NORMAL SEARCH',fontsize=9.4,color=P['blue'],ha='center',weight='bold')
ax.text(74,47,'ADVERSARIAL SEARCH',fontsize=9.4,color=P['red'],ha='center',weight='bold')
rows=[('number of agents','usually one','at least two'),
      ('goal','reach a goal state','win / maximize utility'),
      ('environment','passive','strategic and competitive'),
      ('next state depends on','our action','our action AND the opponent’s'),
      ('example','route finding','chess')]
for i,(a,b,c) in enumerate(rows):
    y=39-i*7.0
    ax.text(2,y,a,fontsize=7.6,color=P['ink'],va='center',weight='bold')
    ax.text(32,y,b,fontsize=7.6,color=P['blue'],va='center',ha='center')
    ax.text(74,y,c,fontsize=7.6,color=P['red'],va='center',ha='center')
    ax.plot([0,100],[y-3.5,y-3.5],color=P['grid'],lw=0.6)
ax.plot([0,100],[42.5,42.5],color=P['muted'],lw=1.0)
ax.text(50,1.5,'the question changes from "what gets me closer to my goal?" to '
        '"what will my opponent do to stop me?"',
        fontsize=8.0,color=P['ink'],ha='center',weight='bold')
save(fig,'f01_normal_vs_adv')
