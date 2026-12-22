from _hdr import *
use_house_style()
import matplotlib.pyplot as plt, math
fig,ax=plt.subplots(figsize=(8.6,3.9)); ax.set_xlim(0,8.6); ax.set_ylim(0,3.9); ax.axis('off')
P=PALETTE
pos={'B':(1.0,1.75),'C':(3.0,1.75),'D':(5.0,1.75),'A':(3.0,3.00),'E':(3.0,0.78)}
val={'A':'-10','B':'8','C':'4','D':'10','E':'-2'}
col={'A':P['red'],'B':P['blue'],'C':P['blue'],'D':P['green'],'E':P['blue']}
def link(a,b,lab,c=None,off=(0.22,0.0)):
    (x0,y0),(x1,y1)=pos[a],pos[b]
    dx,dy=x1-x0,y1-y0; L=math.hypot(dx,dy); ux,uy=dx/L,dy/L
    arrow(ax,(x0+0.37*ux,y0+0.37*uy),(x1-0.37*ux,y1-0.37*uy),c or P['muted'],1.2,'-|>')
    ax.text((x0+x1)/2+off[0],(y0+y1)/2+off[1],lab,fontsize=7.8,color=P['amber'],ha='center')
for s,(x,y) in pos.items():
    ax.add_patch(Circle((x,y),0.34,facecolor=P['fill'],edgecolor=col[s],lw=1.8,zorder=4))
    ax.text(x,y+0.07,s,ha='center',va='center',fontsize=10,color=col[s],fontweight='bold',zorder=5)
    ax.text(x,y-0.16,val[s],ha='center',va='center',fontsize=7.4,color=P['muted'],zorder=5)
link('B','C',"-1",off=(0,0.20)); link('C','D',"-1",off=(0,0.20))
link('E','C',"-1",off=(0.26,0)); link('C','A',"-1",off=(0.26,0))
arrow(ax,(3.37,3.00),(4.35,3.00),P['red'],1.5,'-|>')
ax.text(4.50,3.00,"exit  -10",fontsize=8.8,color=P['red'],va='center',fontweight='bold')
arrow(ax,(5.37,1.75),(6.35,1.75),P['green'],1.5,'-|>')
ax.text(6.50,1.75,"exit  +10",fontsize=8.8,color=P['green'],va='center',fontweight='bold')
ax.text(4.3,3.68,"first-visit MC after four episodes,  gamma = 1",
        ha='center',fontsize=10.5,color=P['ink'],fontweight='bold')
ax.text(4.3,3.42,"the small number under each letter is the running V(s)",
        ha='center',fontsize=8.3,color=P['muted'],style='italic')
ax.text(4.3,0.20,"C is the ONLY state whose episodes ended both ways: V(C) = (9 + 9 - 11 + 9)/4 = 4",
        ha='center',fontsize=8.6,color=P['muted'],style='italic')
save(fig,"f04_grid5")
