exec(open("/Users/raviteja/Documents/MTech/sem-1-2/_exam-prep/NLP/N5-neural-networks-units-xor/figures/_hdr.py").read())
fig, axes = plt.subplots(1, 3, figsize=(7.6, 2.7))
TT = {"AND": {(0,0):0,(0,1):0,(1,0):0,(1,1):1},
      "OR":  {(0,0):0,(0,1):1,(1,0):1,(1,1):1},
      "XOR": {(0,0):0,(0,1):1,(1,0):1,(1,1):0}}
lines = {"AND": (-1, 1), "OR": (-1, 0), "XOR": None}
for ax, nm in zip(axes, ["AND", "OR", "XOR"]):
    for (a,b), v in TT[nm].items():
        col = PALETTE['green'] if v else PALETTE['red']
        ax.scatter([a],[b], s=180, c=col, zorder=4, edgecolors="white", linewidths=1.6)
        ax.text(a, b-0.23, str(v), ha="center", fontsize=9.5, color=col, fontweight="bold")
    if lines[nm]:
        m, c = lines[nm]
        xs = np.linspace(-0.45, 1.45, 10)
        ax.plot(xs, m*xs + c, color=PALETTE['ink'], lw=2.0, ls="--")
        ax.text(0.5, 1.46, "one line separates them", ha="center", fontsize=8.5,
                color=PALETTE['ink'])
    else:
        for (m, c, al) in [(-1, 0.5, .5), (-1, 1.5, .5), (1, 0.2, .5)]:
            xs = np.linspace(-0.45, 1.45, 10)
            ax.plot(xs, m*xs + c, color=PALETTE['red'], lw=1.3, ls=":", alpha=al)
        ax.text(0.5, 1.46, "no line can", ha="center", fontsize=9,
                color=PALETTE['red'], fontweight="bold")
    ax.set_title(nm, fontsize=11.5, color=PALETTE['ink'], fontweight="bold", pad=16)
    ax.set_xlim(-0.5, 1.5); ax.set_ylim(-0.5, 1.72)
    ax.set_xticks([0,1]); ax.set_yticks([0,1])
    ax.set_xlabel("x$_1$", fontsize=9); ax.set_ylabel("x$_2$", fontsize=9)
    ax.grid(alpha=.25)
fig.tight_layout(); save(fig, "f04_linear_sep.png")
