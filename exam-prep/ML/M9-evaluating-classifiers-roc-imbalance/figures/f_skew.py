exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE
import numpy as np
fig, axes = plt.subplots(1, 4, figsize=(12.0, 4.3))
skews = ["low", "medium", "high"]
labels = ["low skew\n50% positive", "medium skew\n9.1% positive", "high skew\n1.0% positive"]
METS = [("acc", "accuracy"), ("prec", "precision"), ("f1", "F1")]
cols = {"T1": C["blue"], "T2": C["amber"], "T3": C["green"]}
for ax, (key, nm) in zip(axes[:3], METS):
    for t in ("T1", "T2", "T3"):
        vals = [met(*S[s][t])[key] for s in skews]
        ax.plot(range(3), vals, "o-", color=cols[t], lw=2.2, ms=7, label=t)
        for i, v in enumerate(vals):
            ax.annotate(f"{v:.2f}", (i, v), textcoords="offset points",
                        xytext=(0, 8 if t != "T2" else -14), ha="center",
                        fontsize=7.2, color=cols[t])
    ax.set_xticks(range(3)); ax.set_xticklabels(["low", "med", "high"], fontsize=8.4)
    ax.set_ylim(-0.05, 1.12); ax.grid(alpha=0.15)
    ax.set_title(nm + "\nmoves a lot", fontsize=9.8, color=C["red"], pad=8)
    ax.set_xlabel("class skew", fontsize=8.6)
axes[0].set_ylabel("value", fontsize=9)
axes[0].legend(fontsize=8, loc="lower left")
ax = axes[3]
for t in ("T1", "T2", "T3"):
    tprs = [met(*S[s][t])["tpr"] for s in skews]
    fprs = [met(*S[s][t])["fpr"] for s in skews]
    ax.plot(range(3), tprs, "o-", color=cols[t], lw=2.4, ms=7)
    ax.plot(range(3), fprs, "s--", color=cols[t], lw=1.8, ms=5, alpha=0.75)
    ax.annotate(f"TPR {tprs[0]:.2f}", (2, tprs[0]), textcoords="offset points",
                xytext=(-6, 7), ha="right", fontsize=7.2, color=cols[t])
    ax.annotate(f"FPR {fprs[0]:.2f}", (2, fprs[0]), textcoords="offset points",
                xytext=(-6, 6), ha="right", fontsize=7.2, color=cols[t])
ax.set_xticks(range(3)); ax.set_xticklabels(["low", "med", "high"], fontsize=8.4)
ax.set_ylim(-0.05, 1.12); ax.grid(alpha=0.15)
ax.set_title("TPR and FPR\nDEAD FLAT", fontsize=9.8, color=C["green"], pad=8)
ax.set_xlabel("class skew", fontsize=8.6)
fig.suptitle("the deck's three classifiers at three skews \u2014 the same confusion-matrix RATES, "
             "and three metrics that cannot agree on who won",
             fontsize=10.0, color=C["ink"], y=0.985)
fig.tight_layout(rect=(0, 0, 1, 0.90))
save(fig, "skew")
for s in skews:
    for t in ("T1","T2","T3"):
        m=met(*S[s][t])
        print(f"  {s:7s} {t} acc {m['acc']:.4f} prec {m['prec']:.4f} f1 {m['f1']:.4f} "
              f"tpr {m['tpr']:.3f} fpr {m['fpr']:.3f}")
