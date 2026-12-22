from _hdr import *
import numpy as np
fig, ax = plt.subplots(figsize=(7.4,3.8))
x=np.linspace(0,10,900)
y=(2.2*np.exp(-((x-1.6)/0.8)**2)+3.6*np.exp(-((x-4.3)/0.9)**2)
   +5.4*np.exp(-((x-7.6)/1.1)**2)+1.1*np.exp(-((x-9.4)/0.5)**2)+0.6)
ax.plot(x,y,color=PALETTE['blue'],lw=2.4)
ax.fill_between(x,0,y,color=PALETTE['fill'],alpha=0.6)
ann=[(7.6,"GLOBAL MAXIMUM\nwhat you want",PALETTE['green'],0,0.75),
     (4.3,"local maximum\nhill climbing stops here",PALETTE['red'],0,0.75),
     (1.6,"local maximum",PALETTE['red'],0,0.70)]
for xv,lab,col,dx,dy in ann:
    yv=float(np.interp(xv,x,y))
    ax.plot([xv],[yv],'o',color=col,ms=9,zorder=5)
    ax.annotate(lab,xy=(xv,yv),xytext=(xv+dx,yv+dy),ha='center',
                fontsize=8.6,color=col,weight='bold')
ax.annotate("shoulder: a flat ledge,\nnot a maximum",
            xy=(9.15,float(np.interp(9.15,x,y))),
            xytext=(8.05,4.55),ha='center',fontsize=8.4,
            color=PALETTE['amber'],weight='bold',
            arrowprops=dict(arrowstyle='->',color=PALETTE['amber'],lw=1.3))
ax.annotate("",xy=(4.1,float(np.interp(4.1,x,y))),
            xytext=(3.0,float(np.interp(3.0,x,y))),
            arrowprops=dict(arrowstyle='-|>',color=PALETTE['ink'],lw=2.0))
ax.text(3.05,float(np.interp(3.0,x,y))-0.45,"a climber starting here\nnever "
        "sees the global maximum",fontsize=8.2,color=PALETTE['ink'],
        va='top',ha='center')
ax.set_ylim(0,7.3); ax.set_xlim(0,10)
ax.set_xlabel("state space  (one dimension, for drawing)")
ax.set_ylabel("objective function")
ax.set_xticks([])
ax.set_title("Hill climbing is local. It can only see its own neighbours.",
             fontsize=10.5,color=PALETTE['ink'],pad=12)
fig.tight_layout()
save(fig,"f01_landscape.png")
