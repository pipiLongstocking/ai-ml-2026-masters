from _hdr import *
fig, ax = plt.subplots(figsize=(7.4,3.6))
ax.axis('off'); ax.set_xlim(0,10); ax.set_ylim(0,10)
ax.text(2.4, 9.4, "THE WORLD", fontsize=10, color=PALETTE['ink'],
        ha='center', weight='bold')
ax.text(7.3, 9.4, "THE SEARCH TREE", fontsize=10, color=PALETTE['ink'],
        ha='center', weight='bold')
ax.plot([4.85,4.85],[0.6,9.0], color=PALETTE['grid'], lw=1.2, ls='--')
rbox(ax, 1.25, 5.6, 2.3, 1.3, "Sibiu", PALETTE['blue'], fs=11)
ax.text(2.4, 5.05, "ONE state:\na configuration\nof the world",
        fontsize=8.8, color=PALETTE['muted'], ha='center', va='top')
for i,(x,g,par) in enumerate([(5.5,'g = 140','via Arad'),(7.9,'g = 297','via Oradea')]):
    rbox(ax, x, 5.6, 1.9, 1.3, "Sibiu", PALETTE['amber'], fs=10)
    ax.text(x+0.95, 5.25, g, fontsize=8.5, color=PALETTE['amber'],
            ha='center', va='top', family='monospace')
    ax.text(x+0.95, 4.72, par, fontsize=8.3, color=PALETTE['muted'],
            ha='center', va='top')
    arrow(ax,(x+0.95, 7.6),(x+0.95, 6.95), PALETTE['muted'], lw=1.3)
    rbox(ax, x-0.1, 7.6, 2.1, 0.95, par.replace('via ',''), PALETTE['muted'], fs=9)
ax.text(7.3, 3.60, "TWO nodes. Same state, different paths.",
        fontsize=9.0, color=PALETTE['amber'], ha='center', weight='bold')
ax.text(7.3, 2.95, "n.STATE  n.PARENT  n.ACTION  n.PATH-COST",
        fontsize=7.6, color=PALETTE['ink'], ha='center', family='monospace')
ax.text(5.0, 1.75, "A STATE is a configuration of the world.\n"
        "A NODE is a bookkeeping record in the search tree.",
        fontsize=9.3, color=PALETTE['ink'], ha='center', va='center')
ax.text(5.0, 0.55, "Two different nodes can carry the same state. A state "
        "never carries a parent.",
        fontsize=8.8, color=PALETTE['muted'], ha='center')
save(fig,"f02_node_vs_state.png")
