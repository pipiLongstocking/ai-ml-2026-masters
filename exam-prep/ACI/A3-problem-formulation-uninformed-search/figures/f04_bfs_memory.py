from _hdr import *
fig, ax = plt.subplots(figsize=(7.4,3.8))
ds = np.arange(1,15)
nodes = np.array([sum(10**i for i in range(d+1)) for d in ds], dtype=float)
bfs_mem = nodes*1000
dfs_mem = 10*ds*1000.0
ax.semilogy(ds, bfs_mem, color=PALETTE['red'], lw=2.6, marker='o', ms=4,
            label=r"BFS, $O(b^d)$")
ax.semilogy(ds, dfs_mem, color=PALETTE['green'], lw=2.6, marker='s', ms=4,
            label=r"DFS, $O(bm)$")
for lvl, lab in [(16e9,"16 GB — a laptop"),(1e12,"1 TB — a big disk"),
                 (1e15,"1 PB — a data centre")]:
    ax.axhline(lvl, color=PALETTE['muted'], lw=0.9, ls=':')
    ax.text(1.15, lvl*0.22, lab, fontsize=8.2, color=PALETTE['muted'], ha='left')
ax.text(13.6, 10**8.6,
        "at d = 12\nBFS needs 1.11 PB\nDFS needs 120 kB",
        fontsize=9.2, color=PALETTE['ink'], ha='right', va='center',
        bbox=dict(boxstyle="round,pad=0.4", facecolor='white',
                  edgecolor=PALETTE['grid'], lw=1.0))
ax.set_xlabel("depth of the shallowest solution, d")
ax.set_ylabel("memory needed (bytes, log scale)")
ax.set_title("Memory, not time, is what kills breadth-first search  (b = 10)",
             fontsize=10.5, color=PALETTE['ink'], pad=10)
ax.legend(frameon=False, fontsize=9, loc='upper left')
fig.tight_layout()
save(fig,"f04_bfs_memory.png")
