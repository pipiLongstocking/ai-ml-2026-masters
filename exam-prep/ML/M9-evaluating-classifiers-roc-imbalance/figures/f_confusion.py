exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
C = PALETTE
fig, ax = plt.subplots(figsize=(11.4, 5.0))
ax.set_xlim(0, 100); ax.set_ylim(0, 50); ax.axis("off")
cells = [(0, 0, "TP", "true positive", "it was YES\nyou said YES", C["green"]),
         (1, 0, "FN", "false negative", "it was YES\nyou said NO", C["red"]),
         (0, 1, "FP", "false positive", "it was NO\nyou said YES", C["amber"]),
         (1, 1, "TN", "true negative", "it was NO\nyou said NO", C["blue"])]
X0, Y0, W, H = 16, 8, 15, 15
for cx, cy, k, nm, desc, col in cells:
    x = X0 + cx*W; y = Y0 + (1-cy)*H
    ax.add_patch(FancyBboxPatch((x, y), W-1.0, H-1.0, boxstyle="round,pad=0.3",
                                fc=col, ec=col, lw=1.6, alpha=0.17, zorder=2))
    ax.add_patch(FancyBboxPatch((x, y), W-1.0, H-1.0, boxstyle="round,pad=0.3",
                                fc="none", ec=col, lw=1.8, zorder=3))
    ax.text(x+(W-1)/2, y+H-4.4, k, ha="center", va="center", fontsize=15,
            color=col, fontweight="bold", zorder=4)
    ax.text(x+(W-1)/2, y+H-8.0, nm, ha="center", va="center", fontsize=7.6,
            color=col, zorder=4)
    for i, ln in enumerate(desc.split("\n")):
        ax.text(x+(W-1)/2, y+4.6-i*3.0, ln, ha="center", va="center",
                fontsize=7.4, color=C["ink"], zorder=4)
ax.text(X0+W-0.5, Y0+2*H+4.0, "PREDICTED", ha="center", fontsize=10,
        color=C["ink"], fontweight="bold")
ax.text(X0+W/2-0.5, Y0+2*H+0.4, "YES", ha="center", fontsize=8.6, color=C["muted"])
ax.text(X0+1.5*W-0.5, Y0+2*H+0.4, "NO", ha="center", fontsize=8.6, color=C["muted"])
ax.text(X0-7.5, Y0+H+5, "A\nC\nT\nU\nA\nL", ha="center", va="center",
        fontsize=8.4, color=C["ink"], fontweight="bold", linespacing=1.15)
ax.text(X0-2.0, Y0+1.5*H-0.5, "YES", ha="right", va="center", fontsize=8.6, color=C["muted"])
ax.text(X0-2.0, Y0+0.5*H-0.5, "NO", ha="right", va="center", fontsize=8.6, color=C["muted"])
defs = [("accuracy", r"$\dfrac{TP+TN}{\text{everything}}$",
         "how often you are right.\nthe one that lies to you.", C["muted"]),
        ("precision", r"$\dfrac{TP}{TP+FP}$",
         "of the ones you FLAGGED,\nhow many were real?", C["amber"]),
        ("recall / TPR", r"$\dfrac{TP}{TP+FN}$",
         "of the ones that WERE real,\nhow many did you catch?", C["green"]),
        ("FPR", r"$\dfrac{FP}{FP+TN}$",
         "of the ones that were NOT,\nhow many did you flag?", C["red"])]
for i, (nm, formula, desc, col) in enumerate(defs):
    y = 44 - i*10.4
    ax.text(52, y, nm, ha="left", va="center", fontsize=9.6, color=col, fontweight="bold")
    ax.text(70, y, formula, ha="center", va="center", fontsize=11, color=C["ink"])
    for k, ln in enumerate(desc.split("\n")):
        ax.text(80, y+1.6-k*3.0, ln, ha="left", va="center", fontsize=7.6, color=C["muted"])
ax.plot([49, 49], [4, 48], color=C["grid"], lw=1.0)
ax.text(50, 1.5, "every metric in this unit is built from these four counts",
        ha="center", fontsize=9.0, color=C["ink"], style="italic")
fig.tight_layout()
save(fig, "confusion")
