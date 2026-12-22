exec(open("/Users/raviteja/Documents/MTech/sem-1-2/_exam-prep/NLP/N7-pos-tagging-hmm-viterbi/figures/_hdr.py").read())
fig, ax = plt.subplots(figsize=(7.3, 3.1))
ax.set_xlim(0, 11); ax.set_ylim(0, 4.6); ax.axis("off")
B,G,A,P,R,I,M = (PALETTE['blue'],PALETTE['green'],PALETTE['amber'],
                 PALETTE['purple'],PALETTE['red'],PALETTE['ink'],PALETTE['muted'])
for k,(ttl,col,x0) in enumerate([("HMM  (generative)", P, 0.5),
                                 ("MEMM  (discriminative)", G, 5.9)]):
    ax.text(x0+2.3, 4.25, ttl, fontsize=10.5, color=col, ha="center", fontweight="bold")
    for i in range(3):
        x = x0 + 0.65 + i*1.65
        ax.add_patch(Circle((x, 3.05), 0.40, facecolor=col, alpha=0.16,
                            edgecolor=col, lw=1.5, zorder=3))
        ax.text(x, 3.05, "t%d" % (i+1), fontsize=8.5, color=col,
                ha="center", va="center", fontweight="bold", zorder=4)
        rbox(ax, x-0.44, 1.30, 0.88, 0.44, "w%d" % (i+1), M, fs=8.5)
        if k == 0:
            ax.annotate("", xy=(x, 1.84), xytext=(x, 2.60),
                        arrowprops=dict(arrowstyle="-|>", color=col, lw=1.4,
                                        mutation_scale=13))
        else:
            ax.annotate("", xy=(x, 2.60), xytext=(x, 1.84),
                        arrowprops=dict(arrowstyle="-|>", color=col, lw=1.4,
                                        mutation_scale=13))
        if i < 2:
            ax.annotate("", xy=(x+1.65-0.44, 3.05), xytext=(x+0.44, 3.05),
                        arrowprops=dict(arrowstyle="-|>", color=col, lw=1.4,
                                        mutation_scale=13))
    lab = (r"tag $\rightarrow$ word" if k==0 else r"word $\rightarrow$ tag")
    ax.text(x0+2.3, 0.80, lab, fontsize=9.5, color=col, ha="center", fontweight="bold")
    eq = (r"$P(w_i\mid t_i)$  likelihood" if k==0
          else r"$P(t_i\mid w_i,t_{i-1})$  posterior")
    ax.text(x0+2.3, 0.33, eq, fontsize=9, color=I, ha="center")
ax.plot([5.55, 5.55], [0.15, 4.10], color=M, lw=0.8, ls=(0,(4,3)))
save(fig, "f07_hmm_vs_memm")
