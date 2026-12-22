exec(open("/Users/raviteja/Documents/MTech/sem-1-2/_exam-prep/NLP/N6-neural-language-models/figures/_hdr.py").read())
fig, ax = plt.subplots(figsize=(7.3, 2.9))
ax.set_xlim(0,12); ax.set_ylim(0,5.4); ax.axis("off")
B,G,A,P,M,R,I = (PALETTE['blue'],PALETTE['green'],PALETTE['amber'],PALETTE['purple'],
                 PALETTE['muted'],PALETTE['red'],PALETTE['ink'])
ax.text(2.2, 5.0, "PRE-TRAINED", ha="center", fontsize=10.5, color=B, fontweight="bold")
ax.text(2.2, 4.45, "huge general dataset", ha="center", fontsize=8.5, color=M)
for k in range(3):
    ax.add_patch(FancyBboxPatch((1.0, 1.5+k*0.86), 2.4, 0.70,
                 boxstyle="round,pad=0.03,rounding_size=0.1",
                 fc=PALETTE['fill'], ec=B, lw=1.6))
    ax.text(2.2, 1.85+k*0.86, f"layer {3-k}", ha="center", va="center",
            fontsize=8.5, color=B)
arrow(ax, (3.65, 2.6), (4.55, 2.6), I, lw=1.8)
ax.text(4.10, 3.0, "copy", ha="center", fontsize=9, color=I)
# transfer learning
ax.text(6.0, 5.0, "TRANSFER LEARNING", ha="center", fontsize=10.5, color=A, fontweight="bold")
ax.text(6.0, 4.45, "freeze, add new layers", ha="center", fontsize=8.5, color=M)
for k in range(3):
    ax.add_patch(FancyBboxPatch((4.8, 1.5+k*0.86), 2.4, 0.70,
                 boxstyle="round,pad=0.03,rounding_size=0.1",
                 fc="white", ec=B, lw=1.4))
    ax.text(6.0, 1.85+k*0.86, "FROZEN", ha="center", va="center",
            fontsize=8, color=B, fontweight="bold")
ax.add_patch(FancyBboxPatch((4.8, 0.45), 2.4, 0.70,
             boxstyle="round,pad=0.03,rounding_size=0.1",
             fc=PALETTE['fill'], ec=G, lw=1.9))
ax.text(6.0, 0.80, "NEW — trained", ha="center", va="center",
        fontsize=8, color=G, fontweight="bold")
# fine tuning
ax.text(10.0, 5.0, "FINE-TUNING", ha="center", fontsize=10.5, color=G, fontweight="bold")
ax.text(10.0, 4.45, "everything may move", ha="center", fontsize=8.5, color=M)
for k in range(3):
    ax.add_patch(FancyBboxPatch((8.8, 1.5+k*0.86), 2.4, 0.70,
                 boxstyle="round,pad=0.03,rounding_size=0.1",
                 fc=PALETTE['fill'], ec=G, lw=1.6))
    ax.text(10.0, 1.85+k*0.86, "updated", ha="center", va="center",
            fontsize=8, color=G, fontweight="bold")
ax.add_patch(FancyBboxPatch((8.8, 0.45), 2.4, 0.70,
             boxstyle="round,pad=0.03,rounding_size=0.1",
             fc=PALETTE['fill'], ec=G, lw=1.9))
ax.text(10.0, 0.80, "NEW — trained", ha="center", va="center",
        fontsize=8, color=G, fontweight="bold")
arrow(ax, (7.45, 2.6), (8.55, 2.6), I, lw=1.8)
ax.text(8.0, 3.0, "unfreeze", ha="center", fontsize=9, color=G)
save(fig, "f08_transfer.png")
