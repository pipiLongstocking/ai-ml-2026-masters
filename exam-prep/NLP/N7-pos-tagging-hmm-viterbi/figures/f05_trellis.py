exec(open("/Users/raviteja/Documents/MTech/sem-1-2/_exam-prep/NLP/N7-pos-tagging-hmm-viterbi/figures/_hdr.py").read())
fig, ax = plt.subplots(figsize=(7.4, 3.9))
ax.set_xlim(0, 11); ax.set_ylim(0, 6.2); ax.axis("off")
B,G,A,P,R,I,M = (PALETTE['blue'],PALETTE['green'],PALETTE['amber'],
                 PALETTE['purple'],PALETTE['red'],PALETTE['ink'],PALETTE['muted'])
words = ["the", "doctor", "is", "in"]
tags  = ["Noun", "Verb", "Det", "Prep", "Adv"]
V = [[0, .0756, .001512, 0],
     [0, .00021, .027216, 0],
     [.21, 0, 0, 0],
     [0, 0, 0, .0054432],
     [0, 0, 0, .00027216]]
xs = [1.9, 4.1, 6.3, 8.5]
ys = [5.05, 4.25, 3.45, 2.65, 1.85]
best = [2, 0, 1, 3]
for j,w in enumerate(words):
    ax.text(xs[j], 5.78, w, fontsize=10.5, color=I, ha="center",
            fontweight="bold", family="monospace")
for i,t in enumerate(tags):
    ax.text(0.75, ys[i], t, fontsize=9.5, color=M, ha="right", va="center")
for j in range(3):
    for i in range(5):
        for k in range(5):
            if V[i][j] > 0 and V[k][j+1] > 0:
                on = (best[j]==i and best[j+1]==k)
                ax.plot([xs[j]+0.40, xs[j+1]-0.40], [ys[i], ys[k]],
                        color=R if on else M, lw=2.0 if on else 0.7,
                        alpha=1.0 if on else 0.30, zorder=1)
for j in range(4):
    for i in range(5):
        v = V[i][j]
        live = v > 0
        on = (best[j]==i)
        col = R if on else (B if live else M)
        ax.add_patch(FancyBboxPatch((xs[j]-0.44, ys[i]-0.21), 0.88, 0.42,
                     boxstyle="round,pad=0.03,rounding_size=0.08",
                     fc=col if live else "white", alpha=0.20 if live else 1.0,
                     ec=col, lw=1.6 if on else (1.1 if live else 0.6), zorder=2))
        txt = (("%.3g" % v) if v < 0.001 else ("%.4g" % v)) if live else "0"
        ax.text(xs[j], ys[i], txt, fontsize=7.4, color=col if live else M,
                ha="center", va="center", fontweight="bold" if on else "normal",
                zorder=3)
ax.text(5.2, 1.05, "Det  →  Noun  →  Verb  →  Prep",
        fontsize=10.5, color=R, ha="center", fontweight="bold")
ax.text(5.2, 0.55, "every cell keeps ONE number and ONE back-pointer",
        fontsize=9.5, color=M, ha="center", style="italic")
ax.text(10.3, 3.45, "zeros kill\nwhole paths", fontsize=8.5, color=M,
        ha="center", va="center", style="italic")
save(fig, "f05_trellis")
