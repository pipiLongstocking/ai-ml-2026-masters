from _hdr import *
fig, axes = plt.subplots(1,2, figsize=(7.4,3.5))
POS={1:(0.10,0.50),2:(0.50,0.16),3:(0.50,0.90),4:(0.50,0.50),5:(0.92,0.50)}
EDG=[(1,3,100),(1,4,100),(1,2,70),(3,5,125),(4,5,50),(2,5,245)]
cfg=[("Greedy best-first   f(n) = h(n)",{1:60,2:120,3:30,4:40,5:0},
      [1,3,5],225,PALETTE['red']),
     ("A*   f(n) = g(n) + h(n)",{1:60,2:120,3:70,4:40,5:0},
      [1,4,5],150,PALETTE['green'])]
for ax,(title,h,path,cost,col) in zip(axes,cfg):
    ax.axis('off'); ax.set_xlim(0,1); ax.set_ylim(0,1)
    pe=set(zip(path,path[1:]))
    for a,b,c in EDG:
        hot=(a,b) in pe
        ax.plot([POS[a][0],POS[b][0]],[POS[a][1],POS[b][1]],
                color=col if hot else PALETTE['grid'],
                lw=3.0 if hot else 1.2, zorder=1)
        mx,my=(POS[a][0]+POS[b][0])/2,(POS[a][1]+POS[b][1])/2
        ax.text(mx,my+0.045,str(c),fontsize=8,ha='center',
                color=col if hot else PALETTE['muted'],
                weight='bold' if hot else 'normal')
    for n,(x,y) in POS.items():
        on = n in path
        ax.add_patch(Circle((x,y),0.075,facecolor=col if on else 'white',
                     edgecolor=col if on else PALETTE['muted'],
                     lw=2.0 if on else 1.2, zorder=3))
        ax.text(x,y,str(n),fontsize=10,ha='center',va='center',zorder=4,
                color='white' if on else PALETTE['ink'],weight='bold')
        ax.text(x,y-0.135,f"h={h[n]}",fontsize=7.8,ha='center',
                color=PALETTE['muted'],zorder=4)
    ax.set_title(title,fontsize=9.6,color=PALETTE['ink'],pad=6)
    ax.text(0.5,-0.19,f"returns {'-'.join(map(str,path))}   cost {cost}",
            fontsize=10,ha='center',color=col,weight='bold',
            transform=ax.transAxes)
fig.suptitle("Same graph. One heuristic value differs. The answers differ by 75.",
             fontsize=10.5, color=PALETTE['ink'], y=1.0)
fig.tight_layout(rect=[0,0.09,1,0.95])
save(fig,"f01_greedy_vs_astar.png")
