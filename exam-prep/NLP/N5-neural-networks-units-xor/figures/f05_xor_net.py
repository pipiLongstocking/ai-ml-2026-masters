exec(open("/Users/raviteja/Documents/MTech/sem-1-2/_exam-prep/NLP/N5-neural-networks-units-xor/figures/_hdr.py").read())
fig, ax = plt.subplots(figsize=(7.2, 3.6))
ax.set_xlim(0, 10); ax.set_ylim(0, 5); ax.axis("off")
B,G,A,R,P,I = (PALETTE['blue'],PALETTE['green'],PALETTE['amber'],
               PALETTE['red'],PALETTE['purple'],PALETTE['ink'])
xp=[(1.2,3.4),(1.2,1.6)]; hp=[(4.7,3.4),(4.7,1.6)]; yp=(8.2,2.5)
for k,(x,y) in enumerate(xp):
    ax.add_patch(Circle((x,y),0.38,fc=PALETTE['fill'],ec=B,lw=1.9,zorder=3))
    ax.text(x,y,f"x$_{k+1}$",ha="center",va="center",fontsize=11,color=B,fontweight="bold",zorder=4)
for k,(x,y) in enumerate(hp):
    ax.add_patch(Circle((x,y),0.42,fc=PALETTE['fill'],ec=P,lw=2.0,zorder=3))
    ax.text(x,y,f"h$_{k+1}$",ha="center",va="center",fontsize=11,color=P,fontweight="bold",zorder=4)
    ax.text(x,y-0.74,"ReLU",ha="center",fontsize=8.5,color=P)
ax.add_patch(Circle(yp,0.42,fc=PALETTE['fill'],ec=G,lw=2.1,zorder=3))
ax.text(yp[0],yp[1],"y",ha="center",va="center",fontsize=13,color=G,fontweight="bold",zorder=4)
# W edges all weight 1
for (x0,y0) in xp:
    for (x1,y1) in hp:
        arrow(ax,(x0+0.40,y0),(x1-0.44,y1),B,lw=1.3)
ax.text(2.95,4.00,"all weights = 1",ha="center",fontsize=9.5,color=B,fontweight="bold")
# biases
for k,(x,y) in enumerate(hp):
    ax.text(x, y+0.62, ["b = 0","b = −1"][k], ha="center", fontsize=9.5,
            color=A, fontweight="bold")
# U edges
arrow(ax,(hp[0][0]+0.44,hp[0][1]),(yp[0]-0.44,yp[1]+0.10),G,lw=1.9)
arrow(ax,(hp[1][0]+0.44,hp[1][1]),(yp[0]-0.44,yp[1]-0.10),R,lw=1.9)
ax.text(6.5,3.30,"+1",ha="center",fontsize=11,color=G,fontweight="bold")
ax.text(6.5,1.62,"−2",ha="center",fontsize=11,color=R,fontweight="bold")
ax.text(5.0,0.28,"the −2 is what makes XOR work: it cancels h$_1$ exactly when both inputs are on",
        ha="center",fontsize=9,color=PALETTE['muted'],style="italic")
ax.text(1.2,4.45,"input",ha="center",fontsize=9.5,color=B)
ax.text(4.7,4.45,"hidden",ha="center",fontsize=9.5,color=P)
ax.text(8.2,4.45,"output",ha="center",fontsize=9.5,color=G)
save(fig,"f05_xor_net.png")
