from _hdr import *
use_house_style()
fig,ax=plt.subplots(figsize=(7.4,3.6)); ax.set_xlim(-4,104); ax.set_ylim(-11,54); ax.axis('off')
P=PALETTE
leaves=[-1,8,-3,-1,2,1,-3,4]
lmax=[max(leaves[i],leaves[i+1]) for i in range(0,8,2)]
lmin=[min(lmax[i],lmax[i+1]) for i in range(0,4,2)]
root=max(lmin)
def node(x,y,v,kind,hot=False):
    c={'MAX':P['blue'],'MIN':P['red']}[kind]
    if kind=='MAX':
        ax.add_patch(plt.Rectangle((x-3.6,y-2.8),7.2,5.6,fill=True,
            fc=P['fill'] if not hot else '#FFE8B0',ec=c,lw=2.0 if hot else 1.3))
    else:
        ax.add_patch(plt.Circle((x,y),3.2,fill=True,
            fc=P['fill'] if not hot else '#FFE8B0',ec=c,lw=2.0 if hot else 1.3))
    ax.text(x,y,str(v),fontsize=8.0,color=c,ha='center',va='center',weight='bold')
for i,v in enumerate(leaves):
    x=8+i*12.0
    ax.text(x,4,str(v),fontsize=8.4,color=P['muted'],ha='center',va='center')
    ax.plot([x,14+ (i//2)*24.0],[7,14.0],color=P['grid'],lw=0.9)
for i,v in enumerate(lmax):
    x=14+i*24.0
    node(x,17,v,'MAX')
    ax.plot([x,26+(i//2)*48.0],[20,28.5],color=P['grid'],lw=0.9)
for i,v in enumerate(lmin):
    x=26+i*48.0
    node(x,32,v,'MIN',hot=(v==root))
    ax.plot([x,50],[35,43.5],color=P['green'] if v==root else P['grid'],
            lw=2.2 if v==root else 0.9)
node(50,47,root,'MAX',hot=True)
ax.text(-3,47,'MAX',fontsize=8.4,color=P['blue'],weight='bold',va='center')
ax.text(-3,32,'MIN',fontsize=8.4,color=P['red'],weight='bold',va='center')
ax.text(-3,17,'MAX',fontsize=8.4,color=P['blue'],weight='bold',va='center')
ax.text(-3,4,'leaves',fontsize=8.0,color=P['muted'],va='center')
ax.text(103,47,'minimax value',fontsize=7.4,color=P['green'],ha='right',va='center')
ax.annotate('the best leaf is 8 — and MAX never gets it, because',
            xy=(20,1.8),xytext=(60,-5.4),fontsize=7.6,color=P['red'],
            ha='center',
            arrowprops=dict(arrowstyle='->',color=P['red'],lw=1.0,
                            connectionstyle='arc3,rad=0.18'))
ax.text(60,-8.4,'MIN moves in between and steers into the −1 subtree',
        fontsize=7.6,color=P['red'],ha='center')
save(fig,'f02_minimax_tree')
