exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
C = PALETTE
rng = np.random.default_rng(12)
x = rng.normal(5, 1.1, 60); y = rng.normal(5, 1.1, 60)
ox, oy = 9.6, 9.1
fig, axes = plt.subplots(1, 2, figsize=(11.4, 4.3))
for k, ax in enumerate(axes):
    ax.scatter(x, y, s=28, c=C["muted"], alpha=.6, zorder=2)
    ax.scatter([ox], [oy], s=135, c=C["red"] if k == 0 else C["green"],
               marker="*", zorder=4, edgecolors="white", linewidths=.8)
    ax.set_xlim(1.5, 11); ax.set_ylim(1.5, 11)
    ax.set_xlabel("transaction amount"); ax.set_ylabel("distance from home")
axes[0].set_title("Case 1 — the outlier is noise", fontsize=12, color=C["red"])
axes[0].annotate("a typo, a broken sensor,\na row that should not exist.\nIt drags the model\ntowards nothing.",
                 xy=(ox, oy), xytext=(3.0, 8.6), fontsize=9, color=C["red"],
                 arrowprops=dict(arrowstyle="->", color=C["red"], lw=1.4))
axes[1].set_title("Case 2 — the outlier IS the answer", fontsize=12, color=C["green"])
axes[1].annotate("credit-card fraud,\nintrusion detection.\nEverything else on the\nplot is the boring part.",
                 xy=(ox, oy), xytext=(3.0, 8.6), fontsize=9, color=C["green"],
                 arrowprops=dict(arrowstyle="->", color=C["green"], lw=1.4))
fig.suptitle("The same point, the same data. Which case you are in is a question about your GOAL, not about the data.",
             fontsize=10.6, color=C["ink"], y=0.99)
fig.tight_layout(rect=(0, 0, 1, 0.93)); save(fig, "outliers.png")
