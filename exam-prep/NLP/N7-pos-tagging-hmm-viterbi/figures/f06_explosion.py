exec(open("/Users/raviteja/Documents/MTech/sem-1-2/_exam-prep/NLP/N7-pos-tagging-hmm-viterbi/figures/_hdr.py").read())
fig, ax = plt.subplots(figsize=(7.2, 2.9))
ax.set_xlim(0, 11); ax.set_ylim(0, 4.4); ax.axis("off")
B,G,A,P,R,I,M = (PALETTE['blue'],PALETTE['green'],PALETTE['amber'],
                 PALETTE['purple'],PALETTE['red'],PALETTE['ink'],PALETTE['muted'])
ns = [1,2,3,4,5,10,20]
N  = 45
ax.text(5.5, 4.15, "why you cannot just score every tag sequence",
        fontsize=10.5, color=I, ha="center", fontweight="bold")
ax.text(2.45, 3.60, "words", fontsize=9.5, color=M, ha="center", fontweight="bold")
ax.text(5.60, 3.60, r"sequences $= 45^{\,n}$", fontsize=9.5, color=R,
        ha="center", fontweight="bold")
ax.text(9.10, 3.60, "Viterbi cells", fontsize=9.5, color=G, ha="center", fontweight="bold")
for i,n in enumerate(ns):
    y = 3.18 - i*0.42
    tot = N**n
    s = ("%d" % tot) if tot < 1e6 else (r"$\approx 10^{%.0f}$" % __import__("math").log10(tot))
    ax.text(2.45, y, str(n), fontsize=9, color=I, ha="center", family="monospace")
    ax.text(5.60, y, s, fontsize=9, color=R, ha="center")
    ax.text(9.10, y, str(N*n), fontsize=9, color=G, ha="center", family="monospace")
ax.plot([0.9, 10.3], [3.40, 3.40], color=M, lw=0.8)
ax.text(5.5, 0.18, "a 20-word sentence: $10^{33}$ sequences, or 900 cells",
        fontsize=9.5, color=M, ha="center", style="italic")
save(fig, "f06_explosion")
