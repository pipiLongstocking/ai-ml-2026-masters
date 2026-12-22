import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_hdr.py")).read())
fig, ax = plt.subplots(figsize=(7.8, 3.3)); ax.axis("off")
ax.set_xlim(0, 100); ax.set_ylim(0, 10)
sent = ["...", "and", "6", "cups", "of", "sugar", ",", "a", "pinch", "of", "apricot",
        "jam", ",", "a", "pinch", "of", "salt", ",", "..."]
target = 10
B, G, A, M = PALETTE["blue"], PALETTE["green"], PALETTE["amber"], PALETTE["muted"]
xs = []
x = 2.0
for w in sent:
    wd = max(3.0, len(w) * 1.15 + 1.6)
    xs.append((x, wd)); x += wd + 0.5
scale = 96.0 / (x - 1.5)
xs = [(2 + (a - 2) * scale, b * scale) for a, b in xs]
lo, hi = target - 4, target + 4
ax.add_patch(FancyBboxPatch((xs[lo][0]-1.2, 4.0), xs[hi][0]+xs[hi][1]-xs[lo][0]+2.4, 2.4,
                            boxstyle="round,pad=0.1,rounding_size=0.3",
                            fc=PALETTE["fill"], ec=B, lw=1.6, zorder=1))
for i, (w, (x0, wd)) in enumerate(zip(sent, xs)):
    if i == target:
        ax.add_patch(FancyBboxPatch((x0-0.5, 4.4), wd+1.0, 1.6,
                                    boxstyle="round,pad=0.06,rounding_size=0.2",
                                    fc=A, ec=A, lw=0, zorder=2))
        col = "white"
    elif lo <= i <= hi:
        col = B
    else:
        col = M
    ax.text(x0+wd/2, 5.2, w, ha="center", va="center", fontsize=10.5,
            fontweight="bold" if lo <= i <= hi else "normal", color=col, zorder=3)
ax.annotate("", xy=(xs[target][0]+xs[target][1]/2, 4.2), xytext=(xs[target][0]+xs[target][1]/2, 2.6),
            arrowprops=dict(arrowstyle="-|>", color=A, lw=2))
ax.text(xs[target][0]+xs[target][1]/2, 2.1, "target word", ha="center", fontsize=9.5,
        color=A, fontweight="bold")
ax.text((xs[lo][0]+xs[hi][0])/2, 7.4, "context window: 4 words left, 4 words right",
        ha="center", fontsize=9.5, color=B, fontweight="bold")
ax.text(50, 0.8, "every word inside the window gets +1 in the \"apricot\" row of the word-word matrix",
        ha="center", fontsize=8.6, color=PALETTE["muted"], style="italic")
ax.set_title("How a cell of the word-word matrix is filled")
save(fig, "f06_window.png")
