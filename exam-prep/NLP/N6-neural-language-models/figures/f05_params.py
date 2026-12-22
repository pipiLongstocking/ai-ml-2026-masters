exec(open("/Users/raviteja/Documents/MTech/sem-1-2/_exam-prep/NLP/N6-neural-language-models/figures/_hdr.py").read())
fig, ax = plt.subplots(figsize=(7.2, 2.9))
B,G,R,A,M,I = (PALETTE['blue'],PALETTE['green'],PALETTE['red'],
               PALETTE['amber'],PALETTE['muted'],PALETTE['ink'])
labels = ["neural LM\n(5.18M params)", "bigram table\n($10^8$ cells)",
          "trigram table\n($10^{12}$ cells)", "4-gram table\n($10^{16}$ cells)"]
vals = [5.18e6, 1e8, 1e12, 1e16]
cols = [G, A, R, R]
bars = ax.barh(range(4), [np.log10(v) for v in vals], color=cols, alpha=.85, height=.62)
ax.set_yticks(range(4)); ax.set_yticklabels(labels, fontsize=9)
ax.invert_yaxis()
ax.set_xlabel(r"$\log_{10}$ of the number of stored numbers", fontsize=9.5)
ax.set_xlim(0, 19)
for i,v in enumerate(vals):
    ax.text(np.log10(v)+0.25, i, f"$10^{{{np.log10(v):.1f}}}$", va="center",
            fontsize=9, color=cols[i], fontweight="bold")
ax.grid(alpha=.25, axis="x")
ax.text(0.98, 0.06, "and almost every n-gram cell is ZERO",
        transform=ax.transAxes, ha="right", fontsize=9, color=R,
        fontweight="bold")
fig.tight_layout(); save(fig, "f05_params.png")
