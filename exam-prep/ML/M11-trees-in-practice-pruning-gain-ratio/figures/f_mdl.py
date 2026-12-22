exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE
import numpy as np
from itertools import product
fig, (ax, bx) = plt.subplots(1, 2, figsize=(11.6, 4.8))
rows = []
for po, ps in product([0, 1], [0, 1]):
    p = tree(po, ps, 0)
    n = nnodes(po, ps, 0)
    errs = sum(p(r) != r[3] for r in TR)
    rows.append((n, errs))
rows.append((1, sum(tree(0, 0, 1)(r) != r[3] for r in TR)))
seen, R = set(), []
for n, e in sorted(rows, key=lambda t: -t[0]):
    if n not in seen:
        seen.add(n); R.append((n, e))
# Cost the two halves from first principles rather than by taste.
#   a node: name which of the 3 attributes it tests, log2(3), plus ~1 bit of
#           structure (is this a leaf or an internal node?)
#   an error: say WHICH of the 9 training rows is wrong, log2(9), plus 1 bit
#           for the corrected label
import math
BITS_NODE = math.log2(3) + 1          # 2.585
BITS_ERR  = math.log2(9) + 1          # 4.170
ns = [r[0] for r in R]
Lm = [r[0]*BITS_NODE for r in R]
Ld = [r[1]*BITS_ERR for r in R]
Lt = [a+b for a, b in zip(Lm, Ld)]
ax.plot(ns, Lm, "o-", color=C["blue"], lw=2.2, ms=7,
        label="cost of the MODEL\n(%.2f bits a node)" % BITS_NODE)
ax.plot(ns, Ld, "s-", color=C["red"], lw=2.2, ms=7,
        label="cost of the ERRORS\n(%.2f bits each)" % BITS_ERR)
ax.plot(ns, Lt, "D-", color=C["green"], lw=2.8, ms=8,
        label="TOTAL description length")
k = int(np.argmin(Lt))
ax.plot(ns[k], Lt[k], "o", ms=16, mfc="none", mec=C["green"], mew=2.4)
ax.annotate(f"minimum at {ns[k]} nodes, {Lt[k]:.1f} bits\n— the tree pruning chose",
            (ns[k], Lt[k]), textcoords="offset points", xytext=(0, 32),
            ha="center", fontsize=8.6, color=C["green"], fontweight="bold",
            arrowprops=dict(arrowstyle="->", color=C["green"], lw=1.3))
ax.set_xlabel("nodes in the tree", fontsize=9.4)
ax.set_ylabel("description length (bits)", fontsize=9.4)
ax.invert_xaxis(); ax.grid(alpha=0.14)
ax.legend(fontsize=7.4, loc="upper center")
ax.set_ylim(0, max(Lt)*1.42)
ax.set_title("MDL: pay for the model AND for what it gets wrong",
             fontsize=10.2, color=C["ink"], pad=10)
bx.axis("off"); bx.set_xlim(0, 100); bx.set_ylim(0, 100)
bx.text(50, 94, "why the two costs must be added", ha="center",
        fontsize=10.2, color=C["ink"])
boxes = [("A tree with ONE node", "cheapest to describe — but wrong\n4 times in 9, and the errors cost more",
          C["red"], 78),
         ("A tree with EIGHT nodes", "never wrong on training,\nbut expensive to describe",
          C["blue"], 55),
         ("MDL picks the middle", "the shortest TOTAL message:\nthe tree, plus a list of its mistakes",
          C["green"], 36)]
for t, s, col, y in boxes:
    bx.add_patch(FancyBboxPatch((6, y-8), 88, 16, boxstyle="round,pad=0.5",
                                fc=col, ec=col, lw=1.6, alpha=0.13))
    bx.add_patch(FancyBboxPatch((6, y-8), 88, 16, boxstyle="round,pad=0.5",
                                fc="none", ec=col, lw=1.6))
    bx.text(50, y+3.8, t, ha="center", fontsize=9.2, color=col,
            fontweight="bold")
    bx.text(50, y-3.6, s, ha="center", fontsize=8.0, color=C["ink"])
bx.text(50, 13,
        "Occam's razor with a price list. The bits-per-node and\n"
        "bits-per-error figures are a modelling choice, and they\n"
        "decide where the minimum lands \u2014 so MDL moves the\n"
        "argument rather than ending it.",
        ha="center", fontsize=7.8, color=C["muted"], style="italic", linespacing=1.6)
fig.tight_layout()
save(fig, "mdl")
for n, e in R:
    print(f"  {n} nodes, {e} training errors -> "
          f"{n*BITS_NODE:.1f} + {e*BITS_ERR:.1f} = {n*BITS_NODE+e*BITS_ERR:.2f} bits")
