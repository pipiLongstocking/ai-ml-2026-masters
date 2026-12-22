from _hdr import *
use_house_style()
import matplotlib.pyplot as plt
fig,ax=plt.subplots(figsize=(8.8,4.4)); ax.axis('off')
ax.set_xlim(0,12); ax.set_ylim(0,6.0)
rbox(ax,4.1,5.25,3.8,0.62,"GENERATIVE MODELS",PALETTE['ink'],fs=12)
rbox(ax,1.0,4.05,4.1,0.58,"EXPLICIT density",PALETTE['blue'],fs=11)
rbox(ax,6.9,4.05,4.1,0.58,"IMPLICIT density",PALETTE['amber'],fs=11)
arrow(ax,(5.4,5.22),(3.1,4.68),PALETTE['muted'],1.3,'-|>')
arrow(ax,(6.6,5.22),(8.9,4.68),PALETTE['muted'],1.3,'-|>')
ax.text(3.05,3.80,"you can write $p_\\theta(x)$",ha='center',fontsize=9.5,
        color=PALETTE['muted'],style='italic')
ax.text(8.95,3.80,"you can only sample",ha='center',fontsize=9.5,
        color=PALETTE['muted'],style='italic')
rbox(ax,0.3,2.60,2.5,0.55,"TRACTABLE",PALETTE['green'],fs=10)
rbox(ax,3.0,2.60,2.5,0.55,"APPROXIMATE",PALETTE['purple'],fs=10)
arrow(ax,(2.3,4.02),(1.55,3.20),PALETTE['muted'],1.1,'-|>')
arrow(ax,(3.8,4.02),(4.25,3.20),PALETTE['muted'],1.1,'-|>')
arrow(ax,(10.55,4.02),(10.55,3.20),PALETTE['muted'],1.1,'-|>')
rbox(ax,7.7,2.60,2.5,0.55,"GANs",PALETTE['amber'],fs=10)
for txt,x,c in [("Autoregressive\n(PixelCNN, WaveNet)",1.55,PALETTE['green']),
                ("Normalizing flows",1.55,PALETTE['green'])]:
    pass
ax.text(1.55,2.25,"Autoregressive",ha='center',fontsize=9,color=PALETTE['green'])
ax.text(1.55,1.92,"Normalizing flows",ha='center',fontsize=9,color=PALETTE['green'])
ax.text(1.55,1.56,"exact $\\log p(x)$",ha='center',fontsize=8.5,
        color=PALETTE['muted'],style='italic')
ax.text(4.25,2.25,"VAEs  (lower bound)",ha='center',fontsize=9,color=PALETTE['purple'])
ax.text(4.25,1.92,"Diffusion / score",ha='center',fontsize=9,color=PALETTE['purple'])
ax.text(4.25,1.56,"Energy-based",ha='center',fontsize=9,color=PALETTE['purple'])
ax.text(8.95,2.25,"sample only;",ha='center',fontsize=9,color=PALETTE['amber'])
ax.text(8.95,1.92,"no likelihood at all",ha='center',fontsize=9,color=PALETTE['amber'])
ax.plot([0.2,11.8],[1.15,1.15],lw=1.0,color=PALETTE['grid'])
ax.text(6.0,0.74,"The split is: CAN YOU EVALUATE $p_\\theta(x)$, and if so, EXACTLY?",
        ha='center',fontsize=10.5,color=PALETTE['ink'])
ax.text(6.0,0.34,"Everything else about these families follows from that one answer.",
        ha='center',fontsize=9.5,color=PALETTE['muted'],style='italic')
save(fig,"f02_taxonomy")
