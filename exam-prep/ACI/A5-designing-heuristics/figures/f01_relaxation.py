from _hdr import *
fig, ax = plt.subplots(figsize=(7.4,4.0))
ax.axis('off'); ax.set_xlim(0,10); ax.set_ylim(0,10)
ax.text(5,9.5,"Every admissible heuristic here is the EXACT cost of a relaxed problem",
        fontsize=10.5,ha='center',color=PALETTE['ink'],weight='bold')
rbox(ax,0.4,7.2,9.2,1.3,
     "THE REAL RULE:   a tile moves A $\\to$ B only if  (a) A is adjacent to B  AND  (b) B is blank",
     PALETTE['ink'],fs=8.4)
cols=[(0.4,PALETTE['red'],"drop (a) AND (b)","tiles teleport anywhere",
       "$h_1$ = misplaced tiles","$h_1(S) = 8$"),
      (3.6,PALETTE['amber'],"drop (b) only","tiles pass through each other",
       "$h_2$ = Manhattan distance","$h_2(S) = 18$"),
      (6.8,PALETTE['green'],"drop nothing","the real puzzle",
       "$h^{*}$ = the true cost","(expensive to get)")]
for x,col,drop,what,hname,val in cols:
    rbox(ax,x,5.2,2.8,1.0,drop,col,fs=9.4)
    ax.text(x+1.4,4.72,what,fontsize=8.6,ha='center',color=PALETTE['muted'])
    ax.text(x+1.4,3.95,hname,fontsize=10,ha='center',color=col,weight='bold')
    ax.text(x+1.4,3.35,val,fontsize=9.4,ha='center',color=PALETTE['ink'])
    arrow(ax,(x+1.4,7.1),(x+1.4,6.3),col,lw=1.5)
ax.text(5,2.35,r"$h_1(n) \;\leq\; h_2(n) \;\leq\; h^{*}(n)$  for every state $n$",
        fontsize=12,ha='center',color=PALETTE['ink'])
ax.text(5,1.5,"fewer rules dropped  $\\Rightarrow$  harder relaxed problem  $\\Rightarrow$  "
        "larger $h$  $\\Rightarrow$  better heuristic",
        fontsize=9.2,ha='center',color=PALETTE['blue'])
ax.text(5,0.65,"and it can never exceed $h^{*}$, because the relaxed problem allows\n"
        "every move the real one does and more",
        fontsize=8.8,ha='center',color=PALETTE['muted'],va='top')
save(fig,"f01_relaxation.png")
