exec(open("/Users/raviteja/Documents/MTech/sem-1-2/_exam-prep/NLP/N6-neural-language-models/figures/_hdr.py").read())
fig, ax = plt.subplots(figsize=(7.0, 2.8))
ax.set_xlim(0, 10); ax.set_ylim(0, 4.2); ax.axis("off")
B,A,I,M,R = PALETTE['blue'],PALETTE['amber'],PALETTE['ink'],PALETTE['muted'],PALETTE['red']
E = [[0.1,0.9,0.4],[0.8,0.2,0.3],[0.5,0.5,0.9],[0.2,0.7,0.1]]
names = ["cat","dog","car"]
ax.text(1.95, 3.86, "E", ha="center", fontsize=13, color=A, fontweight="bold")
for c,n in enumerate(names):
    ax.text(1.05+c*0.90, 3.48, n, ha="center", fontsize=9,
            color=R if c==1 else M, fontweight="bold" if c==1 else "normal")
for r in range(4):
    for c in range(3):
        hot = (c == 1)
        ax.add_patch(Rectangle((0.70+c*0.90, 2.90-r*0.56), 0.70, 0.46,
                     fc=PALETTE['fill'] if hot else "white",
                     ec=R if hot else A, lw=1.7 if hot else 0.9, zorder=2))
        ax.text(1.05+c*0.90, 3.13-r*0.56, f"{E[r][c]:.1f}", ha="center", va="center",
                fontsize=9, color=R if hot else I, fontweight="bold" if hot else "normal")
ax.text(4.12, 1.95, r"$\times$", ha="center", va="center", fontsize=16, color=I)
# one hot
ax.text(4.95, 3.48, r"$\mathbf{x}_{dog}$", ha="center", fontsize=10, color=B)
for j in range(3):
    on = (j == 1)
    ax.add_patch(Rectangle((4.62, 2.62-j*0.56), 0.66, 0.46,
                 fc=PALETTE['fill'] if on else "white", ec=R if on else B,
                 lw=1.7 if on else 0.9, zorder=2))
    ax.text(4.95, 2.85-j*0.56, "1" if on else "0", ha="center", va="center",
            fontsize=10, color=R if on else M, fontweight="bold" if on else "normal")
ax.text(6.00, 1.95, "=", ha="center", va="center", fontsize=16, color=I)
for r in range(4):
    ax.add_patch(Rectangle((6.50, 2.90-r*0.56), 0.70, 0.46,
                 fc=PALETTE['fill'], ec=R, lw=1.7, zorder=2))
    ax.text(6.85, 3.13-r*0.56, f"{E[r][1]:.1f}", ha="center", va="center",
            fontsize=9, color=R, fontweight="bold")
ax.text(6.85, 3.48, "dog's vector", ha="center", fontsize=9, color=R, fontweight="bold")
ax.annotate("", xy=(6.42, 1.95), xytext=(1.44, 1.95),
            arrowprops=dict(arrowstyle="-|>", color=R, lw=1.8,
                            connectionstyle="arc3,rad=-0.30", mutation_scale=16))
ax.text(4.0, 0.52, "multiplying by a one-hot vector just SELECTS A COLUMN —\n"
                   "so in practice nobody multiplies; it is a table lookup",
        ha="center", fontsize=9.5, color=M, style="italic")
save(fig, "f03_lookup.png")
