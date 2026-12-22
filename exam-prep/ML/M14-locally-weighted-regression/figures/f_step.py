exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE

fig, (ax, bx) = plt.subplots(1, 2, figsize=(8.5, 3.3))

# --- left: the line before and after one step, with the kernel's reach shaded
xs = np.array([d[0] for d in DATA], float)
ys = np.array([d[1] for d in DATA], float)
s = step(GREEN)
g = np.linspace(0, 32, 2)
ax.axvspan(XQ - 3, XQ + 3, color=C["green"], alpha=0.09, zorder=0)
ax.text(XQ + 0.6, 1.0, "where the kernel\nhas any weight", ha="left",
        fontsize=7.0, color=C["green"], linespacing=1.4)
for r in table():
    on = r["k"] >= 0.01
    ax.scatter([r["x"]], [r["y"]], s=46 if on else 26,
               c=C["amber"] if on else C["muted"], zorder=4,
               edgecolors="#0b1020", linewidths=0.7)
ax.plot(g, W0 + W1 * g, color=C["red"], lw=2.0, ls=(0, (5, 3)),
        label="before: $y = 3.5 + 0.8x$", zorder=3)
ax.plot(g, s["w0"] + s["w1"] * g, color=C["green"], lw=2.2,
        label="after one step: $y = 3.43 + 0.43x$", zorder=3)
ax.axvline(XQ, color=C["blue"], lw=1.1, ls=(0, (2, 3)), zorder=2)
for yv, col, lab, off in [(W0 + W1 * XQ, C["red"], "9.1000", (12, 10)),
                          (s["pred"], C["green"], "6.4595", (12, -14))]:
    ax.scatter([XQ], [yv], s=66, c=col, zorder=6,
               edgecolors="#0b1020", linewidths=0.8)
    ax.annotate(lab, (XQ, yv), textcoords="offset points", xytext=off,
                fontsize=8.2, color=col, fontweight="bold", zorder=7)
ax.set_xlim(0, 32); ax.set_ylim(0, 12.6)
ax.set_xlabel("size", fontsize=8.4); ax.set_ylabel("price", fontsize=8.4)
ax.legend(fontsize=7.0, loc="upper center",
          bbox_to_anchor=(0.5, -0.17), frameon=False)
ax.grid(True, color=C["grid"], lw=0.5, alpha=0.5)
ax.tick_params(labelsize=7)
ax.set_title("one kernel-weighted step", fontsize=9.0, color=C["ink"])

# --- right: each row's contribution to the w1 gradient
rows = table()
idx = sorted(range(12), key=lambda i: rows[i]["k"] * rows[i]["e"] * rows[i]["x"])
terms = [rows[i]["k"] * rows[i]["e"] * rows[i]["x"] for i in idx]
labs = ["size %-2d  y=%d" % (rows[i]["x"], rows[i]["y"]) for i in idx]
cols = [C["green"] if t > 0 else C["red"] for t in terms]
y = np.arange(len(terms))
bx.barh(y, terms, color=cols, edgecolor="#0b1020", linewidth=0.6, height=0.68)
bx.set_yticks(y); bx.set_yticklabels(labs, fontsize=6.8)
bx.axvline(0, color=C["ink"], lw=1.0)
for i, t in enumerate(terms):
    if abs(t) > 0.004:
        bx.text(t + (0.08 if t > 0 else -0.08), i, "%.3f" % t, va="center",
                ha="left" if t > 0 else "right", fontsize=6.6, color=C["ink"])
bx.set_xlim(-2.5, 3.4)
bx.set_xlabel("$K \\cdot (y - \\hat{y}) \\cdot x$   \u2014  this row's pull on $w_1$",
              fontsize=8.0)
bx.grid(True, axis="x", color=C["grid"], lw=0.5, alpha=0.5)
bx.tick_params(labelsize=7)
bx.set_title("who moves the slope, and which way", fontsize=9.0, color=C["ink"])
tot = sum(terms)
bx.set_xlabel("$K \\cdot (y - \\hat{y}) \\cdot x$   —  this row's pull on "
              "$w_1$\n\nsum $= %.4f$,  so  $w_1 = 0.8 + 0.2(%.4f) = %.4f$"
              % (tot, tot, W1 + ALPHA * tot),
              fontsize=8.0, linespacing=1.5)

fig.text(0.5, -0.40,
         "Left: the global line starts at 9.1 for a size-7 product and one "
         "kernel-weighted step pulls it down to 6.4595.\nRight: only five "
         "rows have any say. The size-6 row (price 9, sitting above the line) "
         "pulls the slope up; the four\nothers sit below it and pull down. "
         "They outweigh it, so the slope falls from 0.8 to 0.43.",
         ha="center", fontsize=8.0, color=C["ink"], linespacing=1.6)
save(fig, "step")
