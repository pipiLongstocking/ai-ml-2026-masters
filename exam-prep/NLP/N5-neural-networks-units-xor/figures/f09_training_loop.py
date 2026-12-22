exec(open("/Users/raviteja/Documents/MTech/sem-1-2/_exam-prep/NLP/N5-neural-networks-units-xor/figures/_hdr.py").read())
fig, ax = plt.subplots(figsize=(7.4, 2.7))
ax.set_xlim(0,10); ax.set_ylim(0,3.4); ax.axis("off")
B,G,R,P,A,I = (PALETTE['blue'],PALETTE['green'],PALETTE['red'],
               PALETTE['purple'],PALETTE['amber'],PALETTE['ink'])
boxes=[(0.3,"x",B),(2.2,"forward\npass",P),(4.4,r"$\hat{y}$",G),(6.3,"loss\nL",R),(8.3,"gradients",A)]
for (x,t,c) in boxes:
    rbox(ax,x,1.45,1.5,0.95,t,c,fs=10.5)
for k in range(4):
    arrow(ax,(boxes[k][0]+1.55,1.92),(boxes[k+1][0]-0.06,1.92),I,lw=1.6)
ax.text(5.55,2.62,"y (true)",ha="center",fontsize=9.5,color=G,fontweight="bold")
arrow(ax,(5.55,2.48),(6.9,2.45),G,lw=1.4)
# backward arrow
ax.annotate("", xy=(2.9,1.35), xytext=(8.9,1.35),
            arrowprops=dict(arrowstyle="-|>", color=A, lw=2.0,
                            connectionstyle="arc3,rad=0.26", mutation_scale=18))
ax.text(5.9,0.33,"backward pass — update every weight",ha="center",fontsize=10,
        color=A,fontweight="bold")
ax.text(5.0,3.08,"the loss is computed at the END, but the weights to fix are at the START",
        ha="center",fontsize=9.5,color=PALETTE['muted'],style="italic")
save(fig,"f09_training_loop.png")
