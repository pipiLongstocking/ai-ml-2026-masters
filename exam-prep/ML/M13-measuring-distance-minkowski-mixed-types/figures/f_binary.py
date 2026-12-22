exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE

fig = plt.figure(figsize=(8.3, 3.6))
gs = fig.add_gridspec(1, 2, width_ratios=[1, 1.35], wspace=0.22)

# --- left: the contingency table
ax = fig.add_subplot(gs[0, 0]); ax.axis("off")
ax.set_xlim(0, 10); ax.set_ylim(-1.1, 10)
ax.text(5, 9.5, "object $j$", ha="center", fontsize=8.6, color=C["muted"])
ax.text(0.5, 5.0, "object $i$", rotation=90, va="center",
        fontsize=8.6, color=C["muted"])
cells = [("q", 1, 1, C["green"], "both 1"), ("r", 1, 0, C["amber"], "$i$ only"),
         ("s", 0, 1, C["amber"], "$j$ only"), ("t", 0, 0, C["red"], "both 0")]
for lab, iv, jv, col, note in cells:
    x = 2.6 + (1 - jv) * 3.1
    y = 5.6 - (1 - iv) * 3.1
    rbox(ax, x, y, 2.9, 2.6, "", col, fs=1)
    ax.text(x + 1.45, y + 1.65, lab, ha="center", fontsize=15,
            fontweight="bold", color=col)
    ax.text(x + 1.45, y + 0.6, note, ha="center", fontsize=7.4, color=C["muted"])
for v, x in ((1, 4.05), (0, 7.15)):
    ax.text(x, 8.55, str(v), ha="center", fontsize=9.4, color=C["ink"])
for v, y in ((1, 6.9), (0, 3.8)):
    ax.text(1.95, y, str(v), va="center", fontsize=9.4, color=C["ink"])
ax.text(5, 1.75, "symmetric  $d=\\dfrac{r+s}{q+r+s+t}$",
        ha="center", fontsize=8.6, color=C["blue"])
ax.text(5, 0.35, "asymmetric  $d=\\dfrac{r+s}{q+r+s}$",
        ha="center", fontsize=8.6, color=C["green"])
ax.text(5, -0.55, "$t$ is thrown away", ha="center", fontsize=7.6,
        color=C["green"], style="italic")

# --- right: the worked example, both ways
bx = fig.add_subplot(gs[0, 1]); bx.axis("off")
bx.text(0.0, 1.0, "the deck's three patients, on the six asymmetric tests",
        fontsize=9.0, color=C["ink"], transform=bx.transAxes)
bx.text(0.04, 0.86, "pair", fontsize=8.0, color=C["muted"], transform=bx.transAxes)
for j, (lab, col) in enumerate([("$q,r,s,t$", C["muted"]),
                                ("asymmetric", C["green"]),
                                ("symmetric", C["blue"])]):
    bx.text(0.36 + j * 0.23, 0.86, lab, fontsize=8.2, color=col,
            ha="center", fontweight="bold", transform=bx.transAxes)
for i, (a, b) in enumerate([("Jack", "Mary"), ("Jack", "Jim"), ("Jim", "Mary")]):
    y = 0.70 - i * 0.155
    q, r, s, t = contingency(a, b)
    bx.text(0.04, y, "%s \u2013 %s" % (a, b), fontsize=8.2,
            color=C["ink"], transform=bx.transAxes)
    bx.text(0.36, y, "%d, %d, %d, %d" % (q, r, s, t), fontsize=8.0,
            color=C["muted"], ha="center", transform=bx.transAxes)
    bx.text(0.59, y, "%.4f" % dasym(a, b), fontsize=8.6, color=C["green"],
            ha="center", fontweight="bold", transform=bx.transAxes)
    bx.text(0.82, y, "%.4f" % dsym(a, b), fontsize=8.6, color=C["blue"],
            ha="center", transform=bx.transAxes)
bx.text(0.0, 0.03,
        "Treat the tests as symmetric and every distance roughly\n"
        "HALVES, because the six shared negatives then count as\n"
        "agreement. Two patients who both tested negative for\n"
        "everything are not thereby similar \u2014 which is exactly\n"
        "what asymmetry is for.",
        fontsize=8.0, color=C["ink"], transform=bx.transAxes, linespacing=1.55)
save(fig, "binary")
