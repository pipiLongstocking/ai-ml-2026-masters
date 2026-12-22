import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_hdr.py")).read())
fig, ax = plt.subplots(figsize=(7.8, 4.8)); ax.axis("off")
ax.set_xlim(0, 14.4); ax.set_ylim(0, 8.3)
G, R, A, B, P = PALETTE["green"], PALETTE["red"], PALETTE["amber"], PALETTE["blue"], PALETTE["purple"]
X0, Y0, W, H = 2.5, 2.4, 3.3, 2.1
cells = [(0, 1, "TP = 40", "correctly flagged", G),
         (1, 1, "FN = 10", "missed it", A),
         (0, 0, "FP = 20", "false alarm", R),
         (1, 0, "TN = 130", "correctly ignored", PALETTE["muted"])]
for cx, cy, big, small, c in cells:
    x, y = X0 + cx * W, Y0 + cy * H
    ax.add_patch(Rectangle((x, y), W, H, fc=c, ec="white", lw=3, alpha=0.15, zorder=1))
    ax.add_patch(Rectangle((x, y), W, H, fc="none", ec=c, lw=1.8, zorder=2))
    ax.text(x + W/2, y + 1.28, big, ha="center", fontsize=14.5, fontweight="bold", color=c, zorder=3)
    ax.text(x + W/2, y + 0.62, small, ha="center", fontsize=8.6, color=PALETTE["muted"], zorder=3)
ax.text(X0 + W/2, Y0 + 2*H + 0.28, "system says YES", ha="center", fontsize=9.8, fontweight="bold", color=PALETTE["ink"])
ax.text(X0 + 1.5*W, Y0 + 2*H + 0.28, "system says NO", ha="center", fontsize=9.8, fontweight="bold", color=PALETTE["ink"])
ax.text(X0 - 0.3, Y0 + 1.5*H, "truly YES", ha="right", va="center", fontsize=9.8, fontweight="bold", color=PALETTE["ink"])
ax.text(X0 - 0.3, Y0 + 0.5*H, "truly NO", ha="right", va="center", fontsize=9.8, fontweight="bold", color=PALETTE["ink"])
# precision = the LEFT COLUMN  (vertical bracket on the far left of the grid)
ax.annotate("", xy=(X0 - 0.12, Y0 + 0.08), xytext=(X0 - 0.12, Y0 + 2*H - 0.08),
            arrowprops=dict(arrowstyle="<->", color=B, lw=2.4, mutation_scale=13))
ax.text(X0 + W/2, Y0 - 0.55, "PRECISION  =  the left column", ha="center", fontsize=9.2, color=B, fontweight="bold")
ax.text(X0 + W/2, Y0 - 1.0, "of everything I flagged, how much was right", ha="center", fontsize=8.3, color=B)
ax.plot([X0, X0 + W], [Y0 - 0.18, Y0 - 0.18], color=B, lw=2.4, solid_capstyle="round")
# recall = the TOP ROW (horizontal bracket above, to the right)
ax.plot([X0 + 2*W + 0.18, X0 + 2*W + 0.18], [Y0 + H, Y0 + 2*H], color=P, lw=2.4, solid_capstyle="round")
ax.text(X0 + 2*W + 0.45, Y0 + 1.5*H + 0.55, "RECALL  =\nthe top row", ha="left", va="center",
        fontsize=9.2, color=P, fontweight="bold", linespacing=1.4)
ax.text(X0 + 2*W + 0.45, Y0 + 1.5*H - 0.55, "of everything that\nwas really there,\nhow much did I find", ha="left", va="center",
        fontsize=8.3, color=P, linespacing=1.45)
ax.text(7.2, 0.75, r"Precision $=\dfrac{40}{40+20}=0.667$        Recall $=\dfrac{40}{40+10}=0.800$",
        ha="center", fontsize=10.5, color=PALETTE["ink"])
ax.text(7.2, 0.1, r"$F_1=\dfrac{2\times 0.667\times 0.800}{0.667+0.800}=0.727$",
        ha="center", fontsize=10.5, color=PALETTE["ink"])
ax.set_title("The contingency table, and where each score comes from")
save(fig, "f07_contingency.png")
