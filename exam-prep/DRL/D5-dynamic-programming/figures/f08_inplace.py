from _hdr import *
use_house_style()
fig,ax=plt.subplots(figsize=(8.6,3.9)); ax.set_xlim(0,10); ax.set_ylim(0,4.3); ax.axis("off")
P=PALETTE
ax.text(2.4,4.05,"NOT-IN-PLACE  (two arrays)",ha="center",fontsize=10.5,
        color=P['blue'],fontweight="bold")
rbox(ax,0.3,2.85,1.9,0.6,"$V_1$: Cool 2, Warm 1",P['muted'],fs=8.5)
rbox(ax,2.5,2.85,1.8,0.6,"$V_2$: write here",P['blue'],fs=8.5)
arrow(ax,(2.25,3.15),(2.45,3.15),P['muted'],1.3)
ax.text(2.4,2.55,r"$V_2(\mathrm{Warm}) = 0.5[1+0.9(2)] + 0.5[1+0.9(1)]$",
        ha="center",va="top",fontsize=9,color=P['ink'])
ax.text(2.4,2.10,r"$= 2.35$",ha="center",va="top",fontsize=11,
        color=P['blue'],fontweight="bold")
ax.text(2.4,1.60,"both updates read the SAME old numbers",ha="center",va="top",
        fontsize=9,color=P['muted'])
ax.plot([5,5],[0.6,3.9],color=P['grid'],lw=1.2,ls=(0,(4,4)))
ax.text(7.6,4.05,"IN-PLACE  (one array)",ha="center",fontsize=10.5,
        color=P['amber'],fontweight="bold")
rbox(ax,6.6,2.85,2.0,0.6,"$V$: Cool 3.35, Warm 1",P['amber'],fs=8.5)
ax.text(7.6,2.55,r"$V(\mathrm{Warm}) = 0.5[1+0.9(\mathbf{3.35})] + 0.5[1+0.9(1)]$",
        ha="center",va="top",fontsize=9,color=P['ink'])
ax.text(7.6,2.10,r"$= 2.9575$",ha="center",va="top",fontsize=11,
        color=P['amber'],fontweight="bold")
ax.text(7.6,1.60,"Warm reads Cool's BRAND NEW value",ha="center",va="top",
        fontsize=9,color=P['muted'])
ax.text(5.0,0.78,"SAME FIXED POINT, DIFFERENT INTERMEDIATE NUMBERS",
        ha="center",fontsize=11,color=P['ink'],fontweight="bold")
ax.text(5.0,0.36,"In-place propagates information faster, so it usually converges in fewer sweeps.\n"
                 "Write down which convention a question uses before you compute anything.",
        ha="center",va="top",fontsize=9,color=P['muted'])
save(fig,"f08_inplace.png")
