exec(open("/Users/raviteja/Documents/MTech/sem-1-2/_exam-prep/NLP/N6-neural-language-models/figures/_hdr.py").read())
fig, ax = plt.subplots(figsize=(7.4, 2.6))
ax.set_xlim(0, 12); ax.set_ylim(0, 3.2); ax.axis("off")
B,G,P,R,I,M = (PALETTE['blue'],PALETTE['green'],PALETTE['purple'],
               PALETTE['red'],PALETTE['ink'],PALETTE['muted'])
S = ["for","all","the","law","is","fulfilled","in","one","word"]
w = 1.22
for k,t in enumerate(S):
    x = 0.4 + k*w
    inwin = k in (4,5,6)
    tgt = (k == 7)
    c = R if tgt else (P if inwin else "#AAB4C4")
    ax.add_patch(FancyBboxPatch((x, 1.35), w-0.14, 0.62,
                 boxstyle="round,pad=0.03,rounding_size=0.08",
                 fc=PALETTE['fill'] if (inwin or tgt) else "white",
                 ec=c, lw=2.0 if tgt else (1.6 if inwin else 0.9), zorder=2))
    ax.text(x+(w-0.14)/2, 1.66, t, ha="center", va="center",
            fontsize=9.5, color=c, fontweight="bold" if (inwin or tgt) else "normal")
ax.add_patch(FancyBboxPatch((4.72, 1.18), 3.62, 0.96,
             boxstyle="round,pad=0.05,rounding_size=0.10",
             fc="none", ec=P, lw=2.0, ls="--", zorder=3))
ax.text(6.53, 2.42, "the window: 3 previous words", ha="center",
        fontsize=10, color=P, fontweight="bold")
ax.text(9.55, 2.42, "predict this", ha="center", fontsize=10, color=R, fontweight="bold")
arrow(ax, (9.55, 2.26), (9.55, 2.04), R, lw=1.6)
ax.text(6.0, 0.70, r"$w_{t-3}$        $w_{t-2}$        $w_{t-1}$              $w_t$",
        ha="center", fontsize=10, color=M)
ax.text(6.0, 0.18, "slide the window one word to the right and repeat — that is the whole training set",
        ha="center", fontsize=9, color=M, style="italic")
save(fig, "f01_window.png")
