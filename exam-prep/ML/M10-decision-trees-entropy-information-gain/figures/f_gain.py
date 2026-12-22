exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE
import numpy as np
fig, axes = plt.subplots(1, 4, figsize=(12.2, 4.8))
base = ent(T)
order = sorted(range(4), key=lambda i: -gain(T, i))
for ax, i in zip(axes, order):
    parts = split(T, i)
    g = gain(T, i)
    win = (i == order[0])
    names = list(parts.keys())
    ys = [yn(parts[v])[0] for v in names]
    ns = [yn(parts[v])[1] for v in names]
    xs = np.arange(len(names))
    ax.bar(xs, ys, color=C["green"], alpha=0.85, label="Yes", edgecolor=C["green"])
    ax.bar(xs, ns, bottom=ys, color=C["red"], alpha=0.85, label="No", edgecolor=C["red"])
    for k, v in enumerate(names):
        e = ent(parts[v]); tot = len(parts[v])
        ax.text(k, tot + 0.25, f"H={e:.3f}", ha="center", fontsize=7.4,
                color=C["purple"] if e < 1e-9 else C["ink"],
                fontweight="bold" if e < 1e-9 else "normal")
        ax.text(k, -0.78, f"{tot} rows", ha="center", fontsize=7.0, color=C["muted"])
    ax.set_xticks(xs); ax.set_xticklabels(names, fontsize=8.0)
    ax.set_ylim(-1.3, 9.2); ax.grid(alpha=0.13, axis="y")
    col = C["green"] if win else C["muted"]
    ax.set_title(f"{COLS[i]}\ngain = {g:.4f}" + ("   \u2190 WINS" if win else ""),
                 fontsize=9.8, color=col, pad=8,
                 fontweight="bold" if win else "normal")
    for s in ax.spines.values():
        s.set_edgecolor(col); s.set_linewidth(2.0 if win else 0.8)
    print(f"  Gain(S, {COLS[i]:12s}) = {g:.4f}")
axes[0].set_ylabel("rows in the branch", fontsize=9.2)
axes[0].legend(fontsize=7.8, loc="upper right")
fig.suptitle(f"which attribute at the root?  Entropy(S) = {base:.4f} with 9 Yes and 5 No "
             "\u2014 split four ways and see which leaves the least mess",
             fontsize=9.8, color=C["ink"], y=0.985)
fig.tight_layout(rect=(0, 0, 1, 0.90))
save(fig, "gain")
