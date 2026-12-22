exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
C = PALETTE
fig, ax = plt.subplots(figsize=(10.4, 3.7))
ax.set_xlim(0, 12.6); ax.set_ylim(0, 4.3); ax.axis("off")

rbox(ax, 0.1, 3.25, 5.9, 0.7, "DATA ENGINEERING\nraw data  →  prepared data", C["blue"], 9.4, "none", True)
rbox(ax, 6.4, 3.25, 6.1, 0.7, "FEATURE ENGINEERING\nprepared data  →  the features the model expects", C["purple"], 9.4, "none", True)

S = [("1   Data aggregation", "group and summarise\nthe raw records", C["blue"]),
     ("2   Data cleansing", "noisy · inconsistent\nintentional · missing\nduplicates · outliers", C["blue"]),
     ("3   Instance selection\nand partitioning", "sampling, and the\ntrain / validation /\ntest split", C["blue"]),
     ("4   Feature tuning", "scaling: normalise\nor standardise", C["purple"])]
for i, (t, sub, col) in enumerate(S):
    x = 0.1 + i*3.12
    ax.add_patch(FancyBboxPatch((x, 1.0), 2.85, 1.85,
                 boxstyle="round,pad=0.04,rounding_size=0.12",
                 fc="none", ec=col, lw=1.8, zorder=2))
    ax.text(x+1.425, 2.56, t, ha="center", va="center", fontsize=9.0,
            fontweight="bold", color=col, zorder=3)
    ax.text(x+1.425, 1.62, sub, ha="center", va="center", fontsize=7.7, color=C["muted"], zorder=3)
    if i < 3:
        arrow(ax, (x+2.90, 1.92), (x+3.10, 1.92), C["muted"], 1.3)

rbox(ax, 0.1, 0.12, 12.4, 0.60,
     "then FEATURE ENGINEERING proper:  extraction  ·  selection  ·  construction  ·  transformation",
     C["purple"], 9.0, "none", False)
ax.text(6.3, 4.22, "the deck's preprocessing pipeline, and which half of it each stage belongs to",
        ha="center", va="top", fontsize=8.2, color=C["muted"], style="italic")
save(fig, "pipeline")
