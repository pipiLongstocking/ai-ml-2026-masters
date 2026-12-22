exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE

fig, axes = plt.subplots(1, 3, figsize=(11.6, 4.0))
cols = [C["blue"], C["amber"]]
titles = ["start:  candidates 1 and 2",
          "after the first E-step",
          "after the M-step  \u2014  converged"]

states = [
    (None,            [X[0], X[1]]),
    (RUN[0]["lbl"],   [X[0], X[1]]),
    (RUN[0]["lbl"],   CEN1),
]
for ax, (lbl, cen), t in zip(axes, states, titles):
    for i in range(N):
        c = C["muted"] if lbl is None else cols[lbl[i]]
        ax.plot(X[i][0], X[i][1], "o", ms=9, color=c, zorder=4)
        ax.annotate(LABELS[i], (X[i][0], X[i][1]), textcoords="offset points",
                    xytext=(7, 5), fontsize=8.5, color=C["ink"])
    if lbl is not None:
        for i in range(N):
            ax.plot([X[i][0], cen[lbl[i]][0]], [X[i][1], cen[lbl[i]][1]],
                    "-", color=cols[lbl[i]], lw=0.9, alpha=0.55, zorder=2)
    for k, c in enumerate(cen):
        ax.plot(c[0], c[1], "X", ms=15, mew=2.0, color=cols[k],
                mec="white", zorder=6)
    ax.set_xlim(52, 89)
    ax.set_ylim(164, 192)
    ax.set_xlabel("weight", fontsize=9.5)
    ax.set_title(t, fontsize=10.6, fontweight="bold", color=C["ink"])
    ax.grid(alpha=0.22)
axes[0].set_ylabel("glucose level", fontsize=9.5)

fig.subplots_adjust(wspace=0.26, bottom=0.20)
fig.text(0.5, -0.09,
         "The whole algorithm in three pictures. Left: two data points are "
         "chosen as the starting centroids (the crosses). Middle: the E-step "
         "assigns\nevery point to its nearest centroid \u2014 and already the "
         "right answer appears, $C_1 = \\{1,4,5,6,7,8\\}$ and $C_2 = \\{2,3\\}$. "
         "Right: the M-step moves each\ncross to the mean of its members, "
         "$(73.83,\\ 182.83)$ and $(58,\\ 169)$. A second E-step moves nothing, "
         "so the algorithm stops: two iterations.",
         ha="center", fontsize=9.3, color=C["muted"], linespacing=1.55)

save(fig, "run")
