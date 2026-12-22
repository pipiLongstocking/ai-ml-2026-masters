exec(open("/Users/raviteja/Documents/MTech/sem-1-2/_exam-prep/NLP/N7-pos-tagging-hmm-viterbi/figures/_hdr.py").read())
fig, ax = plt.subplots(figsize=(7.3, 3.2))
ax.set_xlim(0, 11); ax.set_ylim(0, 4.8); ax.axis("off")
B,G,A,P,R,I,M = (PALETTE['blue'],PALETTE['green'],PALETTE['amber'],
                 PALETTE['purple'],PALETTE['red'],PALETTE['ink'],PALETTE['muted'])
ys = [3.55, 2.45]
for k,(ttl,col,sub) in enumerate([("GREEDY", R, "commits, then cannot look back"),
                                  ("VITERBI", G, "keeps every option until the end")]):
    ax.text(0.95, ys[k], ttl, fontsize=10, color=col, ha="right",
            va="center", fontweight="bold")
    ax.text(0.95, ys[k]-0.36, sub, fontsize=8, color=M, ha="right",
            va="center", style="italic")
    for i in range(4):
        x = 1.6 + i*1.75
        chosen = (k==0 and i==1)
        c = A if chosen else col
        ax.add_patch(FancyBboxPatch((x, ys[k]-0.24), 0.80, 0.48,
                     boxstyle="round,pad=0.03,rounding_size=0.08",
                     fc=c, alpha=0.18, ec=c, lw=1.5, zorder=2))
        ax.text(x+0.40, ys[k], "t%d" % (i+1), fontsize=8.5, color=c,
                ha="center", va="center", fontweight="bold", zorder=3)
        if k == 1:
            for dy in (0.52, -0.52):
                ax.add_patch(FancyBboxPatch((x, ys[k]-0.24+dy), 0.80, 0.48,
                             boxstyle="round,pad=0.03,rounding_size=0.08",
                             fc=col, alpha=0.07, ec=col, lw=0.7, zorder=1))
        if i < 3:
            ax.annotate("", xy=(x+1.75, ys[k]), xytext=(x+0.84, ys[k]),
                        arrowprops=dict(arrowstyle="-|>", color=col, lw=1.3,
                                        mutation_scale=13))
ax.text(3.35, 4.22, "X", fontsize=13, color=R, ha="center", fontweight="bold")
ax.text(4.55, 4.22, "a wrong early commitment is never revisited",
        fontsize=9, color=R, ha="left", va="center", style="italic")
ax.text(5.5, 1.05, "both are left-to-right; only one explores",
        fontsize=9.5, color=I, ha="center", fontweight="bold")
ax.text(5.5, 0.52, "greedy is fast but 'the hard decision causes too great a drop in performance'",
        fontsize=8.5, color=M, ha="center", style="italic")
save(fig, "f08_greedy_vs_viterbi")
