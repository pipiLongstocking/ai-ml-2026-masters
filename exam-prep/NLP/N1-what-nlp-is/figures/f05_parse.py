import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_hdr.py")).read())
fig, axes = plt.subplots(1, 2, figsize=(7.8, 4.2))
B, G, A, R = PALETTE["blue"], PALETTE["green"], PALETTE["amber"], PALETTE["red"]
def node(ax, x, y, t, c, fs=10):
    ax.text(x, y, t, ha="center", va="center", fontsize=fs, fontweight="bold", color=c,
            bbox=dict(boxstyle="round,pad=0.28", fc="white", ec=c, lw=1.5), zorder=3)
def edge(ax, p0, p1):
    ax.plot([p0[0], p1[0]], [p0[1], p1[1]], color=PALETTE["grid"], lw=1.5, zorder=1)
for ax in axes: ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 10)
# Parse A : [NP Rice flies] [VP like sand]
ax = axes[0]
ax.set_title("Parse A: rice-flies behave like sand", fontsize=9.5, color=B, pad=6)
node(ax, 5, 9, "S", B); node(ax, 2.6, 7, "NP", B); node(ax, 7.4, 7, "VP", B)
node(ax, 1.3, 5, "N", G); node(ax, 3.9, 5, "N", G); node(ax, 6.1, 5, "V", G); node(ax, 8.7, 5, "NP", G)
node(ax, 8.7, 3, "N", A)
node(ax, 1.3, 1.2, "Rice", A); node(ax, 3.9, 1.2, "flies", A); node(ax, 6.1, 1.2, "like", A); node(ax, 8.7, 1.2, "sand", A)
for a, b in [((5,8.6),(2.6,7.4)), ((5,8.6),(7.4,7.4)), ((2.6,6.6),(1.3,5.4)), ((2.6,6.6),(3.9,5.4)),
             ((7.4,6.6),(6.1,5.4)), ((7.4,6.6),(8.7,5.4)), ((8.7,4.6),(8.7,3.4)),
             ((1.3,4.6),(1.3,1.6)), ((3.9,4.6),(3.9,1.6)), ((6.1,4.6),(6.1,1.6)), ((8.7,2.6),(8.7,1.6))]:
    edge(ax, a, b)
ax.text(5, 0.2, "NP $\\to$ N N   (a compound noun)", ha="center", fontsize=8.5, color=PALETTE["muted"])
# Parse B : [NP Rice] [VP flies [PP like sand]]
ax = axes[1]
ax.set_title("Parse B: rice flies in the manner of sand", fontsize=9.5, color=R, pad=6)
node(ax, 5, 9, "S", R); node(ax, 1.4, 7, "NP", R); node(ax, 6.4, 7, "VP", R)
node(ax, 1.4, 5, "N", G); node(ax, 4.3, 5, "V", G); node(ax, 8.0, 5, "PP", G)
node(ax, 6.7, 3, "P", A); node(ax, 9.2, 3, "NP", A)
for x, w in [(1.4, "Rice"), (4.3, "flies"), (6.7, "like"), (9.2, "sand")]:
    node(ax, x, 1.2, w, A)
for a, b in [((5,8.6),(1.4,7.4)), ((5,8.6),(6.4,7.4)), ((1.4,6.6),(1.4,5.4)), ((6.4,6.6),(4.3,5.4)),
             ((6.4,6.6),(8.0,5.4)), ((8.0,4.6),(6.7,3.4)), ((8.0,4.6),(9.2,3.4)), ((9.2,2.6),(9.2,1.6)),
             ((1.4,4.6),(1.4,1.6)), ((4.3,4.6),(4.3,1.6)), ((6.7,2.6),(6.7,1.6))]:
    edge(ax, a, b)
ax.text(5, 0.2, "VP $\\to$ V PP   (\"like\" is a preposition)", ha="center", fontsize=8.5, color=PALETTE["muted"])
fig.suptitle("Two legal trees for \"Rice flies like sand\"",
             fontsize=12, fontweight="bold", color=PALETTE["ink"], y=1.0)
save(fig, "f05_parse.png")
