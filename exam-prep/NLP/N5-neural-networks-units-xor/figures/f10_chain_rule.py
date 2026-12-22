exec(open("/Users/raviteja/Documents/MTech/sem-1-2/_exam-prep/NLP/N5-neural-networks-units-xor/figures/_hdr.py").read())
fig, ax = plt.subplots(figsize=(7.4, 2.5))
ax.set_xlim(0,10); ax.set_ylim(0,2.9); ax.axis("off")
B,G,R,P,I = (PALETTE['blue'],PALETTE['green'],PALETTE['red'],PALETTE['purple'],PALETTE['ink'])
pts=[(0.9,"w$_i$",B),(3.3,"z",P),(5.7,r"$\hat{y}$",G),(8.1,"L",R)]
for (x,t,c) in pts:
    ax.add_patch(Circle((x,1.75),0.42,fc=PALETTE['fill'],ec=c,lw=2.0,zorder=3))
    ax.text(x,1.75,t,ha="center",va="center",fontsize=12.5,color=c,fontweight="bold",zorder=4)
lbls=[r"z = w·x + b", r"$\hat{y} = \sigma(z)$", r"L = $-\log$ ..."]
for k in range(3):
    arrow(ax,(pts[k][0]+0.46,1.75),(pts[k+1][0]-0.46,1.75),I,lw=1.7)
    ax.text((pts[k][0]+pts[k+1][0])/2,2.30,lbls[k],ha="center",fontsize=9,color=PALETTE['muted'])
ax.annotate("", xy=(1.0,1.05), xytext=(8.0,1.05),
            arrowprops=dict(arrowstyle="-|>", color=R, lw=2.0,
                            connectionstyle="arc3,rad=0.22", mutation_scale=18))
ax.text(4.5,0.18,r"$\dfrac{\partial L}{\partial w_i} = \dfrac{\partial L}{\partial \hat{y}}\cdot\dfrac{\partial \hat{y}}{\partial z}\cdot\dfrac{\partial z}{\partial w_i} = (\hat{y}-y)\,x_i$",
        ha="center",fontsize=12,color=R)
save(fig,"f10_chain_rule.png")
