exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
C = PALETTE
fig, ax = plt.subplots(figsize=(11.4, 5.0))
ax.set_xlim(0, 12); ax.set_ylim(0, 7.2); ax.axis("off")
rbox(ax, 4.6, 6.1, 2.8, 0.8, "Machine learning", C["ink"], fs=12)
cols = [(0.4, "Supervised", C["blue"], "labelled data\n$(x, y)$ pairs",
         ["Classification\n$y$ is a category", "Regression\n$y$ is a number"]),
        (4.4, "Unsupervised", C["green"], "no labels\njust $x$",
         ["Clustering\nk-means, GMM", "Dim. reduction\nPCA, t-SNE"]),
        (8.4, "Reinforcement", C["purple"], "delayed reward\nnot an answer key",
         ["Agent acts,\nworld scores it", "Learns a policy\nover time"])]
for x0, name, col, sub, leaves in cols:
    rbox(ax, x0, 4.4, 3.2, 0.78, name, col, fs=11.5)
    arrow(ax, (6.0, 6.1), (x0 + 1.6, 5.24), C["muted"])
    ax.text(x0 + 1.6, 4.06, sub, ha="center", va="top", fontsize=9, color=C["muted"], style="italic")
    for k, leaf in enumerate(leaves):
        y = 2.5 - k * 1.25
        rbox(ax, x0 + 0.25, y, 2.7, 0.95, leaf, col, fs=9, fc=C["fill"], bold=False)
        arrow(ax, (x0 + 1.6, 4.4 if k == 0 else y + 1.25), (x0 + 1.6, y + 0.95), C["grid"], lw=1.2)
ax.text(6.0, 0.35, "Feedback is the dividing line: an answer key, no key, or a score that arrives late.",
        ha="center", fontsize=10, color=C["ink"], style="italic")
fig.tight_layout(); save(fig, "taxonomy.png")
