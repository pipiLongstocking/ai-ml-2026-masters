from _hdr import *
fig,axs=plt.subplots(1,3,figsize=(10.6,3.5))
import numpy as np
def bridge(ax,strong,title,sub,ants_short,ants_long):
    ax.set_xlim(0,100); ax.set_ylim(0,62); ax.axis('off')
    ax.plot([8],[31],'o',ms=13,color=PALETTE['ink'])
    ax.text(8,20,"NEST",ha='center',fontsize=8.4,weight='bold',
            color=PALETTE['ink'])
    ax.plot([92],[31],'s',ms=13,color=PALETTE['green'])
    ax.text(92,20,"FOOD",ha='center',fontsize=8.4,weight='bold',
            color=PALETTE['green'])
    t=np.linspace(0,1,80)
    sx=8+t*84; sy=31+6*np.sin(np.pi*t)
    lx=8+t*84; ly=31-22*np.sin(np.pi*t)
    ax.plot(sx,sy,color=PALETTE['amber'],lw=1.2+strong*7,
            solid_capstyle='round',zorder=1)
    ax.plot(lx,ly,color=PALETTE['muted'],lw=1.2+(1-strong)*2.2,
            solid_capstyle='round',zorder=1)
    ax.text(50,42,"short path",ha='center',fontsize=8.0,
            color=PALETTE['amber'],weight='bold')
    ax.text(50,5.5,"long path",ha='center',fontsize=8.0,
            color=PALETTE['muted'])
    for f in np.linspace(0.12,0.88,ants_short):
        i=int(f*79); ax.plot(sx[i],sy[i],'o',ms=3.1,
                             color=PALETTE['ink'],zorder=3)
    for f in np.linspace(0.12,0.88,max(ants_long,1)) if ants_long else []:
        i=int(f*79); ax.plot(lx[i],ly[i],'o',ms=3.1,
                             color=PALETTE['ink'],zorder=3)
    ax.set_title(title,fontsize=10.0,color=PALETTE['ink'],weight='bold')
    ax.text(50,-6,sub,ha='center',fontsize=8.2,color=PALETTE['muted'],
            style='italic')
bridge(axs[0],0.0,"1 · no pheromone yet",
       "ants pick at random, so both paths\nget about the same traffic",4,4)
bridge(axs[1],0.45,"2 · the short path turns over faster",
       "ants on it complete more round trips\nin the same time, so they lay"
       " more",6,3)
bridge(axs[2],0.95,"3 · positive feedback",
       "a stronger trail attracts more ants,\nwhich makes it stronger still",
       9,1)
fig.suptitle("Why ants find short paths without anyone measuring anything",
             fontsize=11.0,color=PALETTE['ink'],weight='bold',y=1.02)
save(fig,"f01_double_bridge")
