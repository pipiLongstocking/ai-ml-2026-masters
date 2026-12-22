exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
C = PALETTE
import numpy as np
fig, axes = plt.subplots(2, 3, figsize=(11.0, 5.0),
                         gridspec_kw={"height_ratios": [1.25, 1.0], "hspace": 0.46})
x = np.linspace(-3.4, 3.4, 400)
Jf = lambda t: 0.5*t**2 + 0.4
RUNS = [(0.04, "too SMALL", C["amber"], "it will get there — eventually.\n40 steps and still moving."),
        (0.55, "about RIGHT", C["green"], "steady, decreasing steps.\narrives and stops."),
        (2.10, "too LARGE", C["red"], "each step overshoots by MORE than\nthe last. the cost grows without\nbound \u2014 the run is lost.")]
for k, (a, lab, col, note) in enumerate(RUNS):
    ax = axes[0][k]; bx = axes[1][k]
    ax.plot(x, Jf(x), color=C["ink"], lw=1.8)
    t = 3.0; path = [t]
    for _ in range(40):
        t = t - a*t
        if abs(t) > 1e6: break
        path.append(t)
    path = np.array(path)
    ax.plot(path, Jf(path), "o-", ms=4.2, lw=1.1, color=col, alpha=0.85, zorder=5)
    ax.plot([0], [0.4], "*", ms=14, color=C["blue"], zorder=6)
    ax.set_title(f"$\\alpha$ = {a}   —   {lab}", fontsize=9.4, color=col, pad=6)
    ax.set_xlim(-3.6, 3.6); ax.set_ylim(0, 6.6)
    ax.set_xticks([]); ax.set_yticks([])
    ax.set_xlabel("$\\theta$", fontsize=9)
    bx.plot(range(len(path)), Jf(path), color=col, lw=1.8)
    bx.set_xlabel("iteration", fontsize=8.6)
    if k == 0: bx.set_ylabel("$J$", fontsize=9.2)
    bx.set_title(note, fontsize=7.8, color=C["muted"], pad=5)
    if a > 1: bx.set_yscale("log")
    bx.tick_params(labelsize=7.2)
fig.suptitle("the same bowl, the same start, three learning rates — "
             "$\\alpha$ is the one hyperparameter gradient descent cannot do without",
             fontsize=9.4, color=C["muted"], y=1.0)
fig.tight_layout(rect=(0, 0, 1, 0.94))
save(fig, "lr")
