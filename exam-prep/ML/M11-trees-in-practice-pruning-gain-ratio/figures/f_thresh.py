exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE
import numpy as np
fig, (ax, bx) = plt.subplots(2, 1, figsize=(11.4, 5.6),
                             gridspec_kw={"height_ratios": [1, 1.25]})
xs = [t for t, _ in TEMP]
for x, lab in TEMP:
    col = C["green"] if lab == "Yes" else C["red"]
    ax.plot(x, 0, "o", ms=16, color=col, alpha=0.9, zorder=4)
    ax.text(x, 0, "Y" if lab == "Yes" else "N", ha="center", va="center",
            fontsize=9, color="white", fontweight="bold", zorder=5)
    ax.text(x, -0.42, str(x), ha="center", fontsize=8.6, color=C["ink"])
ax.plot([36, 94], [0, 0], color=C["grid"], lw=1.2, zorder=1)
CAND = [(xs[i] + xs[i+1]) / 2 for i in range(len(xs) - 1)]
for c in CAND:
    i = xs.index(max(x for x in xs if x < c))
    change = TEMP[i][1] != TEMP[i+1][1]
    col = C["amber"] if change else C["muted"]
    ax.plot([c, c], [-0.22, 0.22], color=col, lw=2.4 if change else 1.1,
            ls="-" if change else ":", zorder=3)
    if change:
        ax.text(c, 0.40, f"c = {c:.0f}", ha="center", fontsize=9,
                color=col, fontweight="bold")
ax.set_xlim(34, 96); ax.set_ylim(-0.95, 0.75); ax.axis("off")
ax.set_title("sort by the value, then look only where the CLASS CHANGES",
             fontsize=10.4, color=C["ink"], pad=6)
ax.text(50, -0.66, "the dotted lines are candidates the class-change rule lets you skip",
        ha="center", fontsize=7.8, color=C["muted"])
gs = [tgain(c) for c in CAND]
cols = []
for c in CAND:
    i = xs.index(max(x for x in xs if x < c))
    cols.append(C["amber"] if TEMP[i][1] != TEMP[i+1][1] else C["muted"])
bars = bx.bar(range(len(CAND)), gs, color=cols, alpha=0.85, edgecolor=cols)
for k, (c, g) in enumerate(zip(CAND, gs)):
    bx.text(k, g + 0.012, f"{g:.4f}", ha="center", fontsize=8.4,
            color=cols[k], fontweight="bold" if g == max(gs) else "normal")
bx.set_xticks(range(len(CAND)))
bx.set_xticklabels([f"c = {c:.0f}" for c in CAND], fontsize=8.6)
bx.set_ylabel("information gain", fontsize=9.4)
bx.set_ylim(0, max(gs) * 1.30); bx.grid(alpha=0.14, axis="y")
k = int(np.argmax(gs))
bx.annotate("the best threshold, and it sits\nexactly on a class change",
            (k, gs[k]), textcoords="offset points", xytext=(96, 14),
            fontsize=8.4, color=C["amber"], ha="center",
            arrowprops=dict(arrowstyle="->", color=C["amber"], lw=1.3))
bx.set_title("every candidate, scored \u2014 and the winner is always at a boundary",
             fontsize=10.0, color=C["amber"], pad=8)
fig.tight_layout()
save(fig, "thresh")
print("  candidates:", [f"{c:.0f}:{g:.4f}" for c, g in zip(CAND, gs)])
print("  best:", CAND[k], f"{gs[k]:.4f}")
