exec(open("/Users/raviteja/Documents/MTech/sem-1-2/_exam-prep/NLP/N5-neural-networks-units-xor/figures/_hdr.py").read())
fig, ax = plt.subplots(figsize=(7.4, 3.5))
ax.set_xlim(0,10); ax.set_ylim(0,5); ax.axis("off")
B,G,P,I,A = PALETTE['blue'],PALETTE['green'],PALETTE['purple'],PALETTE['ink'],PALETTE['amber']
xs=[(1.1,y) for y in (4.0,3.0,2.0,1.0)]
hs=[(4.6,y) for y in (3.8,2.8,1.8)]
ys=[(8.3,y) for y in (3.4,2.2)]
for (x,y) in xs:
    ax.add_patch(Circle((x,y),0.30,fc=PALETTE['fill'],ec=B,lw=1.6,zorder=3))
for (x,y) in hs:
    ax.add_patch(Circle((x,y),0.34,fc=PALETTE['fill'],ec=P,lw=1.8,zorder=3))
for (x,y) in ys:
    ax.add_patch(Circle((x,y),0.32,fc=PALETTE['fill'],ec=G,lw=1.8,zorder=3))
for (x0,y0) in xs:
    for (x1,y1) in hs:
        arrow(ax,(x0+0.32,y0),(x1-0.36,y1),B,lw=0.8)
for (x0,y0) in hs:
    for (x1,y1) in ys:
        arrow(ax,(x0+0.36,y0),(x1-0.34,y1),P,lw=1.0)
ax.text(1.1,4.62,"input layer",ha="center",fontsize=10,color=B,fontweight="bold")
ax.text(1.1,0.40,r"a$^{[0]}$ = x",ha="center",fontsize=9.5,color=B)
ax.text(4.6,4.42,"hidden layer",ha="center",fontsize=10,color=P,fontweight="bold")
ax.text(4.6,1.10,r"h = g(Wx + b)",ha="center",fontsize=9.5,color=P)
ax.text(8.3,4.10,"output layer",ha="center",fontsize=10,color=G,fontweight="bold")
ax.text(8.3,1.50,r"y = softmax(Uh)",ha="center",fontsize=9.5,color=G)
ax.text(2.85,0.40,"W",ha="center",fontsize=13,color=B,fontweight="bold")
ax.text(6.45,0.95,"U",ha="center",fontsize=13,color=P,fontweight="bold")
ax.text(5.0,4.78,"no cycles — every arrow points forward, and only to the next layer",
        ha="center",fontsize=9.5,color=PALETTE['muted'],style="italic")
save(fig,"f07_ffn.png")
