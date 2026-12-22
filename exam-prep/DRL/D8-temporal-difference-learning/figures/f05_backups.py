from _hdr import *
use_house_style()
import matplotlib.pyplot as plt
fig,ax=plt.subplots(figsize=(8.6,3.6)); ax.axis('off')
ax.set_xlim(0,12); ax.set_ylim(0,4.4)
def node(x,y,c,r=0.14,fill=False):
    ax.add_patch(Circle((x,y),r,fill=fill,fc=c if fill else 'white',ec=c,lw=1.8))
specs=[("SARSA",PALETTE['green'],1.4,"$R+\\gamma Q(S',A')$","the action actually taken"),
       ("EXPECTED SARSA",PALETTE['blue'],5.0,"$R+\\gamma\\sum_a \\pi(a|S')Q(S',a)$","all of them, weighted"),
       ("Q-LEARNING",PALETTE['amber'],9.2,"$R+\\gamma\\max_a Q(S',a)$","only the best one")]
for name,c,x,tgt,note in specs:
    ax.text(x,4.15,name,ha='center',fontsize=11,color=c,fontweight='bold')
    node(x,3.55,c,fill=True)
    ax.text(x-0.32,3.55,"$(S,A)$",ha='right',va='center',fontsize=9,color=PALETTE['muted'])
    ax.plot([x,x],[3.41,2.85],lw=1.5,color=c)
    ax.add_patch(Circle((x,2.70),0.13,fill=False,ec=PALETTE['muted'],lw=1.4))
    ax.text(x+0.28,2.70,"$S'$",va='center',fontsize=9,color=PALETTE['muted'])
    if name=="SARSA":
        ax.plot([x,x],[2.57,2.05],lw=1.8,color=c)
        node(x,1.90,c,fill=True)
        ax.text(x+0.30,1.90,"$A'$",va='center',fontsize=9,color=c)
    elif name=="EXPECTED SARSA":
        for dx,w in [(-0.65,0.7),(0.0,0.2),(0.65,0.1)]:
            ax.plot([x,x+dx],[2.57,2.05],lw=0.8+3.2*w,color=c,alpha=0.85)
            node(x+dx,1.90,c,fill=True)
            ax.text(x+dx,1.58,f"{w}",ha='center',fontsize=8,color=c)
    else:
        for dx,best in [(-0.65,False),(0.0,True),(0.65,False)]:
            ax.plot([x,x+dx],[2.57,2.05],lw=2.4 if best else 0.8,
                    color=c if best else PALETTE['grid'])
            node(x+dx,1.90,c if best else PALETTE['grid'],fill=best)
        ax.text(x,1.58,"max",ha='center',fontsize=8.5,color=c,fontweight='bold')
    ax.text(x,1.08,tgt,ha='center',fontsize=9.5,color=PALETTE['ink'])
    ax.text(x,0.66,note,ha='center',fontsize=9,color=PALETTE['muted'],style='italic')
ax.text(6.0,0.12,"ON-POLICY  —  on-policy or off, as $\\pi$ chooses  —  OFF-POLICY",
        ha='center',fontsize=10,color=PALETTE['ink'])
save(fig,"f05_backups")
