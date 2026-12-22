from _hdr import *
fig, ax = plt.subplots(figsize=(7.4,3.8))
bs = np.arange(2,26)
d = 6
bfs = np.array([sum(b**i for i in range(d+1)) for b in bs], dtype=float)
ids = np.array([sum((d-i+1)*b**i for i in range(d+1)) for b in bs], dtype=float)
ax.plot(bs, ids/bfs, color=PALETTE['red'], lw=2.4, label="actual overhead, d = 6")
ax.plot(bs, bs/(bs-1), color=PALETTE['blue'], lw=1.6, ls='--',
        label=r"the limit, $b/(b-1)$")
ax.axhline(1.0, color=PALETTE['muted'], lw=1.0, ls=':')
for b in (2,10,25):
    r = sum((d-i+1)*b**i for i in range(d+1))/sum(b**i for i in range(d+1))
    ax.plot([b],[r],'o',color=PALETTE['amber'],ms=7,zorder=5)
    ax.annotate(f"b={b}\n{r:.2f}x", (b,r), textcoords="offset points",
                xytext=(10,8), fontsize=8.5, color=PALETTE['amber'])
ax.set_xlabel("branching factor b")
ax.set_ylabel("IDS nodes  /  BFS nodes")
ax.set_ylim(0.95, 2.1); ax.set_xlim(1.2, 28)
ax.legend(frameon=False, fontsize=9, loc='upper right')
ax.set_title("Iterative deepening repeats every level — and it is nearly free",
             fontsize=10.5, color=PALETTE['ink'], pad=10)
fig.tight_layout()
save(fig,"f03_ids_overhead.png")
