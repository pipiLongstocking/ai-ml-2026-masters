from _hdr import *
use_house_style()
fig,ax=plt.subplots(figsize=(8.8,4.4)); ax.set_xlim(0,10); ax.set_ylim(0,4.8); ax.axis("off")
P=PALETTE
pos={'Cool':(2.3,2.7),'Warm':(5.8,2.7),'Over':(8.9,1.35)}
cols={'Cool':P['blue'],'Warm':P['amber'],'Over':P['red']}
BL,RD=P['blue'],P['red']
def edge(a,b,col,rad,lw=1.9,shrink=34):
    ax.annotate("",xy=b,xytext=a,
        arrowprops=dict(arrowstyle="-|>",color=col,lw=lw,shrinkA=shrink,shrinkB=shrink,
                        mutation_scale=15,connectionstyle=f"arc3,rad={rad}"))
def loop(c,dx,dy,rad,col):
    ax.annotate("",xy=(c[0]+dx,c[1]+dy),xytext=(c[0]-dx,c[1]-dy),zorder=7,
        arrowprops=dict(arrowstyle="-|>",color=col,lw=1.9,shrinkA=2,shrinkB=2,
                        mutation_scale=15,connectionstyle=f"arc3,rad={rad}"))
loop((2.3,3.26),0.26,0.0,-2.0,BL)
ax.text(2.3,4.40,"SLOW   1.0,   $+1$",ha="center",fontsize=10,color=BL,fontweight="bold")
loop((1.56,2.72),0.0,-0.26,-2.0,RD)
ax.text(0.80,1.98,"FAST   0.5,   $+2$",ha="center",fontsize=10,color=RD,fontweight="bold")
edge(pos['Cool'],pos['Warm'],RD,-0.30)
ax.text(4.05,3.78,"FAST   0.5,   $+2$",ha="center",fontsize=10,color=RD,fontweight="bold")
edge(pos['Warm'],pos['Cool'],BL,-0.30)
ax.text(4.05,1.52,"SLOW   0.5,   $+1$",ha="center",fontsize=10,color=BL,fontweight="bold")
loop((5.8,3.26),0.26,0.0,-2.0,BL)
ax.text(5.8,4.40,"SLOW   0.5,   $+1$",ha="center",fontsize=10,color=BL,fontweight="bold")
edge(pos['Warm'],pos['Over'],RD,0.0,2.7)
ax.text(7.95,2.62,"FAST   1.0,   $-10$",ha="center",fontsize=10.5,color=RD,
        fontweight="bold",rotation=-21)
for k,(x,y) in pos.items():
    ax.add_patch(Circle((x,y),0.56,facecolor="white",edgecolor=cols[k],lw=2.4,zorder=5))
    ax.text(x,y,k if k!='Over' else "Over-\nheated",ha="center",va="center",
            fontsize=11.5 if k!='Over' else 9,color=cols[k],fontweight="bold",zorder=6)
ax.text(8.9,0.60,"terminal",ha="center",fontsize=9,color=P['red'])
ax.text(4.3,0.42,"blue = Slow,  red = Fast.   The same action word, two different consequences:\n"
                 "Fast pays $+2$ in Cool and costs $-10$ in Warm.",
        ha="center",va="center",fontsize=9.5,color=P['muted'])
save(fig,"f04_racecar.png")
