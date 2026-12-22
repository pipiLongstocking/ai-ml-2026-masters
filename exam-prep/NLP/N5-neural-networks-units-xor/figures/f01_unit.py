exec(open("/Users/raviteja/Documents/MTech/sem-1-2/_exam-prep/NLP/N5-neural-networks-units-xor/figures/_hdr.py").read())
fig, ax = plt.subplots(figsize=(7.4, 3.5))
ax.set_xlim(0, 10); ax.set_ylim(0, 5); ax.axis("off")
B, G, A, R, P, I = (PALETTE['blue'], PALETTE['green'], PALETTE['amber'],
                    PALETTE['red'], PALETTE['purple'], PALETTE['ink'])
# inputs
for k,(lbl,val) in enumerate([("x$_1$","0.5"),("x$_2$","0.6"),("x$_3$","0.1")]):
    y = 3.9 - k*1.15
    ax.add_patch(Circle((1.0, y), 0.34, fc=PALETTE['fill'], ec=B, lw=1.8, zorder=3))
    ax.text(1.0, y, lbl, ha="center", va="center", fontsize=11, color=B, fontweight="bold", zorder=4)
    ax.text(0.30, y, val, ha="center", va="center", fontsize=9.5, color=PALETTE['muted'])
    arrow(ax, (1.36, y), (4.05, 2.5), B, lw=1.5)
    ax.text(2.4, (y+2.5)/2 + 0.16, [r"w$_1$ = 0.2", r"w$_2$ = 0.3", r"w$_3$ = 0.9"][k],
            ha="center", fontsize=9, color=B, fontweight="bold")
# bias
ax.add_patch(Circle((1.0, 0.45), 0.30, fc="white", ec=A, lw=1.7, zorder=3))
ax.text(1.0, 0.45, "+1", ha="center", va="center", fontsize=9.5, color=A, fontweight="bold", zorder=4)
arrow(ax, (1.32, 0.52), (4.05, 2.26), A, lw=1.5)
ax.text(2.5, 1.0, "b = 0.5", ha="center", fontsize=9, color=A, fontweight="bold")
# sum node
ax.add_patch(Circle((4.45, 2.5), 0.42, fc=PALETTE['fill'], ec=I, lw=2.0, zorder=3))
ax.text(4.45, 2.5, r"$\Sigma$", ha="center", va="center", fontsize=15, color=I, zorder=4)
ax.text(4.45, 1.80, "weighted sum", ha="center", fontsize=8.5, color=PALETTE['muted'])
ax.text(4.45, 3.26, r"z = 0.87", ha="center", fontsize=10, color=I, fontweight="bold")
arrow(ax, (4.90, 2.5), (6.05, 2.5), I, lw=1.8)
# activation
rbox(ax, 6.1, 1.95, 1.5, 1.1, "f", P, fs=16)
ax.text(6.85, 1.62, "non-linear", ha="center", fontsize=8.5, color=PALETTE['muted'])
ax.text(6.85, 3.26, r"$\sigma$", ha="center", fontsize=11, color=P, fontweight="bold")
arrow(ax, (7.65, 2.5), (8.65, 2.5), P, lw=1.8)
ax.add_patch(Circle((9.1, 2.5), 0.40, fc=PALETTE['fill'], ec=G, lw=2.0, zorder=3))
ax.text(9.1, 2.5, "y", ha="center", va="center", fontsize=13, color=G, fontweight="bold", zorder=4)
ax.text(9.1, 1.80, "0.70", ha="center", fontsize=10, color=G, fontweight="bold")
ax.text(5.0, 4.55, r"z = w·x + b          y = a = f(z)", ha="center", fontsize=11.5, color=I)
save(fig, "f01_unit.png")
