from _hdr import *
fig, ax = plt.subplots(figsize=(7.4,4.2))
ax.axis('off'); ax.set_xlim(0,10); ax.set_ylim(0,10)
rbox(ax, 2.0, 6.3, 3.2, 1.35, "performance\nelement", PALETTE['blue'], fs=9.5)
rbox(ax, 0.5, 2.3, 3.0, 1.35, "learning\nelement", PALETTE['green'], fs=9.5)
rbox(ax, 6.5, 6.3, 2.9, 1.35, "critic", PALETTE['amber'], fs=9.5)
rbox(ax, 5.9, 2.3, 3.2, 1.35, "problem\ngenerator", PALETTE['purple'], fs=9.5)
ax.add_patch(FancyBboxPatch((0.3,8.55),9.4,1.0, boxstyle="round,pad=0.06",
             facecolor=PALETTE['fill'], edgecolor=PALETTE['ink'], lw=1.2))
ax.text(5.0, 9.05, "ENVIRONMENT", fontsize=10, color=PALETTE['ink'],
        ha='center', va='center', weight='bold')
arrow(ax,(2.6,8.5),(2.6,7.7),PALETTE['blue'])
ax.text(2.33,8.1,"percepts",fontsize=8.5,color=PALETTE['muted'],ha='right',va='center')
arrow(ax,(4.6,7.7),(4.6,8.5),PALETTE['blue'])
ax.text(4.85,8.1,"actions",fontsize=8.5,color=PALETTE['muted'],va='center')
arrow(ax,(7.95,8.5),(7.95,7.7),PALETTE['amber'])
ax.text(8.22,8.1,"what happened",fontsize=8.5,color=PALETTE['muted'],va='center')
# critic -> learning element  (down the right, then left)
ax.plot([7.95,7.95],[6.25,4.45], color=PALETTE['amber'], lw=1.8, solid_capstyle='round')
ax.plot([7.95,2.0],[4.45,4.45], color=PALETTE['amber'], lw=1.8, solid_capstyle='round')
arrow(ax,(2.0,4.45),(2.0,3.70),PALETTE['amber'])
ax.text(3.9,4.12,"feedback: how is it doing?",fontsize=8.5,
        color=PALETTE['amber'],ha='center')
# learning element -> performance element
arrow(ax,(2.0,3.68),(2.6,6.25),PALETTE['green'])
ax.text(0.95,5.25,"changes to the\nperformance\nelement",fontsize=8.5,
        color=PALETTE['green'],ha='center',va='center')
# learning element -> problem generator
arrow(ax,(3.55,2.97),(5.85,2.97),PALETTE['green'])
ax.text(4.7,3.25,"what to find out",fontsize=8.5,color=PALETTE['muted'],ha='center')
# problem generator -> performance element
arrow(ax,(6.3,3.70),(4.75,6.25),PALETTE['purple'])
ax.text(5.72,5.75,"try this one\ninstead",fontsize=8.5,
        color=PALETTE['purple'],ha='left',va='center')
ax.text(5.0, 1.35, "The problem generator deliberately suggests SUB-OPTIMAL actions.",
        fontsize=9.5, color=PALETTE['purple'], ha='center', weight='bold')
ax.text(5.0, 0.62, "Without it the agent locks on to a lucky early estimate and never "
        "finds out\nwhat it was wrong about.", fontsize=9,
        color=PALETTE['ink'], ha='center', va='center')
save(fig,"f04_learning_agent.png")
