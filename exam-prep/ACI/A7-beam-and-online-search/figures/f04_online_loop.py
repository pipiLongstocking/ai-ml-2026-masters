from _hdr import *
fig,ax=plt.subplots(figsize=(10.2,4.4))
ax.axis('off'); ax.set_xlim(0,100); ax.set_ylim(0,100)
# OFFLINE strip
ax.text(2,94,"OFFLINE",fontsize=11,color=PALETTE['blue'],weight='bold')
steps=[("PLAN","the whole route,\nby simulation"),
       ("THEN","execute it"),
       ("DONE","")]
xs=[12,44,74]
for (t,sub),x in zip(steps,xs):
    if not sub:
        ax.text(x+7,80,t,fontsize=9.5,ha='center',color=PALETTE['green'],
                weight='bold'); continue
    rbox(ax,x,72,22,16,t+"\n"+sub,PALETTE['blue'],fs=8.6)
arrow(ax,(34,80),(44,80),PALETTE['muted'])
arrow(ax,(66,80),(74,80),PALETTE['muted'])
ax.text(50,66,"all the thinking happens before the first step is taken",
        fontsize=8.6,ha='center',color=PALETTE['muted'],style='italic')
# ONLINE loop
ax.text(2,56,"ONLINE",fontsize=11,color=PALETTE['amber'],weight='bold')
loop=[("ACT",14),("OBSERVE",36),("UPDATE\nthe map",58),("DECIDE\none step",80)]
for t,x in loop:
    rbox(ax,x,30,18,16,t,PALETTE['amber'],fs=8.8)
for x in (32,54,76):
    arrow(ax,(x,38),(x+4,38),PALETTE['muted'])
# the loop-back
ax.plot([89,89,23],[30,23,23],color=PALETTE['amber'],lw=1.6,
        solid_joinstyle='round')
ax.annotate("",xy=(23,30),xytext=(23,23),
            arrowprops=dict(arrowstyle='-|>',color=PALETTE['amber'],lw=1.6))
ax.text(56,17.5,"and round again, for every single step",
        fontsize=8.6,ha='center',color=PALETTE['amber'],weight='bold')
ax.text(50,7,"OFFLINE SEARCH PAYS IN COMPUTATION.   "
        "ONLINE SEARCH PAYS IN ACTIONS —\nand actions are slow, "
        "sometimes irreversible, and occasionally unsafe.",
        fontsize=9.6,ha='center',color=PALETTE['ink'],weight='bold')
ax.set_title("Planning and execution: separate, or interleaved",
             fontsize=11.5,color=PALETTE['ink'],weight='bold',pad=6)
fig.tight_layout(); save(fig,"f04_online_loop.png")
