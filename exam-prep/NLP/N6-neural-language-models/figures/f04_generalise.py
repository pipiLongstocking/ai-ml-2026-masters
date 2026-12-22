exec(open("/Users/raviteja/Documents/MTech/sem-1-2/_exam-prep/NLP/N6-neural-language-models/figures/_hdr.py").read())
fig, axes = plt.subplots(1, 2, figsize=(7.5, 3.0))
B,G,R,P,A,M = (PALETTE['blue'],PALETTE['green'],PALETTE['red'],
               PALETTE['purple'],PALETTE['amber'],PALETTE['muted'])
ax = axes[0]
ax.set_xlim(0,10); ax.set_ylim(0,10); ax.axis("off")
ax.set_title("n-gram LM", fontsize=11.5, color=R, fontweight="bold", pad=8)
ax.text(5, 8.8, "saw in training:", ha="center", fontsize=9, color=M)
ax.text(5, 7.9, "“the cat gets fed”", ha="center", fontsize=10, color=G, fontweight="bold")
ax.text(5, 6.6, "at test time:", ha="center", fontsize=9, color=M)
ax.text(5, 5.7, "“the dog gets ___”", ha="center", fontsize=10, color=I if False else PALETTE['ink'],
        fontweight="bold")
ax.add_patch(FancyBboxPatch((1.0, 2.5), 8.0, 2.4,
             boxstyle="round,pad=0.08,rounding_size=0.2", fc="white", ec=R, lw=2.0))
ax.text(5, 4.15, r"$C(\mathrm{dog\ gets},\ \mathrm{fed}) = 0$", ha="center",
        fontsize=11, color=R)
ax.text(5, 3.35, r"$P(\mathrm{fed} \mid \mathrm{dog\ gets}) = 0$", ha="center",
        fontsize=11, color=R, fontweight="bold")
ax.text(5, 1.5, "cannot predict it — the words are atoms,\nand “cat” tells it nothing about “dog”",
        ha="center", fontsize=9, color=R, style="italic")
ax = axes[1]
ax.set_title("neural LM", fontsize=11.5, color=G, fontweight="bold", pad=8)
np.random.seed(3)
pts = {"cat":(0.80,0.74),"dog":(0.86,0.70),"kitten":(0.74,0.80),"puppy":(0.90,0.76),
       "car":(0.16,0.22),"truck":(0.22,0.16)}
for n,(x,y) in pts.items():
    isan = n in ("cat","dog","kitten","puppy")
    c = G if isan else M
    big = n in ("cat","dog")
    ax.scatter([x],[y], s=150 if big else 60, c=c, zorder=4,
               edgecolors="white", linewidths=1.4, alpha=1 if big else 0.55)
    ax.text(x, y+0.055, n, ha="center", fontsize=9 if big else 7.5,
            color=c, fontweight="bold" if big else "normal")
ax.annotate("", xy=pts["dog"], xytext=pts["cat"],
            arrowprops=dict(arrowstyle="<|-|>", color=P, lw=1.8))
ax.text(0.83, 0.645, "close together", ha="center", fontsize=8.5, color=P, fontweight="bold")
ax.set_xlim(0,1.05); ax.set_ylim(0,1.0)
ax.set_xticks([]); ax.set_yticks([])
ax.text(0.5, 0.42, "“dog” lands almost exactly where\n“cat” lands in the input layer,\n"
                   "so it produces almost the same\noutput distribution",
        ha="center", fontsize=8.5, color=G, transform=ax.transAxes)
ax.text(0.5, 0.06, "it CAN predict “fed”", ha="center", fontsize=10,
        color=G, fontweight="bold", transform=ax.transAxes)
for sp in ax.spines.values(): sp.set_color(PALETTE['grid'])
fig.tight_layout(); save(fig, "f04_generalise.png")
