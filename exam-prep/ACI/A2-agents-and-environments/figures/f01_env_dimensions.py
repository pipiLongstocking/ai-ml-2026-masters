from _hdr import *
fig, ax = plt.subplots(figsize=(7.4,4.3))
ax.axis('off'); ax.set_xlim(0,10); ax.set_ylim(0,10)
dims = [("observability","fully observable","partially / non-observable"),
        ("determinism","deterministic","stochastic"),
        ("episode structure","episodic","sequential"),
        ("time","static","semi-dynamic / dynamic"),
        ("values","discrete","continuous"),
        ("company","single agent","multi-agent")]
y = 9.0
for name, easy, hard in dims:
    ax.text(0.1, y, name, fontsize=9.5, color=PALETTE['muted'], va='center')
    rbox(ax, 2.5, y-0.42, 3.0, 0.84, easy, PALETTE['green'], fs=9)
    rbox(ax, 6.0, y-0.42, 3.6, 0.84, hard, PALETTE['red'], fs=9)
    arrow(ax,(5.6,y),(5.95,y),PALETTE['muted'],lw=1.1)
    y -= 1.45
ax.text(4.0, 0.55, "easier to build for", fontsize=9, color=PALETTE['green'],
        ha='center', style='italic')
ax.text(7.8, 0.55, "harder to build for", fontsize=9, color=PALETTE['red'],
        ha='center', style='italic')
ax.text(5.0, 0.0, "the real world sits on the right of every single row",
        fontsize=9.5, color=PALETTE['ink'], ha='center', weight='bold')
save(fig,"f01_env_dimensions.png")
