exec(open("/Users/raviteja/Documents/MTech/sem-1-2/_exam-prep/NLP/N7-pos-tagging-hmm-viterbi/figures/_hdr.py").read())
fig, ax = plt.subplots(figsize=(7.3, 3.3))
ax.set_xlim(0, 11); ax.set_ylim(0, 5.0); ax.axis("off")
B,G,A,P,R,I,M = (PALETTE['blue'],PALETTE['green'],PALETTE['amber'],
                 PALETTE['purple'],PALETTE['red'],PALETTE['ink'],PALETTE['muted'])
tags  = ["DT", "NN", "VBZ"]
words = ["the", "dog", "runs"]
xs = [2.2, 5.0, 7.8]
for i,(t,w,x) in enumerate(zip(tags,words,xs)):
    ax.add_patch(Circle((x, 3.45), 0.52, facecolor=P, alpha=0.16,
                        edgecolor=P, lw=1.7, zorder=3))
    ax.text(x, 3.45, t, fontsize=10, color=P, ha="center", va="center",
            fontweight="bold", zorder=4)
    rbox(ax, x-0.62, 1.15, 1.24, 0.52, w, G, fs=10)
    ax.annotate("", xy=(x, 1.80), xytext=(x, 2.90),
                arrowprops=dict(arrowstyle="-|>", color=G, lw=1.5, mutation_scale=15))
    ax.text(x+0.20, 2.33, r"$b$", fontsize=9.5, color=G, ha="left")
    if i < 2:
        ax.annotate("", xy=(xs[i+1]-0.56, 3.45), xytext=(x+0.56, 3.45),
                    arrowprops=dict(arrowstyle="-|>", color=P, lw=1.6, mutation_scale=15))
        ax.text((x+xs[i+1])/2, 3.70, r"$a$", fontsize=9.5, color=P, ha="center")
ax.annotate("", xy=(1.64, 3.45), xytext=(0.70, 3.45),
            arrowprops=dict(arrowstyle="-|>", color=M, lw=1.5, mutation_scale=15))
ax.text(0.45, 3.45, r"$\pi$", fontsize=10, color=M, ha="center", va="center")
ax.text(9.95, 3.45, "HIDDEN",   fontsize=9.5, color=P, ha="center",
        va="center", fontweight="bold", rotation=90)
ax.text(9.95, 1.41, "OBSERVED", fontsize=9.5, color=G, ha="center",
        va="center", fontweight="bold", rotation=90)
ax.text(5.0, 4.70, "Hidden Markov Model: you see the words, you infer the tags",
        fontsize=10.5, color=I, ha="center", fontweight="bold")
ax.text(5.0, 0.42, r"transition $a_{ij}=P(t_i\mid t_{i-1})$     "
                   r"emission $b_i(w)=P(w\mid t_i)$",
        fontsize=9.5, color=M, ha="center")
save(fig, "f03_hmm")
