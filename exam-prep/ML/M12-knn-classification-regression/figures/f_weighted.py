exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE

order = sorted(CUST, key=lambda k: cdist(k)[2])
tot = {k: cdist(k)[2] for k in order}
wt = {k: 1.0 / tot[k] ** 2 for k in order}
cls = {k: CUST[k][4] for k in order}
col = {"L1": C["green"], "L2": C["red"]}

fig, (ax, bx) = plt.subplots(1, 2, figsize=(8.3, 3.5),
                             gridspec_kw={"width_ratios": [1.5, 1]})

ypos = np.arange(len(order))[::-1]
for yy, k in zip(ypos, order):
    ax.barh(yy, tot[k], height=0.42, color=col[cls[k]], alpha=0.28,
            edgecolor=col[cls[k]], lw=1.4)
    ax.text(-0.09, yy, k, ha="right", va="center", fontsize=8.6,
            fontweight="bold", color=C["ink"])
    ax.text(tot[k] + 0.06, yy + 0.12, "d = %.3f" % tot[k], va="center",
            fontsize=7.4, color=C["ink"])
    ax.text(tot[k] + 0.06, yy - 0.19, "weight %.3f" % wt[k], va="center",
            fontsize=7.4, color=col[cls[k]], fontweight="bold")
    ax.text(0.05, yy, cls[k], va="center", fontsize=8.0,
            fontweight="bold", color="#0b1020")
ax.set_yticks([]); ax.set_xlim(0, 3.35)
ax.set_xlabel("distance from the query  \u2192", fontsize=8.2)
ax.set_title("five neighbours, all of them counted",
             fontsize=9.0, fontweight="bold", color=C["ink"])
ax.grid(True, axis="x", color=C["grid"], lw=0.5, alpha=0.5)

uw = {c: sum(1 for k in order if cls[k] == c) for c in ("L1", "L2")}
ww = {c: sum(wt[k] for k in order if cls[k] == c) for c in ("L1", "L2")}

for i, (title, vals, fmt, hi) in enumerate(
        [("one row, one vote", uw, "%d", max(uw, key=uw.get)),
         ("votes weighted by 1/d$^2$", ww, "%.3f", max(ww, key=ww.get))]):
    base = 1.0 - i * 0.52
    mx = max(vals.values())
    for j, c in enumerate(("L1", "L2")):
        x0 = 0.30 + j * 0.33
        h = 0.26 * vals[c] / mx
        bx.add_patch(plt.Rectangle((x0, base - 0.30), 0.22, h,
                                   color=col[c], alpha=0.75))
        bx.text(x0 + 0.11, base - 0.345, c, ha="center", fontsize=8.0,
                color=col[c], fontweight="bold")
        bx.text(x0 + 0.11, base - 0.30 + h + 0.02, fmt % vals[c], ha="center",
                fontsize=8.0, color=C["ink"], fontweight="bold")
    bx.text(0.03, base + 0.02, title, fontsize=8.4, fontweight="bold",
            color=C["muted"])
    bx.text(0.03, base - 0.34, "wins:", fontsize=7.6, color=C["muted"])
    bx.text(0.17, base - 0.345, hi, fontsize=9.6, fontweight="bold", color=col[hi])

bx.set_xlim(0, 1); bx.set_ylim(-0.05, 1.12); bx.axis("off")
bx.text(0.5, -0.02, "the verdict REVERSES", ha="center", fontsize=9.4,
        fontweight="bold", color=C["amber"])

fig.text(0.5, -0.16,
         "C3 sits more than twice as far away as C0, yet an unweighted vote "
         "counts it just as loudly.\nWeighting by 1/d\u00b2 drops its say to "
         "0.206 and the majority changes hands.",
         ha="center", fontsize=8.0, color=C["ink"], linespacing=1.5)
save(fig, "weighted")
