from _hdr import *
use_house_style()
fig,ax=plt.subplots(figsize=(8.6,3.6)); ax.set_xlim(0,10); ax.set_ylim(0,4.2); ax.axis("off")
P=PALETTE
rbox(ax,0.4,2.5,2.1,0.85,"D4\nthe equations",P['muted'],fs=10.5)
rbox(ax,3.0,2.5,2.1,0.85,"D5\nDP: solve them",P['blue'],fs=10.5)
rbox(ax,5.6,2.5,2.1,0.85,"D7-D8\nMonte Carlo",P['green'],fs=10.5)
rbox(ax,8.0,2.5,1.7,0.85,"D9\nTD",P['amber'],fs=10.5)
for a,b in [(2.55,2.95),(5.15,5.55),(7.75,7.95)]:
    arrow(ax,(a,2.92),(b,2.92),P['muted'],1.6)
ax.text(1.45,2.3,"what a value IS",ha="center",va="top",fontsize=9,color=P['muted'])
ax.text(4.05,2.3,"known model\nfull sweeps",ha="center",va="top",fontsize=9,color=P['blue'])
ax.text(6.65,2.3,"no model\nwhole episodes",ha="center",va="top",fontsize=9,color=P['green'])
ax.text(8.85,2.3,"no model\nno episodes",ha="center",va="top",fontsize=9,color=P['amber'])
ax.text(5.0,1.05,"EVERY ONE OF THEM IS THE SAME BACKUP",
        ha="center",fontsize=12,color=P['ink'],fontweight="bold")
ax.text(5.0,0.58,r"$V(s) \leftarrow \mathrm{expected}\ [\,r + \gamma V(s')\,]$"
                 "\nDP computes that expectation exactly; everything later approximates it",
        ha="center",va="top",fontsize=9.5,color=P['muted'])
ax.text(5.0,3.95,"DP is where the Bellman equations stop being definitions and start being algorithms",
        ha="center",fontsize=9.5,color=P['muted'])
save(fig,"f01_dp_place.png")
