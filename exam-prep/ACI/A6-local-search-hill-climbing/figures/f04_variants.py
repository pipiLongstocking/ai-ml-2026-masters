from _hdr import *
fig, ax = plt.subplots(figsize=(7.4,3.9))
ax.axis('off'); ax.set_xlim(0,10); ax.set_ylim(0,10)
ax.text(5,9.4,"Four hill-climbing variants, and what each fixes",
        fontsize=11,ha='center',color=PALETTE['ink'],weight='bold')
rows=[("STEEPEST-ASCENT",PALETTE['blue'],
       "always take the BEST neighbour",
       "the baseline — gets stuck at the first local optimum"),
      ("STOCHASTIC",PALETTE['purple'],
       "pick RANDOMLY among the improving moves",
       "decorrelates runs; still stuck at a local optimum"),
      ("SIDEWAYS MOVES",PALETTE['amber'],
       "accept an EQUAL move, up to a limit",
       "crosses plateaux — 14.6% becomes 95.7% on 8-queens"),
      ("RANDOM RESTART",PALETTE['green'],
       "when stuck, START AGAIN from a random state",
       "turns any success rate $p$ into near-certainty in $1/p$ runs")]
y=7.9
for name,col,what,fixes in rows:
    rbox(ax,0.3,y-0.44,3.1,0.88,name,col,fs=8.6)
    ax.text(3.7,y+0.20,what,fontsize=8.8,color=PALETTE['ink'],va='center')
    ax.text(3.7,y-0.26,fixes,fontsize=8.2,color=col,va='center',style='italic')
    y-=1.72
ax.text(5,0.86,"All four keep ONE current state. None keeps a path or a frontier.",
        fontsize=9.2,ha='center',color=PALETTE['blue'],weight='bold')
ax.text(5,0.24,"That is what makes them usable where systematic search "
        "cannot even store the frontier.",
        fontsize=8.5,ha='center',color=PALETTE['muted'])
save(fig,"f04_variants.png")
