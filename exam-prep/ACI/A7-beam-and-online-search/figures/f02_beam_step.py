from _hdr import *
fig,ax=plt.subplots(figsize=(10.2,4.2))
ax.axis('off'); ax.set_xlim(0,100); ax.set_ylim(0,100)
rbox(ax,3,76,20,18,"CURRENT BEAM, k = 2\n\nState A   h = 12\nState B   h = 12",
     PALETTE['blue'],fs=8.4)
arrow(ax,(23,85),(31,85),PALETTE['muted'])
rbox(ax,31,76,22,18,"EXPAND BOTH\n\n56 successors of A\n56 successors of B",
     PALETTE['purple'],fs=8.4)
arrow(ax,(53,85),(61,85),PALETTE['muted'])
rbox(ax,61,76,22,18,"ONE POOL\n\n112 candidates,\nranked TOGETHER",
     PALETTE['amber'],fs=8.4)
# the prune
arrow(ax,(72,76),(72,66),PALETTE['muted'])
rbox(ax,56,50,32,15,"KEEP THE BEST k = 2\n\nboth best are h = 7,\nand BOTH COME FROM A",
     PALETTE['green'],fs=8.4)
ax.text(72,45,"so State B is dropped completely",fontsize=8.6,ha='center',
        color=PALETTE['red'],style='italic',weight='bold')
# contrast panel
rbox(ax,3,50,42,15,
     "k INDEPENDENT HILL CLIMBS would keep\nthe best successor of A and the best\n"
     "successor of B — one each, forever",
     PALETTE['muted'],fs=8.4)
ax.plot([24,48],[50,50],lw=0,alpha=0)
ax.text(50,34,"THE ONE IDEA:  a beam ranks all k×b successors in a single pool,\n"
        "so a promising branch may take over every slot.",
        fontsize=10.2,ha='center',color=PALETTE['ink'],weight='bold')
ax.text(50,22,"That is what “sharing information across the beam” means, and it is\n"
        "the whole difference from running k searches side by side.",
        fontsize=9.0,ha='center',color=PALETTE['muted'])
ax.text(50,10,"It is also the weakness: with nothing to stop it, the beam can pile\n"
        "every slot into one region and lose its diversity.",
        fontsize=9.0,ha='center',color=PALETTE['red'],style='italic')
ax.set_title("One step of local beam search, k = 2, on the h = 17 board",
             fontsize=11.5,color=PALETTE['ink'],weight='bold',pad=10)
fig.tight_layout(); save(fig,"f02_beam_step.png")
