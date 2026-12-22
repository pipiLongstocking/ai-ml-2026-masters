from _hdr import *
use_house_style()
import matplotlib.pyplot as plt
fig,ax=plt.subplots(figsize=(8.8,4.6)); ax.axis('off')
ax.set_xlim(0,12); ax.set_ylim(0,6.9)
ax.text(6,6.62,"THE AUTOENCODER FAMILY — what stops it cheating",
        ha='center',fontsize=11.5,color=PALETTE['ink'],fontweight='bold')
hdr=[("variant",1.75),("how it is stopped from copying",5.5),("costs you",9.9)]
for t,x in hdr:
    ax.text(x,6.10,t,ha='center',fontsize=9.5,color=PALETTE['muted'],fontweight='bold')
rows=[("undercomplete","a bottleneck: dim(h) < dim(x)","capacity",PALETTE['blue'],5.35),
      ("overcomplete","NOTHING — it copies perfectly","everything",PALETTE['red'],4.45),
      ("regularized","a penalty term added to the loss","a hyper-parameter",PALETTE['green'],3.55),
      ("sparse","a KL penalty forcing most units off","a hyper-parameter",PALETTE['amber'],2.65),
      ("denoising","the input is corrupted, the target is not","a little clean accuracy",PALETTE['purple'],1.75),
      ("convolutional","weight sharing + pooling","translation only",PALETTE['ink'],0.85)]
for name,how,cost,c,y in rows:
    rbox(ax,0.25,y-0.27,3.0,0.58,name,c,fs=10)
    ax.text(5.5,y+0.02,how,ha='center',va='center',fontsize=10,
            color=PALETTE['red'] if name=='overcomplete' else PALETTE['ink'])
    ax.text(9.9,y+0.02,cost,ha='center',va='center',fontsize=9.5,color=PALETTE['muted'])
ax.plot([0.2,11.8],[0.42,0.42],lw=1.0,color=PALETTE['grid'])
ax.text(6,0.08,"Every row answers one question: what stops $\\hat{x}=x$ from being "
        "the easy, useless solution?",
        ha='center',fontsize=9.5,color=PALETTE['ink'])
save(fig,"f04_family")
