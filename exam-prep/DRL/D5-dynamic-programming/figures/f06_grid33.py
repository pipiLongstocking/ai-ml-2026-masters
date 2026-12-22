from _hdr import *
import numpy as np
use_house_style()
P=PALETTE
GOOD,BAD=(0,2),(2,0)
D=[(-1,0),(1,0),(0,1),(0,-1)]
def gstep(r,c,d):
    nr,nc=r+d[0],c+d[1]
    if not(0<=nr<3 and 0<=nc<3): return r,c,0.0
    if (nr,nc)==GOOD: return nr,nc,5.0
    if (nr,nc)==BAD:  return nr,nc,-5.0
    return nr,nc,0.0
V=np.zeros((3,3)); hist=[V.copy()]
for k in range(3):
    nv=np.zeros((3,3))
    for r in range(3):
        for c in range(3):
            if (r,c) in (GOOD,BAD): continue
            nv[r,c]=max(rw+0.9*V[a,b] for a,b,rw in (gstep(r,c,d) for d in D))
    V=nv; hist.append(V.copy())
fig,axes=plt.subplots(1,4,figsize=(9.2,3.1))
NEW=[set(),{(0,1),(1,2)},{(0,0),(1,1),(2,2)},{(1,0),(2,1)}]
for k,(ax,M) in enumerate(zip(axes,hist)):
    ax.set_xlim(-0.05,3.05); ax.set_ylim(-0.05,3.05); ax.axis("off"); ax.set_aspect("equal")
    for r in range(3):
        for c in range(3):
            v=M[r,c]
            if (r,c)==GOOD: fc,al=P['green'],0.30
            elif (r,c)==BAD: fc,al=P['red'],0.30
            elif (r,c) in NEW[k]: fc,al=P['amber'],0.34
            else: fc,al=(P['blue'],0.06+0.30*v/5.0) if v>0 else ("white",0)
            from matplotlib.colors import to_rgba
            ax.add_patch(Rectangle((c,2-r),1,1,facecolor=to_rgba(fc,al),
                                   edgecolor=P['grid'],lw=1.1))
            if (r,c)==GOOD: t="G\n+5"
            elif (r,c)==BAD: t="B\n$-5$"
            else: t=f"{v:g}"
            ax.text(c+0.5,2-r+0.5,t,ha="center",va="center",
                    fontsize=9.5 if (r,c) in (GOOD,BAD) else 11,
                    color=P['ink'],fontweight="bold")
            if (r,c) in NEW[k]:
                ax.add_patch(Rectangle((c,2-r),1,1,facecolor="none",
                                       edgecolor=P['amber'],lw=2.2))
    ax.set_title(f"$k = {k}$",fontsize=11,color=P['ink'])
fig.text(0.5,0.045,"amber cells are the ones that changed this sweep. Value spreads "
                   "BACKWARD from the good terminal,\none ring per sweep: "
                   r"$0 + 0.9(5) = 4.5$, then $0 + 0.9(4.5) = 4.05$.",
         ha="center",fontsize=9,color=P['muted'])
fig.tight_layout(rect=(0,0.09,1,1))
save(fig,"f06_grid33.png")
