import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_hdr.py")).read())
fig, ax = plt.subplots(figsize=(7.9, 4.3)); ax.axis("off")
ax.set_xlim(0, 100); ax.set_ylim(0, 56)
B, G, R, A, P = PALETTE["blue"], PALETTE["green"], PALETTE["red"], PALETTE["amber"], PALETTE["purple"]
sent = ["...lemon,", "a", "tablespoon", "of", "apricot", "jam,", "a", "pinch..."]
tgt = 4
xs, x = [], 4.0
for w in sent:
    wd = len(w) * 1.45 + 3.0
    xs.append((x, wd)); x += wd + 1.0
sc = 92.0 / (x - 4.0)
xs = [(4 + (a-4)*sc, b*sc) for a, b in xs]
lo, hi = tgt-2, tgt+2
ax.add_patch(FancyBboxPatch((xs[lo][0]-1.6, 44), xs[hi][0]+xs[hi][1]-xs[lo][0]+3.2, 6.4,
                            boxstyle="round,pad=0.1,rounding_size=0.4",
                            fc=PALETTE["fill"], ec=B, lw=1.6))
for i, (w, (x0, wd)) in enumerate(zip(sent, xs)):
    if i == tgt:
        ax.add_patch(FancyBboxPatch((x0-0.8, 44.9), wd+1.6, 4.6,
                                    boxstyle="round,pad=0.06,rounding_size=0.3",
                                    fc=A, ec=A, lw=0))
        col = "white"
    else:
        col = B if lo <= i <= hi else PALETTE["muted"]
    ax.text(x0+wd/2, 47.2, w, ha="center", va="center", fontsize=10.5,
            fontweight="bold" if lo <= i <= hi else "normal", color=col)
labs = {lo:"c1", lo+1:"c2", tgt+1:"c3", tgt+2:"c4"}
for i, t in labs.items():
    ax.text(xs[i][0]+xs[i][1]/2, 41.6, t, ha="center", fontsize=9, color=B, fontweight="bold")
ax.text(xs[tgt][0]+xs[tgt][1]/2, 41.6, "[target w]", ha="center", fontsize=9,
        color=A, fontweight="bold")
ax.text(50, 53.2, "window L = $\pm$2 words", ha="center", fontsize=10,
        color=B, fontweight="bold")
def table(x0, y0, title, rows, col, note):
    ax.add_patch(FancyBboxPatch((x0, y0-2), 40, 27,
                                boxstyle="round,pad=0.2,rounding_size=0.6",
                                fc="white", ec=col, lw=1.8))
    ax.text(x0+20, y0+22.2, title, ha="center", fontsize=10.5, color=col, fontweight="bold")
    ax.text(x0+9, y0+18.6, "w", ha="center", fontsize=9, color=PALETTE["muted"], style="italic")
    ax.text(x0+28, y0+18.6, "c", ha="center", fontsize=9, color=PALETTE["muted"], style="italic")
    for k, (a, b) in enumerate(rows):
        ax.text(x0+9, y0+15.2-k*3.3, a, ha="center", fontsize=9.5, color=PALETTE["ink"])
        ax.text(x0+28, y0+15.2-k*3.3, b, ha="center", fontsize=9.5, color=col, fontweight="bold")
    ax.text(x0+20, y0-0.4, note, ha="center", fontsize=8, color=PALETTE["muted"], style="italic")
pos = [("apricot","tablespoon"),("apricot","of"),("apricot","jam"),("apricot","a")]
neg = [("apricot","aardvark"),("apricot","my"),("apricot","where"),("apricot","coaxial")]
table(6, 8, "POSITIVE  (label +)", pos, G, "the 4 words actually in the window")
table(54, 8, "NEGATIVE  (label $-$)", neg, R, "k random \"noise\" words per positive")
arrow(ax, (26, 40.0), (26, 35.2), G, 2.0)
arrow(ax, (74, 40.0), (74, 35.2), R, 2.0)
ax.text(50, 3.6, "k = 2–5 for large corpora, k = 5–20 for small ones  (Mikolov et al., 2013)",
        ha="center", fontsize=8.6, color=PALETTE["ink"])
ax.set_title("Where the training data comes from: the corpus labels itself")
save(fig, "f02_skipgram_data.png")
