exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE

fig, (ax, bx) = plt.subplots(1, 2, figsize=(8.2, 3.5))
names = list(SCALE)

def panel(a, pts, q, title, xl, yl, nearest, fmt):
    for k in names:
        col = C["green"] if k == nearest else C["muted"]
        a.scatter(*pts[k], s=120, c=col, zorder=4,
                  edgecolors="#0b1020", linewidths=1.2)
        a.annotate(k, pts[k], textcoords="offset points", xytext=(9, 7),
                   fontsize=9.0, color=col, fontweight="bold")
        a.plot([q[0], pts[k][0]], [q[1], pts[k][1]],
               color=col, lw=2.0 if k == nearest else 0.9,
               ls="-" if k == nearest else (0, (3, 3)), zorder=2,
               alpha=1.0 if k == nearest else 0.6)

    a.scatter(*q, s=200, marker="*", c=C["amber"], zorder=6,
              edgecolors="#0b1020", linewidths=1.0)
    a.annotate("query", q, textcoords="offset points", xytext=(2, 13),
               fontsize=8.4, color=C["amber"], fontweight="bold", ha="center")
    ranked = sorted(names, key=lambda k: L2(pts[k], q))
    for i, k in enumerate(ranked):
        col = C["green"] if k == nearest else C["muted"]
        a.text(0.62, 0.95 - i * 0.075, "%s   %s" % (k, fmt % L2(pts[k], q)),
               transform=a.transAxes, fontsize=7.8, color=col,
               fontweight="bold" if k == nearest else "normal",
               family="monospace")
    a.text(0.62, 0.95 - len(ranked) * 0.075, "nearest: %s" % nearest,
           transform=a.transAxes, fontsize=7.8, color=C["green"],
           fontweight="bold")
    a.set_title(title, fontsize=9.4, color=C["ink"], fontweight="bold")
    a.set_xlabel(xl, fontsize=8.2); a.set_ylabel(yl, fontsize=8.2)
    a.grid(True, color=C["grid"], lw=0.5, alpha=0.5)
    a.tick_params(labelsize=7)

raw_near = min(names, key=lambda k: L2(SCALE[k], SQ))
panel(ax, SCALE, SQ, "raw units", "salary", "age", raw_near, "%.0f")
Z = {k: zs(v) for k, v in SCALE.items()}
z_near = min(names, key=lambda k: L2(Z[k], zs(SQ)))
panel(bx, Z, zs(SQ), "after z-scoring", "salary (z)", "age (z)", z_near, "%.3f")
bx.set_aspect("equal")

fig.text(0.5, -0.30,
         "Raw, salary runs in tens of thousands and age in tens, so the "
         "salary term is about a thousand times larger\nand the distance is "
         "effectively the salary gap alone. Standardising puts both on one "
         "scale \u2014 and the\nnearest neighbour changes from "
         "%s to %s. Neither answer is wrong, but the raw one was never a "
         "decision you made." % (raw_near, z_near),
         ha="center", fontsize=8.0, color=C["ink"], linespacing=1.6)
save(fig, "scale")
