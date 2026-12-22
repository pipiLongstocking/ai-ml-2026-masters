exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE
import numpy as np
pts, tab, auc = roc(ROWS)
fig, (ax, bx) = plt.subplots(1, 2, figsize=(11.4, 5.0),
                             gridspec_kw={"width_ratios": [1.15, 1]})
xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
ax.plot([0, 1], [0, 1], ls="--", color=C["muted"], lw=1.4)
ax.fill_between(xs, ys, color=C["blue"], alpha=0.14, step=None)
ax.plot(xs, ys, "o-", color=C["blue"], lw=2.4, ms=6)
for t, tp, fp, tn, fn, tpr, fpr in tab:
    ax.annotate(f"{t:.2f}", (fpr, tpr), textcoords="offset points",
                xytext=(7, -9), fontsize=7.2, color=C["ink"])
ax.plot(0, 1, "*", ms=16, color=C["green"])
ax.annotate("(0,1) perfect", (0, 1), textcoords="offset points", xytext=(12, -4),
            fontsize=8.2, color=C["green"])
ax.annotate("(0,0)\ncall everything negative", (0, 0), textcoords="offset points",
            xytext=(14, 6), fontsize=7.4, color=C["muted"])
ax.annotate("(1,1)\ncall everything positive", (1, 1), textcoords="offset points",
            xytext=(-8, -26), fontsize=7.4, color=C["muted"], ha="right")
ax.text(0.62, 0.40, "random guessing", fontsize=8.4, color=C["muted"],
        rotation=35, ha="center")
ax.set_xlabel("FPR  =  FP / (FP + TN)", fontsize=9.6)
ax.set_ylabel("TPR  =  TP / (TP + FN)", fontsize=9.6)
ax.set_xlim(-0.04, 1.04); ax.set_ylim(-0.04, 1.06); ax.grid(alpha=0.15)
ax.set_title(f"the deck's own 10 instances  \u00b7  AUC = {auc:.2f}",
             fontsize=10.4, color=C["blue"], pad=10)
ax.text(0.97, 0.06, f"AUC {auc:.2f}\nbarely above\nthe diagonal", ha="right",
        fontsize=8.6, color=C["red"],
        bbox=dict(boxstyle="round,pad=0.35", fc="white", ec=C["red"], lw=1.0))
bx.axis("off")
bx.set_xlim(0, 10); bx.set_ylim(-3.6, 10)
hdr = ["thresh", "TP", "FP", "TN", "FN", "TPR", "FPR"]
colx = [0.5, 2.5, 3.5, 4.5, 5.5, 7.0, 8.6]
for cx_, hname in zip(colx, hdr):
    bx.text(cx_, 9.3, hname, fontsize=8.4, color=C["ink"], fontweight="bold", ha="center")
bx.plot([0.1, 9.4], [9.0, 9.0], color=C["grid"], lw=1.0)
for i, (t, tp, fp, tn, fn, tpr, fpr) in enumerate(tab):
    y = 8.4 - i*0.95
    tie = abs(t - 0.85) < 1e-9
    col = C["amber"] if tie else C["ink"]
    vals = [f"{t:.2f}", tp, fp, tn, fn, f"{tpr:.2f}", f"{fpr:.2f}"]
    for cx_, v in zip(colx, vals):
        bx.text(cx_, y, v, fontsize=8.2, color=col, ha="center",
                fontweight="bold" if tie else "normal")
    if tie:
        bx.annotate("three instances tie at 0.85 (two \u2212, one +),\n"
                    "so this single row jumps the curve diagonally",
                    xy=(0.6, y), xytext=(0.3, -0.9), fontsize=7.6, color=C["amber"],
                    ha="left",
                    bbox=dict(boxstyle="round,pad=0.3", fc="white",
                              ec=C["amber"], lw=1.0),
                    arrowprops=dict(arrowstyle="->", color=C["amber"], lw=1.2))
bx.text(5, -2.9, "sort by score, sweep the threshold down,\n"
                "count the four cells at every stop",
        ha="center", fontsize=8.6, color=C["muted"], style="italic")
bx.set_title("how the curve is built", fontsize=10.4, color=C["ink"], pad=10)
fig.suptitle("ROC: every threshold you could have chosen, plotted at once",
             fontsize=10.2, color=C["ink"], y=0.985)
fig.tight_layout(rect=(0, 0, 1, 0.92))
save(fig, "roc")
print(f"  AUC {auc:.4f}, {len(pts)} distinct points")
