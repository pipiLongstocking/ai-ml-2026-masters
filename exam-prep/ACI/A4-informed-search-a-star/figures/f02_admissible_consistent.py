from _hdr import *
fig, ax = plt.subplots(figsize=(7.4,3.5))
ax.axis('off'); ax.set_xlim(0,10); ax.set_ylim(0,10)
ax.text(2.6, 9.3, "ADMISSIBLE", fontsize=11, color=PALETTE['green'],
        ha='center', weight='bold')
ax.text(2.6, 8.55, r"$0 \leq h(n) \leq h^{*}(n)$", fontsize=11,
        ha='center', color=PALETTE['ink'])
ax.text(2.6, 7.75, "never OVERESTIMATES\nthe cost to the goal",
        fontsize=9, ha='center', color=PALETTE['muted'], va='top')
ax.text(7.4, 9.3, "CONSISTENT", fontsize=11, color=PALETTE['blue'],
        ha='center', weight='bold')
ax.text(7.4, 8.55, r"$h(n) \leq c(n,a,n') + h(n')$", fontsize=11,
        ha='center', color=PALETTE['ink'])
ax.text(7.4, 7.75, "the estimate may not FALL FASTER\nthan the step that caused it",
        fontsize=9, ha='center', color=PALETTE['muted'], va='top')
ax.plot([5.0,5.0],[0.9,9.6], color=PALETTE['grid'], lw=1.0, ls='--')
# the triangle
ox, oy = 1.4, 2.0
ax.add_patch(Circle((ox,oy),0.26,facecolor=PALETTE['blue'],zorder=3))
ax.text(ox,oy,"n",fontsize=9,color='white',ha='center',va='center',
        zorder=4,weight='bold')
ax.add_patch(Circle((ox+2.6,oy),0.26,facecolor=PALETTE['blue'],zorder=3))
ax.text(ox+2.6,oy,"n'",fontsize=9,color='white',ha='center',va='center',
        zorder=4,weight='bold')
ax.add_patch(Circle((ox+1.3,oy+2.5),0.26,facecolor=PALETTE['green'],zorder=3))
ax.text(ox+1.3,oy+2.5,"G",fontsize=9,color='white',ha='center',va='center',
        zorder=4,weight='bold')
arrow(ax,(ox+0.3,oy),(ox+2.3,oy),PALETTE['ink'],lw=1.6)
ax.text(ox+1.3,oy-0.42,r"$c(n,a,n')$",fontsize=9,ha='center',color=PALETTE['ink'])
ax.plot([ox+0.18,ox+1.12],[oy+0.2,oy+2.3],color=PALETTE['muted'],lw=1.3,ls=':')
ax.text(ox+0.30,oy+1.35,r"$h(n)$",fontsize=9,color=PALETTE['muted'],ha='right')
ax.plot([ox+2.44,ox+1.48],[oy+0.2,oy+2.3],color=PALETTE['muted'],lw=1.3,ls=':')
ax.text(ox+2.36,oy+1.35,r"$h(n')$",fontsize=9,color=PALETTE['muted'],ha='left')
ax.text(2.6, 0.95, "it is the TRIANGLE INEQUALITY", fontsize=9.5,
        ha='center', color=PALETTE['blue'], weight='bold')
# the implication
ax.text(7.4, 5.80, "every CONSISTENT heuristic\nis ADMISSIBLE",
        fontsize=10, ha='center', color=PALETTE['green'], va='center',
        weight='bold')
ax.text(7.4, 4.86, "(provided $h$ at the goal is 0)", fontsize=8.5,
        ha='center', color=PALETTE['muted'])
ax.text(7.4, 3.40, "every ADMISSIBLE heuristic\nneed NOT be consistent",
        fontsize=10, ha='center', color=PALETTE['red'], va='center',
        weight='bold')
ax.text(7.4, 2.05, "the implication runs ONE WAY only", fontsize=9,
        ha='center', color=PALETTE['ink'], style='italic')
arrow(ax,(7.4,4.46),(7.4,4.06),PALETTE['green'],lw=1.6)
save(fig,"f02_admissible_consistent.png")
