from _hdr import *
use_house_style()
import matplotlib.pyplot as plt
fig,ax=plt.subplots(figsize=(8.6,3.6)); ax.axis('off')
ax.set_xlim(0,11); ax.set_ylim(0,4.2)
rows=[("$x \\to y$,  $R=0$","$Y = 0 + 0.9(0) = 0$","$\\delta = 0$","$V(x) \\leftarrow 0$",PALETTE['muted']),
      ("$y \\to z$,  $R=-100$","$Y = -100 + 0 = -100$","$\\delta = -100$","$V(y) \\leftarrow -50$",PALETTE['red']),
      ("a later $x \\to y$","$Y = 0 + 0.9(-50) = -45$","$\\delta = -45$","$V(x) \\leftarrow -22.5$",PALETTE['amber'])]
ax.text(0.3,3.85,"transition",fontsize=9.5,color=PALETTE['muted'],fontweight='bold')
ax.text(2.9,3.85,"target",fontsize=9.5,color=PALETTE['muted'],fontweight='bold')
ax.text(6.3,3.85,"TD error",fontsize=9.5,color=PALETTE['muted'],fontweight='bold')
ax.text(8.5,3.85,"update",fontsize=9.5,color=PALETTE['muted'],fontweight='bold')
ax.plot([0.2,10.8],[3.65,3.65],lw=1.0,color=PALETTE['grid'])
for i,(a,b,c,d,col) in enumerate(rows):
    y=3.15-i*0.72
    ax.text(0.3,y,a,fontsize=10,color=col,va='center')
    ax.text(2.9,y,b,fontsize=10,color=PALETTE['ink'],va='center')
    ax.text(6.3,y,c,fontsize=10,color=col,va='center')
    ax.text(8.5,y,d,fontsize=10,color=col,va='center',fontweight='bold')
ax.plot([0.2,10.8],[0.80,0.80],lw=1.0,color=PALETTE['grid'])
arrow(ax,(10.55,2.30),(10.55,1.65),PALETTE['amber'],1.6,'-|>')
ax.text(5.5,0.42,"The penalty reaches $y$ first. Only on LATER experience does it reach $x$.",
        ha='center',fontsize=10.5,color=PALETTE['ink'])
ax.text(5.5,0.05,"This is local propagation through bootstrapping — one state per visit.",
        ha='center',fontsize=9.5,color=PALETTE['muted'],style='italic')
save(fig,"f02_propagation")
