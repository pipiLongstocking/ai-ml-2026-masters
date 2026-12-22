from _hdr import *
P = PALETTE

def simulate(policy, dirt0, steps=12, move_cost=0.0):
    pos, dirt, moves = 0, list(dirt0), 0
    for _ in range(steps):
        percept = ('A' if pos==0 else 'B', 'Dirty' if dirt[pos] else 'Clean')
        act = policy(percept)
        if act=='Suck':
            if dirt[pos]: dirt[pos]=0
        elif act=='Left':
            if pos==1: pos=0
            moves+=1
        elif act=='Right':
            if pos==0: pos=1
            moves+=1
    return sum(1 for d in dirt if d==0) - move_cost*moves

reflex = lambda p: 'Suck' if p[1]=='Dirty' else ('Right' if p[0]=='A' else 'Left')
lazy   = lambda p: 'Suck' if p[1]=='Dirty' else 'NoOp'
worlds = [(1,1),(1,0),(0,1),(0,0)]
labels = ["both dirty","A dirty","B dirty","both clean"]

fig, axes = plt.subplots(1, 2, figsize=(10.4, 4.2))
for ax, cost, ttl in zip(axes, (0.0, 0.1),
        ("Measure A:  squares left clean\n(movement is free)",
         "Measure B:  squares left clean,\nminus 0.1 per move")):
    r = [simulate(reflex,w,move_cost=cost) for w in worlds]
    l = [simulate(lazy,  w,move_cost=cost) for w in worlds]
    x = np.arange(4); wd = 0.36
    ax.bar(x-wd/2, r, wd, color=P['blue'],  label="keeps patrolling")
    ax.bar(x+wd/2, l, wd, color=P['green'], label="stops when clean")
    for xi, v in zip(x-wd/2, r):
        ax.text(xi, v+0.05 if v>=0 else v-0.18, f"{v:.1f}", ha="center",
                fontsize=8, color=P['blue'])
    for xi, v in zip(x+wd/2, l):
        ax.text(xi, v+0.05, f"{v:.1f}", ha="center", fontsize=8, color=P['green'])
    ax.set_xticks(x); ax.set_xticklabels(labels, fontsize=8.5)
    ax.set_ylabel("score after 12 steps")
    ax.set_title(ttl, fontsize=10, color=P['ink'])
    ax.axhline(0, color=P['grid'], lw=1)
    ax.set_ylim(0, 2.45)
    mr, ml = sum(r)/4, sum(l)/4
    win = "patrolling" if mr>ml else "stopping"
    c = P['blue'] if mr>ml else P['green']
    ax.text(1.5, 2.22, f"mean {mr:.2f} vs {ml:.2f}  ->  {win} is rational",
            ha="center", fontsize=8.8, color=c, fontweight="bold")
fig.suptitle("The SAME two agents, the SAME worlds. Only the performance measure changed.",
             fontsize=10.5, color=P['ink'], y=1.0)
h,lb = axes[0].get_legend_handles_labels()
fig.legend(h, lb, ncol=2, fontsize=9, loc="lower center",
           bbox_to_anchor=(0.5, -0.02), frameon=False)
fig.tight_layout(rect=[0,0.07,1,1])
save(fig, "f03_rationality_measure.png")
