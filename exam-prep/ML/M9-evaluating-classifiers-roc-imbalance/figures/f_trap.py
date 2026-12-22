exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE
fig, axes = plt.subplots(1, 2, figsize=(11.0, 5.2))
MATS = [("the trivial model\npredict HIGH for everybody", (0, 10, 0, 990)),
        ("the other model on the deck's slide", (10, 0, 500, 490))]
for ax, (title, (tp, fn, fp, tn)) in zip(axes, MATS):
    ax.set_xlim(0, 10); ax.set_ylim(-2.2, 10); ax.axis("off")
    m = met(tp, fn, fp, tn)
    grid = [(tp, "TP", C["green"]), (fn, "FN", C["red"]),
            (fp, "FP", C["amber"]), (tn, "TN", C["blue"])]
    for i, (v, k, col) in enumerate(grid):
        gx, gy = i % 2, i // 2
        x, y = 1.6 + gx*3.1, 6.4 - gy*2.6
        ax.add_patch(FancyBboxPatch((x, y), 2.9, 2.4, boxstyle="round,pad=0.12",
                                    fc=col, ec=col, lw=1.5, alpha=0.16, zorder=2))
        ax.add_patch(FancyBboxPatch((x, y), 2.9, 2.4, boxstyle="round,pad=0.12",
                                    fc="none", ec=col, lw=1.6, zorder=3))
        ax.text(x+1.45, y+1.45, str(v), ha="center", va="center", fontsize=16,
                color=col, fontweight="bold", zorder=4)
        ax.text(x+1.45, y+0.45, k, ha="center", va="center", fontsize=8,
                color=col, zorder=4)
    ax.text(3.05, 9.5, "PREDICTED", ha="center", fontsize=8.6,
            color=C["ink"], fontweight="bold")
    ax.text(3.05, 9.0, "Low            High", ha="center", fontsize=7.8, color=C["muted"])
    ax.text(0.9, 7.6, "Low", ha="right", fontsize=7.8, color=C["muted"])
    ax.text(0.9, 5.0, "High", ha="right", fontsize=7.8, color=C["muted"])
    ax.set_title(title, fontsize=9.6, color=C["ink"], pad=8)
    rows = [("accuracy", m["acc"], C["red"] if m["acc"] > 0.9 else C["ink"]),
            ("precision", m["prec"], C["ink"]),
            ("recall", m["rec"], C["ink"]),
            ("F1", m["f1"], C["ink"])]
    for j, (nm, v, col) in enumerate(rows):
        y = 3.3 - j*0.85
        ax.text(1.7, y, nm, fontsize=9, color=C["muted"], ha="left")
        ax.text(6.4, y, f"{v:.4f}", fontsize=9.6, color=col, ha="right",
                fontweight="bold" if nm == "accuracy" else "normal")
    print(f"  {title.splitlines()[0]:38s} acc {m['acc']:.4f} prec {m['prec']:.4f} "
          f"rec {m['rec']:.4f} f1 {m['f1']:.4f}")
axes[0].text(5, -1.6, "99% accurate.\nIt has never once said \u201cLow\u201d.",
             ha="center", fontsize=9.2, color=C["red"], style="italic")
axes[1].text(5, -1.6, "50% accurate.\nIt catches every single one.",
             ha="center", fontsize=9.2, color=C["green"], style="italic")
fig.suptitle("the deck's own counterexample: the model with twice the accuracy "
             "is the useless one",
             fontsize=10.2, color=C["ink"], y=0.98)
fig.tight_layout(rect=(0, 0, 1, 0.91))
save(fig, "trap")
