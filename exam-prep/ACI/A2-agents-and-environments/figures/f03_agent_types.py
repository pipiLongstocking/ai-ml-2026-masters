from _hdr import *
fig, ax = plt.subplots(figsize=(7.4,4.0))
ax.axis('off'); ax.set_xlim(0,10); ax.set_ylim(0,10)
rows = [("simple reflex",      "condition → action, on the current percept", "reacts",   PALETTE['muted']),
        ("model-based reflex", "+ internal state, transition & sensor model",     "remembers",PALETTE['blue']),
        ("goal-based",         "+ a goal; searches for a path to it",             "aims",     PALETTE['green']),
        ("utility-based",      "+ a utility function over world states",          "optimises",PALETTE['amber']),
        ("learning",           "+ critic, learning element, problem generator",    "improves", PALETTE['purple'])]
y = 8.8
for i,(name, what, verb, col) in enumerate(rows):
    rbox(ax, 0.2+i*0.22, y-0.62, 3.1-i*0.0, 1.24, name, col, fs=9.5)
    ax.text(3.55+i*0.22, y+0.08, what, fontsize=8.8, color=PALETTE['ink'], va='center')
    ax.text(3.55+i*0.22, y-0.34, verb, fontsize=9, color=col, va='center',
            weight='bold', style='italic')
    if i < len(rows)-1:
        arrow(ax,(1.30+i*0.22, y-0.64),(1.52+(i+1)*0.22, y-1.10), col, lw=2.0)
    y -= 1.74
ax.text(5.0, 0.52, "each one STRICTLY CONTAINS the one above it",
        fontsize=9.5, color=PALETTE['ink'], ha='center', weight='bold')
save(fig,"f03_agent_types.png")
