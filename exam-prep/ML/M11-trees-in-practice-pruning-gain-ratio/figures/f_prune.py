exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE
from itertools import product
import numpy as np
fig, (ax, bx) = plt.subplots(1, 2, figsize=(12.2, 5.4),
                             gridspec_kw={"width_ratios": [1.5, 1]})
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")
def box(x, y, t, col, w=16, h=7.4, sub=None, alpha=1.0, fill="white"):
    ax.add_patch(FancyBboxPatch((x-w/2, y-h/2), w, h, boxstyle="round,pad=0.3",
                                fc=fill, ec=col, lw=1.7, zorder=4, alpha=alpha))
    ax.text(x, y + (1.1 if sub else 0), t, ha="center", va="center",
            fontsize=8.6, color=col, fontweight="bold", zorder=5, alpha=alpha)
    if sub:
        ax.text(x, y - 2.1, sub, ha="center", va="center", fontsize=6.3,
                color=C["muted"], zorder=5, alpha=alpha)
def ln(x0, y0, x1, y1, dead=False):
    ax.plot([x0, x1], [y0, y1], color=C["red"] if dead else C["grid"],
            lw=1.3, ls=(0, (2, 2)) if dead else "-", zorder=2,
            alpha=0.55 if dead else 1.0)
ax.text(50, 97, "the 8-node tree ID3 grows", ha="center", fontsize=10.0,
        color=C["ink"])
box(50, 88, "Shape?", C["blue"], 17, 8, "9 rows")
for x, lab in [(14, "Round"), (50, "Square"), (86, "Oval")]:
    ln(50, 84, x, 75)
    ax.text((50+x)/2 + (2.5 if x > 50 else -2.5), 80.5, lab, fontsize=6.8,
            color=C["ink"])
box(14, 71, "REJECT", C["red"], 17, 7.4, "2 rows", fill="#fdeaec")
box(50, 71, "Size?", C["amber"], 17, 8, "4 rows")
box(86, 71, "Colour?", C["amber"], 17, 8, "3 rows")
for px, kids in [(50, [("Big", "ALLOW", 31), ("Small", "REJECT", 49)]),
                 (86, [("Brown", "ALLOW", 68), ("Green", "REJECT", 90)])]:
    for lab, out, kx in kids:
        ln(px, 67, kx, 59, dead=True)
        ax.text((px+kx)/2, 63.8, lab, fontsize=5.8, color=C["red"],
                alpha=0.7, ha="center")
        col = C["green"] if out == "ALLOW" else C["red"]
        box(kx, 55, out, col, 16, 6.6, alpha=0.40, fill="white")
ax.add_patch(FancyBboxPatch((4, 44.5), 92, 6.4, boxstyle="round,pad=0.3",
                            fc=C["red"], ec=C["red"], lw=1.3, alpha=0.12,
                            zorder=1))
ax.text(50, 47.7, "PRUNING REMOVES ALL OF THIS \u2014 two nodes and four leaves",
        ha="center", va="center", fontsize=8.0, color=C["red"], zorder=6)
ax.text(50, 37, "the 4-node tree that is left", ha="center", fontsize=10.0,
        color=C["green"])
box(50, 27, "Shape?", C["blue"], 17, 8, "9 rows")
for x, lab, out in [(14, "Round", "REJECT"), (50, "Square", "ALLOW"),
                    (86, "Oval", "REJECT")]:
    ln(50, 23, x, 14)
    ax.text((50+x)/2 + (2.5 if x > 50 else -2.5), 19.5, lab, fontsize=6.8,
            color=C["ink"])
    col = C["green"] if out == "ALLOW" else C["red"]
    box(x, 10, out, col, 17, 7.4,
        fill="#eafaf0" if out == "ALLOW" else "#fdeaec")
ax.text(50, 2.2, "half the size. The same validation accuracy. Every time.",
        ha="center", fontsize=8.4, color=C["green"], style="italic")
rows, seen = [], set()
for po, ps in product([0, 1], [0, 1]):
    p = tree(po, ps, 0)
    n = nnodes(po, ps, 0)
    if n in seen:
        continue
    seen.add(n)
    rows.append((n, acc(p, TR), acc(p, VA)))
rows.append((1, acc(tree(0, 0, 1), TR), acc(tree(0, 0, 1), VA)))
rows.sort(key=lambda r: -r[0])
ns = [r[0] for r in rows]
bx.plot(ns, [r[1] for r in rows], "o-", color=C["blue"], lw=2.2, ms=8,
        label="training accuracy")
bx.plot(ns, [r[2] for r in rows], "s-", color=C["green"], lw=2.6, ms=8,
        label="validation accuracy")
for n, tr, va in rows:
    bx.annotate(f"{tr:.3f}", (n, tr), textcoords="offset points",
                xytext=(0, 10), ha="center", fontsize=7.6, color=C["blue"])
bx.axhline(0.5, color=C["green"], lw=0.9, ls=":", alpha=0.5)
bx.annotate("0.500, flat from 8 nodes\nall the way down to 4", (6, 0.5),
            textcoords="offset points", xytext=(-4, -40), ha="center",
            fontsize=8.0, color=C["green"],
            arrowprops=dict(arrowstyle="->", color=C["green"], lw=1.2))
bx.annotate("collapse the ROOT\nand it drops to 0.250", (1, 0.25),
            textcoords="offset points", xytext=(-4, 34), ha="center",
            fontsize=8.0, color=C["red"],
            arrowprops=dict(arrowstyle="->", color=C["red"], lw=1.2))
bx.set_xlabel("nodes in the tree", fontsize=9.4)
bx.set_ylabel("accuracy", fontsize=9.4)
bx.set_ylim(0.10, 1.15); bx.set_xlim(8.8, 0.2); bx.grid(alpha=0.14)
bx.legend(fontsize=8.0, loc="center left")
bx.set_title("training accuracy pays for every extra node.\nvalidation accuracy does not.",
             fontsize=9.8, color=C["ink"], pad=8)
fig.tight_layout()
save(fig, "prune")
for n, tr, va in rows:
    print(f"  {n} nodes   train {tr:.4f}   val {va:.4f}")
