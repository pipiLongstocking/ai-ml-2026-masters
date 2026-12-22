from _hdr import *
use_house_style()
fig,ax=plt.subplots(figsize=(8.8,4.3)); ax.set_xlim(0,10); ax.set_ylim(0,5.0); ax.axis("off")
P=PALETTE
ax.text(2.5,4.75,"POLICY ITERATION",ha="center",fontsize=11.5,color=P['blue'],fontweight="bold")
ax.text(7.5,4.75,"VALUE ITERATION",ha="center",fontsize=11.5,color=P['green'],fontweight="bold")
ax.plot([5,5],[0.3,4.5],color=P['grid'],lw=1.2,ls=(0,(4,4)))
for i in range(3):
    y=3.9-i*1.15
    rbox(ax,0.35,y,2.3,0.52,f"evaluate to θ",P['blue'],fs=9)
    rbox(ax,2.85,y,1.75,0.52,"improve",P['amber'],fs=9)
    if i<2: arrow(ax,(1.5,y),(1.5,y-0.63),P['muted'],1.3)
    arrow(ax,(2.70,y+0.26),(2.83,y+0.26),P['muted'],1.3)
ax.text(2.5,0.30,"many sweeps, THEN one greedy step",ha="center",fontsize=9,color=P['muted'])
for i in range(6):
    y=4.05-i*0.62
    rbox(ax,5.5,y,3.9,0.40,r"one backup with $\max_a$  (evaluate + improve)",P['green'],fs=8.5)
    if i<5: arrow(ax,(7.45,y),(7.45,y-0.22),P['muted'],1.1)
ax.text(7.5,0.30,"improvement folded INTO every backup",ha="center",fontsize=9,color=P['muted'])
save(fig,"f07_eval_vs_iter.png")
