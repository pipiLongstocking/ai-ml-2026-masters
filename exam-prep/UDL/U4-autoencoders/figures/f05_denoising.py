from _hdr import *
use_house_style()
import matplotlib.pyplot as plt, numpy as np
fig,ax=plt.subplots(figsize=(8.6,3.5))
labels=["do nothing\n(the raw noisy input)","plain AE\n(trained on clean)","denoising AE\n(trained on noisy)"]
vals=[0.357796,0.086528,0.054415]
cols=[PALETTE['grid'],PALETTE['amber'],PALETTE['green']]
b=ax.bar(range(3),vals,color=cols,width=0.55)
for i,v in enumerate(vals):
    ax.text(i,v+0.009,f"{v:.4f}",ha='center',fontsize=11,color=PALETTE['ink'],
            fontweight='bold')
ax.set_xticks(range(3)); ax.set_xticklabels(labels,fontsize=9.5)
ax.set_ylabel("MSE against the CLEAN target")
ax.set_ylim(0,0.42)
ax.set_title("reconstructing clean data from a corrupted input ($\\sigma=0.6$)",fontsize=10.5)
ax.annotate("$37\\%$ better than the\nplain autoencoder",
            (2,0.054380),xytext=(-6,74),textcoords="offset points",
            fontsize=9.5,color=PALETTE['green'],ha='center',
            arrowprops=dict(arrowstyle='->',color=PALETTE['green'],lw=1.3))
ax.text(0.5,0.355,"the plain AE was trained to copy,\nso it copies the noise too",
        fontsize=9,color=PALETTE['amber'],ha='center')
save(fig,"f05_denoising")
