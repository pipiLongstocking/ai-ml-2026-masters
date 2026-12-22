exec(open("/Users/raviteja/Documents/MTech/sem-1-2/_exam-prep/NLP/N6-neural-language-models/figures/_hdr.py").read())
fig, axes = plt.subplots(1, 2, figsize=(7.5, 2.7))
B,G,A,P,M,R = (PALETTE['blue'],PALETTE['green'],PALETTE['amber'],
               PALETTE['purple'],PALETTE['muted'],PALETTE['red'])
for ax, (title, frozen) in zip(axes, [("FREEZE E", True), ("LEARN E", False)]):
    ax.set_xlim(0,10); ax.set_ylim(0,10); ax.axis("off")
    ax.set_title(title, fontsize=11.5, color=B if frozen else G,
                 fontweight="bold", pad=6)
    names = ["E", "W", "b", "U"]
    for k,n in enumerate(names):
        x = 0.9 + k*2.3
        upd = (not frozen) or (n != "E")
        c = G if upd else B
        ax.add_patch(FancyBboxPatch((x, 5.4), 1.7, 1.9,
                     boxstyle="round,pad=0.05,rounding_size=0.15",
                     fc=PALETTE['fill'] if upd else "white", ec=c, lw=2.0))
        ax.text(x+0.85, 6.35, n, ha="center", va="center",
                fontsize=14, color=c, fontweight="bold")
        ax.text(x+0.85, 4.75, "updated" if upd else "FROZEN", ha="center",
                fontsize=8.5, color=c, fontweight="bold")
        if not upd:
            ax.plot([x+0.25, x+1.45],[5.75, 6.95], color=B, lw=1.4, alpha=.5)
    ax.text(5.0, 3.3,
            "start from word2vec, hold it fixed" if frozen
            else "initialise, then update with everything else",
            ha="center", fontsize=9, color=M)
    ax.text(5.0, 1.9,
            "cheaper; keeps general-purpose vectors" if frozen
            else "vectors specialise to THIS task",
            ha="center", fontsize=9, color=B if frozen else G,
            fontweight="bold")
    ax.text(5.0, 0.7,
            "use when you have little data" if frozen
            else "use when the task constrains meaning",
            ha="center", fontsize=8.5, color=M, style="italic")
fig.tight_layout(); save(fig, "f06_training.png")
