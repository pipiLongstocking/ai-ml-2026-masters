from _hdr import *
from collections import deque
GRID=["S.#.......",
      ".#...##...",
      ".#.#....#.",
      "...#.##.#.",
      "##.#....#.",
      "...#.##...",
      ".#....#.#.",
      ".#.##.#.#.",
      "......#..G"]
H=len(GRID); W=len(GRID[0])
def nbrs(p):
    r,c=p
    for dr,dc in ((-1,0),(1,0),(0,-1),(0,1)):
        nr,nc=r+dr,c+dc
        if 0<=nr<H and 0<=nc<W and GRID[nr][nc]!='#': yield (nr,nc)
start=(0,0); goal=(H-1,W-1)
d={start:0}; par={start:None}; q=deque([start])
while q:
    p=q.popleft()
    for n in nbrs(p):
        if n not in d: d[n]=d[p]+1; par[n]=p; q.append(n)
opt=[]; cur=goal
while cur is not None: opt.append(cur); cur=par[cur]
opt.reverse()
# online DFS with physical backtracking: record the ACTUAL walk
seen={start}; parent={start:None}; cur=start; walk=[start]
while cur!=goal:
    nxt=None
    for n in nbrs(cur):
        if n not in seen: nxt=n; break
    if nxt is not None:
        seen.add(nxt); parent[nxt]=cur; cur=nxt
    else:
        cur=parent[cur]
    walk.append(cur)

fig,(a1,a2)=plt.subplots(1,2,figsize=(10.2,4.3))
def board(ax,title,path,col,sub):
    for r in range(H):
        for c in range(W):
            ax.add_patch(Rectangle((c,H-1-r),1,1,
                facecolor=('#3B4654' if GRID[r][c]=='#' else PALETTE['fill']),
                edgecolor='white',lw=0.8))
    xs=[c+0.5 for r,c in path]; ys=[H-1-r+0.5 for r,c in path]
    ax.plot(xs,ys,'-',color=col,lw=2.0,alpha=0.85,
            solid_capstyle='round')
    ax.plot(xs[0],ys[0],'o',color=PALETTE['green'],ms=9)
    ax.plot(xs[-1],ys[-1],'*',color=PALETTE['red'],ms=16)
    ax.set_xlim(0,W); ax.set_ylim(0,H); ax.set_aspect('equal')
    ax.set_xticks([]); ax.set_yticks([])
    for sp in ax.spines.values(): sp.set_visible(False)
    ax.set_title(title,fontsize=10.2,color=PALETTE['ink'],weight='bold',pad=8)
    ax.text(W/2,-0.75,sub,ha='center',fontsize=9.0,color=col,weight='bold')
board(a1,"OFFLINE:  the map is known",opt,PALETTE['blue'],
      f"BFS plans the shortest route: {len(opt)-1} moves")
a1.text(W/2,-1.65,"the planning itself costs NO movement",
        ha='center',fontsize=8.2,color=PALETTE['muted'],style='italic')
board(a2,"ONLINE:  the map is discovered",walk,PALETTE['amber'],
      f"the robot actually walks {len(walk)-1} moves")
a2.text(W/2,-1.65,f"{(len(walk)-1)/(len(opt)-1):.1f}× the optimum — "
        "every backtrack is a real step",
        ha='center',fontsize=8.2,color=PALETTE['red'],style='italic')
fig.tight_layout()
save(fig,"f03_online_vs_offline.png")
print("optimal",len(opt)-1,"online",len(walk)-1)
