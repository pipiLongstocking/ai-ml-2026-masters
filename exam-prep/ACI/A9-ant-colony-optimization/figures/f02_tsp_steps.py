from _hdr import *
import numpy as np
D={(1,2):65,(1,3):52,(1,4):69,(1,5):72,(2,3):39,(2,4):28,(2,5):43,
   (3,4):72,(3,5):62,(4,5):49}
def d(i,j): return D[(min(i,j),max(i,j))]
def L(t): return sum(d(t[i],t[i+1]) for i in range(len(t)-1))
T={(1,2):0.54,(1,3):0.53,(1,4):0.35,(1,5):0.24,(2,3):0.53,(2,4):0.39,
   (2,5):0.18,(3,4):0.32,(3,5):0.9,(4,5):0.68}
A,B=0.5,0.75
POS={1:(0.16,0.88),2:(0.84,0.88),3:(0.10,0.22),4:(0.50,0.54),5:(0.90,0.20)}
STEPS=[(4,[1,2,3,5],2),(2,[1,3,5],3),(3,[1,5],5)]
fig,axs=plt.subplots(1,4,figsize=(11.0,3.4))
def nodes(ax,path,cur=None):
    for c,(x,y) in POS.items():
        vis=(c in path)
        ax.plot(x,y,'o',ms=14,
                color=PALETTE['blue'] if c==cur else
                      (PALETTE['ink'] if vis else PALETTE['fill']),
                mec=PALETTE['ink'],mew=1.0,zorder=3)
        ax.text(x,y,str(c),ha='center',va='center',fontsize=7.8,zorder=4,
                color='white' if (vis or c==cur) else PALETTE['ink'],
                weight='bold')
path=[4]
for k,(cur,allowed,chosen) in enumerate(STEPS):
    ax=axs[k]; ax.set_xlim(-0.06,1.1); ax.set_ylim(-0.06,1.02); ax.axis('off')
    w={j:T[(min(cur,j),max(cur,j))]**A*(1/d(cur,j))**B for j in allowed}
    s=sum(w.values()); P={j:w[j]/s for j in allowed}
    for i in range(len(path)-1):
        x0,y0=POS[path[i]]; x1,y1=POS[path[i+1]]
        ax.plot([x0,x1],[y0,y1],color=PALETTE['ink'],lw=2.6,zorder=1)
    for j in allowed:
        x0,y0=POS[cur]; x1,y1=POS[j]
        best=(j==chosen)
        ax.plot([x0,x1],[y0,y1],
                color=PALETTE['amber'] if best else PALETTE['grid'],
                lw=1.0+P[j]*7,ls='-' if best else '--',zorder=0)
        f=0.40
        mx,my=x0+(x1-x0)*f, y0+(y1-y0)*f
        ax.text(mx,my,f"{P[j]:.4f}",fontsize=7.2,ha='center',va='center',
                color=PALETTE['amber'] if best else PALETTE['muted'],
                weight='bold' if best else 'normal',zorder=5,
                bbox=dict(boxstyle='round,pad=0.12',fc='white',ec='none',
                          alpha=0.92))
    nodes(ax,path,cur)
    ax.set_title(f"step {k+1}:  at city {cur}",fontsize=9.4,
                 color=PALETTE['ink'],weight='bold')
    ax.text(0.5,-0.04,f"largest is P{cur}{chosen}\n→ move to {chosen}",
            transform=ax.transAxes,ha='center',va='top',fontsize=8.0,
            color=PALETTE['amber'],weight='bold')
    path.append(chosen)
# final panel: the finished tour against the optimum
ax=axs[3]; ax.set_xlim(-0.06,1.1); ax.set_ylim(-0.06,1.02); ax.axis('off')
slide=[4,2,3,5,1,4]; opt=[4,2,3,1,5,4]
for t,c,lw,z,ls in ((opt,PALETTE['green'],4.0,0,'-'),
                    (slide,PALETTE['red'],1.8,1,'-')):
    for i in range(len(t)-1):
        x0,y0=POS[t[i]]; x1,y1=POS[t[i+1]]
        ax.plot([x0,x1],[y0,y1],color=c,lw=lw,zorder=z,ls=ls,alpha=
                0.45 if c==PALETTE['green'] else 1.0)
nodes(ax,[1,2,3,4,5])
from matplotlib.lines import Line2D
ax.legend(handles=[Line2D([0],[0],color=PALETTE['red'],lw=1.8,
                          label='the slide\u2019s tour, 270'),
                   Line2D([0],[0],color=PALETTE['green'],lw=4.0,alpha=0.45,
                          label='optimal, 240')],
          fontsize=7.0,loc='upper center',bbox_to_anchor=(0.5,1.03),
          frameon=False,handlelength=1.5)
ax.set_title("the finished tour",fontsize=9.4,color=PALETTE['ink'],
             weight='bold')
ax.text(0.5,-0.04,"slide 4-2-3-5-1-4 = 270\noptimal 4-2-3-1-5-4 = 240",
        transform=ax.transAxes,ha='center',va='top',fontsize=8.0,
        color=PALETTE['red'],weight='bold')
fig.suptitle("The slides' worked tour:  "
             r"$P_{ij}=\tau_{ij}^{\alpha}\eta_{ij}^{\beta}\,/\,"
             r"\sum_k \tau_{ik}^{\alpha}\eta_{ik}^{\beta}$"
             ",   $\\alpha=0.5$,  $\\beta=0.75$,  $\\eta_{ij}=1/d_{ij}$",
             fontsize=10.2,color=PALETTE['ink'],weight='bold',y=1.03)
save(fig,"f02_tsp_steps")
