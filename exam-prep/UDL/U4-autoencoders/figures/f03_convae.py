from _hdr import *
use_house_style()
import matplotlib.pyplot as plt
fig,ax=plt.subplots(figsize=(8.9,3.9)); ax.axis('off')
ax.set_xlim(0,13.4); ax.set_ylim(0,6.2)
stages=[("input","$28\\times28\\times1$",0,PALETTE['blue'],0),
        ("Conv2D(32,3x3)\npadding same","$28\\times28\\times32$",320,PALETTE['purple'],1),
        ("MaxPool 2x2","$14\\times14\\times32$",0,PALETTE['muted'],2),
        ("Conv2D(64,3x3)\npadding same","$14\\times14\\times64$",18496,PALETTE['purple'],3),
        ("MaxPool 2x2","$7\\times7\\times64$",0,PALETTE['muted'],4),
        ("Flatten","$3136$",0,PALETTE['muted'],5),
        ("Dense(30)","$30$",94110,PALETTE['amber'],6)]
w=1.72
for name,shape,params,c,i in stages:
    x=0.25+i*1.87
    ax.add_patch(plt.Rectangle((x,3.3),w,1.5,facecolor=c,edgecolor='none'))
    ax.text(x+w/2,4.05,shape,ha='center',va='center',fontsize=9.5,
            color='white',fontweight='bold')
    ax.text(x+w/2,2.98,name,ha='center',va='top',fontsize=8,color=PALETTE['ink'])
    ax.text(x+w/2,5.06,("{:,}".format(params) if params else "—"),
            ha='center',fontsize=9,
            color=PALETTE['red'] if params else PALETTE['grid'])
    if i<6:
        ax.annotate("",xy=(x+w+0.14,4.05),xytext=(x+w+0.01,4.05),
                    arrowprops=dict(arrowstyle='-|>',color=PALETTE['ink'],lw=1.3))
ax.text(0.25,5.52,"trainable parameters",fontsize=9,color=PALETTE['muted'])
ax.plot([0.2,13.2],[1.72,1.72],lw=1.0,color=PALETTE['grid'])
ax.text(6.7,1.28,"total trainable: $320 + 18{,}496 + 94{,}110 = \\mathbf{112{,}926}$",
        ha='center',fontsize=10.5,color=PALETTE['ink'])
ax.text(6.7,0.74,"compression: $784 \\rightarrow 30$, a factor of $26.1$ — and $83\\%$ of "
        "the parameters sit in the final Dense layer",
        ha='center',fontsize=9.5,color=PALETTE['muted'])
ax.text(6.7,0.22,"drop both MaxPools: Flatten gives $50{,}176$, so Dense(30) alone "
        "would need $1{,}505{,}310$ — $16\\times$ as many",
        ha='center',fontsize=9.5,color=PALETTE['red'])
save(fig,"f03_convae")
