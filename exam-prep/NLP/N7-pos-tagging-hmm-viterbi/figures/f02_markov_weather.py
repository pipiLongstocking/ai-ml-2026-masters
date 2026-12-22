exec(open("/Users/raviteja/Documents/MTech/sem-1-2/_exam-prep/NLP/N7-pos-tagging-hmm-viterbi/figures/_hdr.py").read())
fig, ax = plt.subplots(figsize=(7.2, 3.0))
ax.set_xlim(0, 10); ax.set_ylim(0, 4.4); ax.axis("off")
B,G,P,R,I,M = (PALETTE['blue'],PALETTE['green'],PALETTE['purple'],
               PALETTE['red'],PALETTE['ink'],PALETTE['muted'])
pos = {"COLD": (2.1, 2.3), "WARM": (6.0, 2.3)}
cols = {"COLD": B, "WARM": R}
for n,(x,y) in pos.items():
    ax.add_patch(Circle((x,y), 0.66, facecolor=cols[n], alpha=0.15,
                        edgecolor=cols[n], lw=1.8, zorder=3))
    ax.text(x, y, n, fontsize=10, color=cols[n], ha="center", va="center",
            fontweight="bold", zorder=4)
ax.annotate("", xy=(5.30,2.58), xytext=(2.80,2.58),
            arrowprops=dict(arrowstyle="-|>", color=M, lw=1.4,
                            connectionstyle="arc3,rad=-0.30", mutation_scale=15))
ax.text(4.05, 3.30, "0.4", fontsize=9.5, color=M, ha="center")
ax.annotate("", xy=(2.80,2.02), xytext=(5.30,2.02),
            arrowprops=dict(arrowstyle="-|>", color=M, lw=1.4,
                            connectionstyle="arc3,rad=-0.30", mutation_scale=15))
ax.text(4.05, 1.12, "0.3", fontsize=9.5, color=M, ha="center")
for n,dx in [("COLD",-1),("WARM",1)]:
    x,y = pos[n]
    ax.annotate("", xy=(x+dx*0.26, y+0.61), xytext=(x+dx*0.61, y+0.26),
                arrowprops=dict(arrowstyle="-|>", color=cols[n], lw=1.4,
                                connectionstyle="arc3,rad=%.1f" % (2.2*dx),
                                mutation_scale=15))
    ax.text(x+dx*0.86, y+1.02, "0.6", fontsize=9.5, color=cols[n], ha="center")
for n,p in [("COLD","0.8"),("WARM","0.2")]:
    x,y = pos[n]
    ax.annotate("", xy=(x, y-0.70), xytext=(x, y-1.42),
                arrowprops=dict(arrowstyle="-|>", color=P, lw=1.3, mutation_scale=14))
    ax.text(x, y-1.70, r"$\pi$ = "+p, fontsize=9.5, color=P, ha="center")
ax.text(4.05, 4.12, "a Markov chain: the state IS the observation",
        fontsize=10.5, color=I, ha="center", fontweight="bold")
ax.add_patch(FancyBboxPatch((7.35,0.45), 2.45, 1.95,
             boxstyle="round,pad=0.04,rounding_size=0.12",
             fc="white", ec=G, lw=1.6, zorder=2))
ax.text(8.58, 2.10, "4 warm days", fontsize=9.5, color=G, ha="center",
        fontweight="bold", zorder=3)
for i,s in enumerate([r"$P(3,3,3,3)$", r"$=\pi_3\,a_{33}^{3}$",
                      r"$=0.2\times 0.6^3$", r"$=0.0432$"]):
    ax.text(8.58, 1.74-i*0.33, s, fontsize=8.5, color=I, ha="center", zorder=3)
save(fig, "f02_markov_weather")
