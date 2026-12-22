exec(open("/Users/raviteja/Documents/MTech/sem-1-2/_exam-prep/NLP/N6-neural-language-models/figures/_hdr.py").read())
fig, ax = plt.subplots(figsize=(7.4, 4.3))
ax.set_xlim(0, 10); ax.set_ylim(0, 6.2); ax.axis("off")
B,G,P,R,A,I,M = (PALETTE['blue'],PALETTE['green'],PALETTE['purple'],PALETTE['red'],
                 PALETTE['amber'],PALETTE['ink'],PALETTE['muted'])
ys = [5.1, 4.1, 3.1]
words = ["for", "all", "the"]
for k,(y,wd) in enumerate(zip(ys, words)):
    ax.text(0.30, y, wd, ha="center", fontsize=10, color=I, fontweight="bold")
    # one-hot column
    for j in range(5):
        on = (j == k+1)
        ax.add_patch(Rectangle((0.78, y-0.42+j*0.17), 0.26, 0.16,
                     fc=B if on else "white", ec=B, lw=0.8, alpha=1 if on else 0.5))
    arrow(ax, (1.12, y), (1.72, y), B, lw=1.3)
    rbox(ax, 1.78, y-0.26, 0.54, 0.52, "E", A, fs=12)
    arrow(ax, (2.38, y), (2.92, y), A, lw=1.3)
    for j in range(4):
        ax.add_patch(Rectangle((2.98, y-0.34+j*0.17), 0.30, 0.16,
                     fc=PALETTE['fill'], ec=A, lw=0.8))
ax.text(0.91, 5.80, "one-hot", ha="center", fontsize=8.5, color=B)
ax.text(0.91, 2.42, r"$|V|$ each", ha="center", fontsize=7.5, color=M)
ax.text(2.05, 5.80, "lookup", ha="center", fontsize=8.5, color=A)
ax.text(3.13, 5.80, r"$d$ each", ha="center", fontsize=8.5, color=A)
# concatenation
ax.add_patch(FancyBboxPatch((3.72, 2.62), 0.46, 2.92,
             boxstyle="round,pad=0.03,rounding_size=0.06",
             fc=PALETTE['fill'], ec=A, lw=1.7, zorder=2))
ax.text(3.95, 4.08, "e", ha="center", va="center", fontsize=14, color=A, fontweight="bold")
ax.text(3.95, 2.34, r"$3d$", ha="center", fontsize=8, color=M)
for y in ys:
    arrow(ax, (3.32, y), (3.68, y), A, lw=1.1)
ax.text(3.95, 5.80, "concat", ha="center", fontsize=8.5, color=A)
arrow(ax, (4.24, 4.08), (4.76, 4.08), I, lw=1.6)
ax.text(4.50, 4.34, "W", ha="center", fontsize=11, color=P, fontweight="bold")
# hidden
ax.add_patch(FancyBboxPatch((4.82, 3.18), 0.46, 1.80,
             boxstyle="round,pad=0.03,rounding_size=0.06",
             fc=PALETTE['fill'], ec=P, lw=1.8, zorder=2))
ax.text(5.05, 4.08, "h", ha="center", va="center", fontsize=14, color=P, fontweight="bold")
ax.text(5.05, 2.92, r"$d_h$", ha="center", fontsize=8, color=M)
ax.text(5.05, 5.80, "hidden", ha="center", fontsize=8.5, color=P)
arrow(ax, (5.34, 4.08), (5.86, 4.08), I, lw=1.6)
ax.text(5.60, 4.34, "U", ha="center", fontsize=11, color=G, fontweight="bold")
# output
ax.add_patch(FancyBboxPatch((5.92, 1.70), 0.46, 4.76,
             boxstyle="round,pad=0.03,rounding_size=0.06",
             fc=PALETTE['fill'], ec=G, lw=1.8, zorder=2))
ax.text(6.15, 4.08, "z", ha="center", va="center", fontsize=14, color=G, fontweight="bold")
ax.text(6.15, 1.44, r"$|V|$", ha="center", fontsize=8, color=M)
arrow(ax, (6.44, 4.08), (6.92, 4.08), G, lw=1.6)
ax.text(6.66, 5.80, "softmax", ha="center", fontsize=8.5, color=G, fontweight="bold")
# distribution bars
vals = [0.03,0.06,0.02,0.35,0.05,0.02,0.09,0.03,0.11,0.04,0.02,0.07]
for j,v in enumerate(vals):
    yy = 1.74 + j*0.40
    ax.add_patch(Rectangle((7.02, yy), v*5.0, 0.28,
                 fc=G if v < 0.3 else PALETTE['red'], ec="none",
                 alpha=0.85 if v > 0.3 else 0.55))
ax.text(8.88, 1.74+3*0.40+0.14, "word 42", fontsize=8.5, color=PALETTE['red'],
        fontweight="bold", va="center", ha="left")
ax.text(8.20, 5.80, "P(next word)", ha="center", fontsize=8.5, color=G)
ax.text(5.0, 0.72, r"$\mathbf{e}=[E\mathbf{x}_{t-3};E\mathbf{x}_{t-2};E\mathbf{x}_{t-1}]$"
                   r"$\qquad \mathbf{h}=\sigma(\mathbf{W}\mathbf{e}+\mathbf{b})$"
                   r"$\qquad \mathbf{z}=\mathbf{U}\mathbf{h}$"
                   r"$\qquad \hat{\mathbf{y}}=\mathrm{softmax}(\mathbf{z})$",
        ha="center", fontsize=10.5, color=I)
ax.text(5.0, 0.18, "the only new idea is the input layer — the rest is Unit N5's network",
        ha="center", fontsize=9, color=M, style="italic")
save(fig, "f02_architecture.png")
