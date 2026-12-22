exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE

fig = plt.figure(figsize=(8.3, 3.4))
gs = fig.add_gridspec(1, 2, width_ratios=[1, 1.5], wspace=0.26)

# --- left: the unit balls
ax = fig.add_subplot(gs[0, 0])
th = np.linspace(0, 2 * np.pi, 900)
for h, col, lab in [(1, C["green"], "$h=1$  Manhattan"),
                    (2, C["blue"], "$h=2$  Euclidean"),
                    (40, C["red"], r"$h\to\infty$  supremum")]:
    ct, st = np.cos(th), np.sin(th)
    r = (np.abs(ct) ** h + np.abs(st) ** h) ** (-1.0 / h)
    ax.plot(r * ct, r * st, color=col, lw=2.2, label=lab)
ax.set_aspect("equal")
ax.set_xlim(-1.45, 1.45); ax.set_ylim(-1.45, 1.45)
ax.axhline(0, color=C["grid"], lw=0.7); ax.axvline(0, color=C["grid"], lw=0.7)
ax.legend(fontsize=7.0, loc="upper center", bbox_to_anchor=(0.5, -0.07),
          frameon=False, handlelength=1.4)
ax.set_title("every point at distance 1", fontsize=9.0, color=C["ink"])
ax.set_xticks([-1, 0, 1]); ax.set_yticks([-1, 0, 1])
ax.tick_params(labelsize=7)

# --- right: the deck's four points, and the three matrices
bx = fig.add_subplot(gs[0, 1])
bx.axis("off")
pairs = [("x1", "x2"), ("x1", "x3"), ("x1", "x4"),
         ("x2", "x3"), ("x2", "x4"), ("x3", "x4")]
cols = [("$L_1$", L1, C["green"]), ("$L_2$", L2, C["blue"]),
        (r"$L_\infty$", LI, C["red"])]
bx.text(0.0, 1.03, "the deck's four points, all three norms",
        fontsize=9.0, color=C["ink"], transform=bx.transAxes)
for j, (nm, fn, col) in enumerate(cols):
    bx.text(0.30 + j * 0.235, 0.90, nm, fontsize=9.4, color=col,
            ha="center", fontweight="bold", transform=bx.transAxes)
for i, (a, b) in enumerate(pairs):
    y = 0.78 - i * 0.135
    bx.text(0.02, y, "%s \u2013 %s" % (a, b), fontsize=8.2,
            color=C["muted"], transform=bx.transAxes)
    for j, (nm, fn, col) in enumerate(cols):
        v = fn(MP[a], MP[b])
        bx.text(0.30 + j * 0.235, y, ("%.4f" % v) if j == 1 else ("%d" % v),
                fontsize=8.4, color=col, ha="center", transform=bx.transAxes)
bx.text(0.0, -0.10,
        "The magnitudes differ by up to a factor of two, but on\n"
        "this data the ORDER never changes \u2014 all three norms\n"
        "call $x_2$\u2013$x_4$ the closest pair.",
        fontsize=8.0, color=C["ink"], transform=bx.transAxes, linespacing=1.5)
save(fig, "minkowski")
