from _hdr import *
use_house_style()
import matplotlib.pyplot as plt
fig,ax=plt.subplots(figsize=(8.0,4.3)); ax.axis('off')
ax.set_xlim(0,10); ax.set_ylim(0,5.2)
rows=[("(a)  $G \\leftarrow \\gamma G + R_{t+1}$","the complete return",PALETTE['blue']),
      ("(b)  $C(S_t,A_t) \\leftarrow C(S_t,A_t)+W$","accumulate the weight",PALETTE['blue']),
      ("(c)  $Q \\leftarrow Q + \\frac{W}{C}[G-Q]$","weighted IS update",PALETTE['green']),
      ("(d)  $\\pi(S_t) \\leftarrow \\arg\\max_a Q(S_t,a)$","improve, immediately",PALETTE['green']),
      ("(e)  if $A_t \\neq \\pi(S_t)$: EXIT","earlier weights would be 0",PALETTE['red']),
      ("(f)  $W \\leftarrow W \\cdot \\frac{1}{b(A_t|S_t)}$","$\\pi(A_t|S_t)=1$ on the numerator",PALETTE['amber'])]
for i,(lab,note,c) in enumerate(rows):
    y=4.45-i*0.72
    rbox(ax,0.3,y,5.0,0.52,"",c,fs=10)
    ax.text(0.55,y+0.26,lab,ha='left',va='center',fontsize=10.5,color=c,fontweight='bold')
    ax.text(5.55,y+0.26,note,ha='left',va='center',fontsize=9.3,color=PALETTE['muted'])
arrow(ax,(0.18,4.45),(0.18,0.72),PALETTE['muted'],1.4,'-|>')
ax.text(0.02,2.6,"$t = T-1 \;\\downarrow\; 0$",rotation=90,ha='center',va='center',
        fontsize=9,color=PALETTE['muted'])
ax.text(5.0,0.22,"every encountered pair in the usable suffix is updated — "
                 "there is NO first-visit test here",
        ha='center',va='center',fontsize=9.5,color=PALETTE['ink'],style='italic')
save(fig,"f07_control_loop")
