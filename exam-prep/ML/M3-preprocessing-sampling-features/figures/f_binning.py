exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
C = PALETTE
import numpy as np
rng = np.random.default_rng(11)
v = np.sort(np.concatenate([rng.normal(27, 4.5, 56), rng.normal(70, 6.0, 4)]))
n, N = len(v), 4

fig, axes = plt.subplots(1, 2, figsize=(11.2, 3.6))
A, B = v.min(), v.max(); W = (B - A) / N
edges_w = [A + i*W for i in range(N+1)]
cut = [int(round(n*i/N)) for i in range(N+1)]
edges_d = [v[0]] + [(v[cut[i]-1] + v[cut[i]])/2 for i in range(1, N)] + [v[-1]]
cnt_w = [int(((v >= edges_w[i]) & ((v <= edges_w[i+1]) if i == N-1 else (v < edges_w[i+1]))).sum())
         for i in range(N)]
cnt_d = [cut[i+1] - cut[i] for i in range(N)]
BC = [C["blue"], C["green"], C["amber"], C["purple"]]

for ax, edges, cnt, title, note, col in (
    (axes[0], edges_w, cnt_w, "Equal-width   W = (B − A) / N",
     "four bins of equal SIZE.\nthe four outliers near 70 stretch the range,\nso bins 2, 3 and 4 end up nearly empty", C["red"]),
    (axes[1], edges_d, cnt_d, "Equal-depth   (equal frequency)",
     "four bins of equal COUNT: 15 each.\nthe bin WIDTHS now differ wildly —\nthat is the price, and it is usually worth it", C["green"])):
    ax.set_xlim(A-4, B+4); ax.set_ylim(-1.7, 4.5); ax.set_yticks([])
    span = (B + 2) - (A - 2)
    for i in range(N):
        lo, hi = edges[i], edges[i+1]
        ax.axvspan(lo, hi, color=BC[i], alpha=0.13)
        lx = (A - 2) + span * (i + 0.5) / N          # labels fanned evenly, not over the bins
        yl = 3.70 if i % 2 == 0 else 2.80
        ax.text(lx, yl, f"bin {i+1}\nn = {cnt[i]}", ha="center", va="center",
                fontsize=7.8, color=BC[i], fontweight="bold")
        ax.plot([lx, (lo+hi)/2], [yl-0.50, 1.35], lw=0.7, color=BC[i], alpha=0.65)
        ax.plot([lo, lo], [-0.3, 1.25], lw=1.0, color=C["grid"])
    ax.plot([edges[-1]]*2, [-0.3, 1.25], lw=1.0, color=C["grid"])
    ax.plot(v, np.full_like(v, 0.5), "o", ms=4.2, color=C["ink"], alpha=0.5, mec="none")
    ax.set_title(title, fontsize=9.2, color=C["ink"], pad=6)
    ax.set_xlabel("age", fontsize=8.0)
    ax.text((A+B)/2, -1.25, note, ha="center", va="center", fontsize=7.6, color=col)
fig.suptitle("binning the same 60 ages into four bins — the two schemes the deck names",
             fontsize=9.0, color=C["muted"], y=1.0)
fig.tight_layout(rect=(0, 0, 1, 0.93))
save(fig, "binning")
