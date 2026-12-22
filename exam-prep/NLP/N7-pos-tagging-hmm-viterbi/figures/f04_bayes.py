exec(open("/Users/raviteja/Documents/MTech/sem-1-2/_exam-prep/NLP/N7-pos-tagging-hmm-viterbi/figures/_hdr.py").read())
fig, ax = plt.subplots(figsize=(7.3, 3.2))
ax.set_xlim(0, 11); ax.set_ylim(0, 4.8); ax.axis("off")
B,G,A,P,R,I,M = (PALETTE['blue'],PALETTE['green'],PALETTE['amber'],
                 PALETTE['purple'],PALETTE['red'],PALETTE['ink'],PALETTE['muted'])
steps = [(r"$\hat{T}=\arg\max_T\ P(T\mid W)$",
          "what we want, but cannot count", R),
         (r"$=\arg\max_T\ \dfrac{P(W\mid T)\,P(T)}{P(W)}$",
          "Bayes' rule", A),
         (r"$=\arg\max_T\ P(W\mid T)\,P(T)$",
          r"$P(W)$ is the same for every $T$, so drop it", B),
         (r"$\approx\arg\max_T\ \prod_i P(w_i\mid t_i)\,P(t_i\mid t_{i-1})$",
          "two independence assumptions", G)]
for i,(eq,note,col) in enumerate(steps):
    y = 4.05 - i*1.02
    ax.add_patch(FancyBboxPatch((0.35, y-0.33), 6.6, 0.70,
                 boxstyle="round,pad=0.05,rounding_size=0.10",
                 fc=col, alpha=0.09, ec=col, lw=1.3, zorder=2))
    ax.text(0.60, y, eq, fontsize=10.5, color=I, va="center", zorder=3)
    ax.text(7.25, y, note, fontsize=8.8, color=col, va="center", style="italic")
    if i < 3:
        ax.annotate("", xy=(3.6, y-0.40), xytext=(3.6, y-0.62),
                    arrowprops=dict(arrowstyle="-|>", color=M, lw=1.2, mutation_scale=12))
ax.text(1.95, 0.22, "emission", fontsize=9, color=G, ha="center", fontweight="bold")
ax.text(4.60, 0.22, "transition", fontsize=9, color=P, ha="center", fontweight="bold")
save(fig, "f04_bayes")
