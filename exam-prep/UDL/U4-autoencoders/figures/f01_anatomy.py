from _hdr import *
use_house_style()
import matplotlib.pyplot as plt
fig,ax=plt.subplots(figsize=(8.8,3.6)); ax.axis('off')
ax.set_xlim(0,12); ax.set_ylim(0,5.4)
def col(x,n,lab,c,r=0.22):
    ys=[2.7+(i-(n-1)/2)*0.62 for i in range(n)]
    for y in ys:
        ax.add_patch(plt.Circle((x,y),r,facecolor=c,edgecolor='white',lw=1.1,zorder=3))
    ax.text(x,2.7+(n/2)*0.62+0.46,lab,ha='center',fontsize=9.5,color=PALETTE['ink'])
    return ys
xs=[1.3,4.2,6.6,9.0,11.0]
a=col(xs[0],5,'input $x$',PALETTE['blue'])
b=col(xs[1],3,'',PALETTE['muted'])
c=col(xs[2],2,'code $h$',PALETTE['amber'],0.26)
d=col(xs[3],3,'',PALETTE['muted'])
e=col(xs[4],5,'output $\\hat{x}$',PALETTE['green'])
for (x1,y1s),(x2,y2s) in zip(list(zip(xs,[a,b,c,d]))[:4],list(zip(xs[1:],[b,c,d,e]))):
    for p in y1s:
        for q in y2s:
            ax.plot([x1+0.22,x2-0.22],[p,q],lw=0.5,color=PALETTE['grid'],zorder=1)
ax.annotate("",xy=(6.1,4.68),xytext=(1.3,4.68),
            arrowprops=dict(arrowstyle='-|>',color=PALETTE['blue'],lw=2))
ax.text(3.7,4.86,"ENCODER   $h=f(W_e x+b)$",ha='center',fontsize=10,
        color=PALETTE['blue'],fontweight='bold')
ax.annotate("",xy=(11.0,4.68),xytext=(7.1,4.68),
            arrowprops=dict(arrowstyle='-|>',color=PALETTE['green'],lw=2))
ax.text(9.05,4.86,"DECODER   $\\hat{x}=g(W_d h+c)$",ha='center',fontsize=10,
        color=PALETTE['green'],fontweight='bold')
ax.annotate("",xy=(1.3,0.62),xytext=(11.0,0.62),
            arrowprops=dict(arrowstyle='<|-|>',color=PALETTE['red'],lw=1.8))
ax.text(6.15,0.22,"LOSS  $\\mathcal{L}(x,\\hat{x}) = \\|x-\\hat{x}\\|^2$",
        ha='center',fontsize=10.5,color=PALETTE['red'],fontweight='bold')
ax.text(6.6,1.30,"the bottleneck:\nfewer units than input",ha='center',fontsize=8.5,
        color=PALETTE['amber'])
ax.text(6.15,5.26,"the label IS the input — that is what makes it unsupervised",
        ha='center',fontsize=9.5,color=PALETTE['muted'],style='italic')
save(fig,"f01_anatomy")
