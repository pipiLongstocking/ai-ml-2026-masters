from _hdr import *
fig, ax = plt.subplots(figsize=(7.4,3.9))
ax.axis('off'); ax.set_xlim(0,10); ax.set_ylim(0,10)
rows=[("h(n) = 0","always optimal, but slow","identical to uniform-cost search",
       PALETTE['muted']),
      ("admissible but weak","optimal","explores many nodes",PALETTE['blue']),
      ("admissible and informative","optimal AND efficient","the target",
       PALETTE['green']),
      ("overestimating","may be faster","CAN LOSE OPTIMALITY",PALETTE['red']),
      ("inconsistent","optimal, with care","may need nodes REOPENED",
       PALETTE['amber'])]
y=8.8
for name,eff,note,col in rows:
    rbox(ax, 0.2, y-0.52, 3.3, 1.04, name, col, fs=9.2)
    ax.text(3.75, y+0.17, eff, fontsize=9, color=PALETTE['ink'], va='center')
    ax.text(3.75, y-0.30, note, fontsize=8.6, color=col, va='center',
            style='italic')
    y -= 1.66
ax.text(5.0, 0.62, "A good heuristic is like a helpful guide.", fontsize=9.8,
        ha='center', color=PALETTE['ink'], weight='bold')
ax.text(5.0, 0.08, "It does not lie about the distance, but it gives enough "
        "direction to avoid exploring everywhere.",
        fontsize=8.8, ha='center', color=PALETTE['muted'])
save(fig,"f03_heuristic_quality.png")
