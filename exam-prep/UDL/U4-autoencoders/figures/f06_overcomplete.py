from _hdr import *
use_house_style()
import matplotlib.pyplot as plt, numpy as np
fig,(a1,a2)=plt.subplots(1,2,figsize=(8.8,3.5))
hid=[2,4,6,8,12,16]
err=[0.668840,0.409417,0.187773,0.0,0.0,0.0]
cols=[PALETTE['green'] if h<8 else PALETTE['red'] for h in hid]
a1.bar(range(len(hid)),err,color=cols,width=0.6)
a1.set_xticks(range(len(hid))); a1.set_xticklabels(hid)
a1.set_xlabel("hidden units (input has 8)")
a1.set_ylabel("reconstruction MSE")
a1.axvline(2.5,ls='--',lw=1.4,color=PALETTE['ink'])
a1.text(3.1,0.60,"dim$(h)\\geq$dim$(x)$",fontsize=9,color=PALETTE['red'])
a1.set_title("on data with NO structure (pure noise)",fontsize=10)
a1.text(4.5,0.075,"exactly zero",fontsize=9.5,color=PALETTE['red'],ha='center',
        fontweight='bold')
ax=a2; ax.axis('off'); ax.set_xlim(0,10); ax.set_ylim(-1.5,6.4)
for i,y in enumerate([4.5,3.5,2.5,1.5]):
    ax.add_patch(plt.Circle((1.4,y),0.30,facecolor=PALETTE['blue'],edgecolor='white',lw=1))
for i,y in enumerate([5.1,4.3,3.5,2.7,1.9,1.1]):
    ax.add_patch(plt.Circle((5.0,y),0.30,facecolor=PALETTE['red'],edgecolor='white',lw=1))
for i,y in enumerate([4.5,3.5,2.5,1.5]):
    ax.add_patch(plt.Circle((8.6,y),0.30,facecolor=PALETTE['green'],edgecolor='white',lw=1))
for i,(y1,y2) in enumerate(zip([4.5,3.5,2.5,1.5],[5.1,4.3,3.5,2.7])):
    ax.annotate("",xy=(4.70,y2),xytext=(1.70,y1),
                arrowprops=dict(arrowstyle='-|>',color=PALETTE['amber'],lw=1.6))
    ax.annotate("",xy=(8.30,y1),xytext=(5.30,y2),
                arrowprops=dict(arrowstyle='-|>',color=PALETTE['amber'],lw=1.6))
ax.text(1.4,5.5,"$x$",ha='center',fontsize=12,color=PALETTE['blue'])
ax.text(5.0,5.76,"$h$ (bigger)",ha='center',fontsize=11,color=PALETTE['red'])
ax.text(8.6,5.5,"$\\hat{x}$",ha='center',fontsize=12,color=PALETTE['green'])
ax.text(5.0,-0.55,"it just routes each $x_i$ through and back.\n"
        "Perfect reconstruction, zero learning.",
        ha='center',fontsize=9.5,color=PALETTE['ink'])
ax.annotate("spare units, unused", (5.0,1.1), xytext=(28,-18),
            textcoords="offset points", fontsize=8.5, color=PALETTE['muted'],
            arrowprops=dict(arrowstyle='->',color=PALETTE['muted'],lw=1))
save(fig,"f06_overcomplete")
