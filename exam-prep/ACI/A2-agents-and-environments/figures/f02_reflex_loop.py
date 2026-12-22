from _hdr import *
fig, ax = plt.subplots(figsize=(7.4,3.4))
ax.axis('off'); ax.set_xlim(0,10); ax.set_ylim(0,6)
for i,(lab,st) in enumerate([("A","Dirty"),("B","Clean")]):
    x = 0.35+i*2.35
    col = PALETTE['red'] if st=="Dirty" else PALETTE['green']
    rbox(ax, x, 3.5, 2.1, 1.4, f"{lab}\n{st}", col, fs=10)
ax.text(2.6, 5.35, "the world", fontsize=9, color=PALETTE['muted'], ha='center')
ax.add_patch(Circle((3.75,3.0), 0.40, facecolor=PALETTE['blue'], zorder=5))
ax.text(3.75,3.0,"ag", fontsize=7.5, color='white', ha='center', va='center',
        zorder=6, weight='bold')
arrow(ax,(3.75,3.42),(3.75,3.52),PALETTE['blue'],lw=1.4)
ax.text(3.75, 2.32, "sees [Clean]\nno location sensor", fontsize=8.5,
        color=PALETTE['muted'], ha='center', va='top')
cx, cy, r = 7.7, 3.35, 1.08
for ang, lab in [(90,"see Clean"),(330,"go Right"),(210,"bump the wall")]:
    a = np.deg2rad(ang)
    ax.text(cx+r*1.70*np.cos(a), cy+r*1.70*np.sin(a), lab, fontsize=8.8,
            color=PALETTE['red'], ha='center', va='center')
for k in range(3):
    a0 = np.deg2rad(90 - k*120 - 30); a1 = np.deg2rad(90 - (k+1)*120 + 30)
    ax.add_patch(FancyArrowPatch((cx+r*np.cos(a0), cy+r*np.sin(a0)),
                                 (cx+r*np.cos(a1), cy+r*np.sin(a1)),
                                 connectionstyle="arc3,rad=-0.30",
                                 arrowstyle="-|>", mutation_scale=13,
                                 color=PALETTE['red'], lw=1.7))
ax.text(cx, cy, "for ever", fontsize=9.5, color=PALETTE['red'],
        ha='center', va='center', weight='bold')
ax.text(5.0, 0.52, "A is never cleaned. The agent is not broken — it simply cannot "
        "tell this\nsituation apart from the one where it has already finished.",
        fontsize=9, color=PALETTE['ink'], ha='center', va='center')
save(fig,"f02_reflex_loop.png")
