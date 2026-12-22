import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_hdr.py")).read())
fig, axes = plt.subplots(1, 2, figsize=(7.8, 3.6))
B, G, R, A = PALETTE["blue"], PALETTE["green"], PALETTE["red"], PALETTE["amber"]
ax = axes[0]
a = np.array([3.0, 1.0]); b = np.array([2.6, 1.4]); c = np.array([6.0, 2.0])
for v, col, lab in [(a, B, "apricot  (rare word)"), (c, R, "the  (frequent word)")]:
    ax.annotate("", xy=v, xytext=(0,0), arrowprops=dict(arrowstyle="-|>", color=col, lw=2.6, mutation_scale=15))
    ax.annotate(lab, v, textcoords="offset points", xytext=(6, 4), fontsize=8.6, color=col, fontweight="bold")
ax.annotate("", xy=b, xytext=(0,0), arrowprops=dict(arrowstyle="-|>", color=G, lw=2.6, mutation_scale=15))
ax.annotate("pineapple", b, textcoords="offset points", xytext=(-52, 10), fontsize=8.6, color=G, fontweight="bold")
ax.set_xlim(0, 7.6); ax.set_ylim(0, 3.2)
ax.set_xlabel("dimension 1"); ax.set_ylabel("dimension 2")
ax.set_title("The problem: longer wins", fontsize=10.5)
ax.text(3.8, 2.75, r"\cdot c = 20.0$  but  \cdot b = 9.2$", fontsize=9, color=PALETTE["ink"], ha="center")
ax.text(3.8, 2.45, "\"the\" scores higher than the actual synonym", fontsize=8, color=R, ha="center", style="italic")
ax = axes[1]
th = np.linspace(0, np.pi, 300)
ax.plot(np.degrees(th), np.cos(th), color=P if (P:=PALETTE["purple"]) else B, lw=2.6)
for d, lab, col in [(0, "identical\ndirection", G), (90, "orthogonal\n(no shared\ndimensions)", A), (180, "opposite", R)]:
    ax.plot([d], [np.cos(np.radians(d))], "o", ms=8, color=col, zorder=5)
    ax.annotate(lab, (d, np.cos(np.radians(d))), textcoords="offset points",
                xytext=(6 if d<170 else -8, 8 if d!=90 else 12),
                ha="left" if d < 170 else "right",
                fontsize=8, color=col, fontweight="bold", linespacing=1.35)
ax.axhspan(0, 1, color=G, alpha=0.06)
ax.text(135, 0.5, "raw counts are never\nnegative, so in practice\ncosine lives in [0, 1]",
        fontsize=8, color=PALETTE["muted"], ha="center", style="italic")
ax.set_xlabel("angle between the two vectors (degrees)"); ax.set_ylabel(r"$\cos\theta$")
ax.set_xticks([0, 45, 90, 135, 180]); ax.set_ylim(-1.15, 1.25)
ax.set_title("The fix: measure the angle, not the length", fontsize=10.5)
fig.suptitle("Why the dot product alone is not a similarity measure",
             fontsize=12, fontweight="bold", color=PALETTE["ink"], y=1.0)
save(fig, "f03_dotlength.png")
