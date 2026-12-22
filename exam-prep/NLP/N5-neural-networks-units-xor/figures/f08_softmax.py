exec(open("/Users/raviteja/Documents/MTech/sem-1-2/_exam-prep/NLP/N5-neural-networks-units-xor/figures/_hdr.py").read())
fig, axes = plt.subplots(1, 2, figsize=(7.4, 2.8))
z = np.array([0.6,1.1,-1.5,1.2,3.2,-1.1])
p = np.exp(z)/np.exp(z).sum()
lab = [f"z$_{i+1}$" for i in range(6)]
ax = axes[0]
cols = [PALETTE['red'] if v<0 else PALETTE['blue'] for v in z]
ax.bar(lab, z, color=cols, alpha=.85)
ax.axhline(0, color=PALETTE['muted'], lw=1.0)
ax.set_title("raw scores  z", fontsize=10.5, color=PALETTE['ink'], fontweight="bold")
ax.set_ylim(-2.2, 3.9); ax.grid(alpha=.25, axis="y")
for i,v in enumerate(z):
    ax.text(i, v + (0.16 if v>0 else -0.40), f"{v}", ha="center", fontsize=8.5,
            color=cols[i], fontweight="bold")
ax = axes[1]
ax.bar(lab, p, color=PALETTE['green'], alpha=.85)
ax.set_title("after softmax  —  sums to 1", fontsize=10.5, color=PALETTE['ink'], fontweight="bold")
ax.set_ylim(0, 0.92); ax.grid(alpha=.25, axis="y")
for i,v in enumerate(p):
    ax.text(i, v+0.025, f"{v:.3f}", ha="center", fontsize=8.5,
            color=PALETTE['green'], fontweight="bold")
ax.annotate("the largest score takes\n74% of the mass", xy=(4, 0.738), xytext=(2.1, 0.60),
            fontsize=8.5, color=PALETTE['amber'], ha="center", fontweight="bold",
            arrowprops=dict(arrowstyle="-|>", color=PALETTE['amber'], lw=1.4,
                            connectionstyle="arc3,rad=0.2"))
fig.tight_layout(); save(fig,"f08_softmax.png")
