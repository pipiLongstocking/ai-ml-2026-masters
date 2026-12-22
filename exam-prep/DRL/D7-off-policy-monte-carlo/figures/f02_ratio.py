from _hdr import *
use_house_style()
import matplotlib.pyplot as plt
fig,ax=plt.subplots(figsize=(8.4,3.4)); ax.axis('off')
ax.set_xlim(0,10); ax.set_ylim(0,4.0)
PI=[0.8,0.7,0.8]; B=[0.5,0.4,0.5]
for k in range(3):
    x=0.9+k*3.0
    rbox(ax,x,2.85,1.9,0.62,f"$A_{k}$",PALETTE['blue'],fs=11)
    ax.text(x+0.95,2.42,f"$\\pi={PI[k]}$",ha='center',va='center',fontsize=10,color=PALETTE['blue'])
    ax.text(x+0.95,2.08,f"$b={B[k]}$",ha='center',va='center',fontsize=10,color=PALETTE['amber'])
    r=PI[k]/B[k]
    ax.text(x+0.95,1.58,f"$\\dfrac{{{PI[k]}}}{{{B[k]}}} = {r:.2f}$",ha='center',va='center',
            fontsize=11,color=PALETTE['purple'])
    if k<2: ax.text(x+2.3,1.58,"$\\times$",ha='center',va='center',fontsize=14,color=PALETTE['muted'])
    ax.text(x+0.95,3.62,("more likely under $\\pi$" if r>1 else "less likely under $\\pi$"),
            ha='center',va='center',fontsize=8.5,
            color=(PALETTE['green'] if r>1 else PALETTE['red']))
ax.plot([0.6,9.6],[1.05,1.05],lw=1.1,color=PALETTE['grid'])
ax.text(5.1,0.62,"$\\rho_{0:2} = 1.60 \\times 1.75 \\times 1.60 = \\mathbf{4.48}$",
        ha='center',va='center',fontsize=12.5,color=PALETTE['ink'])
ax.text(5.1,0.20,"the environment's $p(s',r|s,a)$ appears in BOTH products and cancels",
        ha='center',va='center',fontsize=9,color=PALETTE['muted'],style='italic')
save(fig,"f02_ratio")
