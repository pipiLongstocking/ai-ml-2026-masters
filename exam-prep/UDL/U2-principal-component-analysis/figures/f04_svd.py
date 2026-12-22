from _hdr import *
use_house_style()
import matplotlib.pyplot as plt
fig,ax=plt.subplots(figsize=(8.8,4.3)); ax.axis('off')
ax.set_xlim(0,12); ax.set_ylim(0,6.2)
ax.text(6,5.92,"TWO ROUTES TO THE SAME PRINCIPAL COMPONENTS",ha='center',
        fontsize=11.5,color=PALETTE['ink'],fontweight='bold')
rbox(ax,4.3,5.00,3.4,0.58,"centred data  $X_c$  ($n\\times d$)",PALETTE['ink'],fs=10.5)
rbox(ax,0.5,3.70,4.4,0.58,"covariance  $S=\\frac{1}{n-1}X_c^\\top X_c$",PALETTE['blue'],fs=10.5)
rbox(ax,7.1,3.70,4.4,0.58,"SVD  $X_c = U\\Sigma V^\\top$",PALETTE['green'],fs=10.5)
arrow(ax,(5.3,4.98),(2.9,4.36),PALETTE['muted'],1.3,'-|>')
arrow(ax,(6.7,4.98),(9.1,4.36),PALETTE['muted'],1.3,'-|>')
rbox(ax,0.5,2.40,4.4,0.58,"eigendecompose $S$",PALETTE['blue'],fs=10.5)
rbox(ax,7.1,2.40,4.4,0.58,"take $V$ and $\\sigma_i$",PALETTE['green'],fs=10.5)
arrow(ax,(2.7,3.68),(2.7,3.06),PALETTE['muted'],1.2,'-|>')
arrow(ax,(9.3,3.68),(9.3,3.06),PALETTE['muted'],1.2,'-|>')
rbox(ax,3.2,1.00,5.6,0.66,"SAME components, SAME $\\lambda_i=\\sigma_i^2/(n-1)$",PALETTE['amber'],fs=11)
arrow(ax,(2.7,2.38),(5.0,1.72),PALETTE['muted'],1.2,'-|>')
arrow(ax,(9.3,2.38),(7.0,1.72),PALETTE['muted'],1.2,'-|>')
ax.text(2.7,2.12,"cost $O(nd^2+d^3)$; forms a $d\\times d$ matrix",ha='center',
        fontsize=8.5,color=PALETTE['muted'],style='italic')
ax.text(9.3,2.12,"cost $O(nd^2)$; never forms $S$",ha='center',
        fontsize=8.5,color=PALETTE['muted'],style='italic')
ax.text(6,0.56,"Squaring the data to build $S$ squares its condition number,",
        ha='center',fontsize=9.5,color=PALETTE['red'])
ax.text(6,0.20,"so the SVD route is the numerically safer one. Libraries use it.",
        ha='center',fontsize=9.5,color=PALETTE['red'])
save(fig,"f04_svd")
