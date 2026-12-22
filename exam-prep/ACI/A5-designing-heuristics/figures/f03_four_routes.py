from _hdr import *
fig, ax = plt.subplots(figsize=(7.4,3.8))
ax.axis('off'); ax.set_xlim(0,10); ax.set_ylim(0,10)
ax.text(5,9.4,"Four ways to get an admissible heuristic",fontsize=11,
        ha='center',color=PALETTE['ink'],weight='bold')
rows=[("RELAXED PROBLEMS",PALETTE['green'],
       "drop a rule, solve the easier game exactly",
       "8-puzzle: tiles teleport $\\to$ $h_1$;  tiles overlap $\\to$ $h_2$"),
      ("PATTERN DATABASES",PALETTE['blue'],
       "solve a SUBPROBLEM for every configuration, store the costs",
       "e.g. get tiles 1-4 home, ignoring the rest; then look it up"),
      ("LANDMARKS",PALETTE['purple'],
       "pre-compute exact distances to a few chosen hub states",
       "road networks: distance via a major city, not every corner"),
      ("LEARNING FROM EXPERIENCE",PALETTE['amber'],
       "solve many instances, fit a predictor of the remaining cost",
       "features, or a neural net; used where design by hand fails")]
y=7.9
for name,col,what,eg in rows:
    rbox(ax,0.3,y-0.46,3.5,0.92,name,col,fs=9.0 if len(name)<20 else 7.8)
    ax.text(4.1,y+0.19,what,fontsize=8.8,color=PALETTE['ink'],va='center')
    ax.text(4.1,-0.26+y,eg,fontsize=8.2,color=col,va='center',style='italic')
    y-=1.75
ax.text(5,0.72,"The first three are admissible BY CONSTRUCTION.",
        fontsize=9.4,ha='center',color=PALETTE['green'],weight='bold')
ax.text(5,0.12,"A learned heuristic is not — it must be checked, or used "
        "knowing optimality may be lost.",
        fontsize=8.6,ha='center',color=PALETTE['red'])
save(fig,"f03_four_routes.png")
