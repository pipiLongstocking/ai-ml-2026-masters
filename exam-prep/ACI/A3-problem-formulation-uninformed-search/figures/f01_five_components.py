from _hdr import *
fig, ax = plt.subplots(figsize=(7.4,4.1))
ax.axis('off'); ax.set_xlim(0,10); ax.set_ylim(0,10)
rows=[("INITIAL STATE","where the agent starts","In(Arad)",PALETTE['blue']),
      ("ACTIONS(s)","what is applicable in s","{Go(Sibiu), Go(Timisoara), Go(Zerind)}",PALETTE['green']),
      ("RESULT(s,a)","the transition model","RESULT(In(Arad), Go(Sibiu)) = In(Sibiu)",PALETTE['amber']),
      ("IS-GOAL(s)","the goal test","IsGoal(In(Bucharest)) = Yes",PALETTE['purple']),
      ("c(s,a,s')","the path cost","cost(In(Arad), Go(Sibiu)) = 140 km",PALETTE['red'])]
y=8.9
for name, what, eg, col in rows:
    rbox(ax, 0.2, y-0.52, 2.5, 1.04, name, col, fs=9.5)
    ax.text(2.95, y+0.16, what, fontsize=9, color=PALETTE['muted'], va='center')
    ax.text(2.95, y-0.30, eg, fontsize=8.3, color=PALETTE['ink'],
            va='center', family='monospace')
    y -= 1.62
ax.text(5.0, 0.55, "Five components. Write all five before you choose an algorithm.",
        fontsize=9.5, color=PALETTE['ink'], ha='center', weight='bold')
ax.text(5.0, 0.05, "Miss one and the problem is not well formulated — and no "
        "search can fix that.",
        fontsize=8.8, color=PALETTE['muted'], ha='center')
save(fig,"f01_five_components.png")
