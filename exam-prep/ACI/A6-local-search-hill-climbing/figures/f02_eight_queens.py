from _hdr import *
fig, axes = plt.subplots(1,2,figsize=(7.4,3.8))
ROWS=[4,3,2,5,4,3,2,3]
def conflicts(q):
    n=len(q); c=0
    for i in range(n):
        for j in range(i+1,n):
            if q[i]==q[j] or abs(q[i]-q[j])==abs(i-j): c+=1
    return c
q=[r-1 for r in ROWS]
best=list(q); best[6]=0
boards=[(q,"the slide's board","$h = 17$",PALETTE['red']),
        (best,"after one best move","$h = 12$",PALETTE['amber'])]
for ax,(b,title,hv,col) in zip(axes,boards):
    ax.set_xlim(0,8); ax.set_ylim(0,8); ax.set_aspect('equal')
    for r in range(8):
        for c in range(8):
            ax.add_patch(Rectangle((c,r),1,1,
                facecolor=(PALETTE['fill'] if (r+c)%2 else 'white'),
                edgecolor=PALETTE['grid'],lw=0.5))
    pairs=[(i,j) for i in range(8) for j in range(i+1,8)
           if b[i]==b[j] or abs(b[i]-b[j])==abs(i-j)]
    for i,j in pairs:
        ax.plot([i+0.5,j+0.5],[b[i]+0.5,b[j]+0.5],
                color=PALETTE['red'],lw=1.0,alpha=0.45,zorder=2)
    attacked={i for p in pairs for i in p}
    for c in range(8):
        ax.add_patch(Circle((c+0.5,b[c]+0.5),0.30,zorder=4,
            facecolor=(PALETTE['red'] if c in attacked else PALETTE['green']),
            edgecolor='white',lw=1.0))
    ax.set_xticks([x+0.5 for x in range(8)])
    ax.set_xticklabels(list("ABCDEFGH"),fontsize=7.5)
    ax.set_yticks([y+0.5 for y in range(8)])
    ax.set_yticklabels(range(1,9),fontsize=7.5)
    ax.tick_params(length=0)
    for sp in ax.spines.values(): sp.set_visible(False)
    ax.set_title(f"{title}\n{hv}   ({len(pairs)} red lines)",
                 fontsize=9.6,color=col,pad=8)
fig.suptitle("$h$ = conflicting pairs of queens. 56 successors; 8 of them tie at 12.",
             fontsize=10.2,color=PALETTE['ink'],y=0.99)
fig.tight_layout(rect=[0,0,1,0.93])
save(fig,"f02_eight_queens.png")
