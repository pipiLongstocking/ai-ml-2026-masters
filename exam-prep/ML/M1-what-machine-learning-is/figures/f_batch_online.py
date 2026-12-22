exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
C = PALETTE
fig, axes = plt.subplots(1, 3, figsize=(11.4, 3.5))
specs = [("Batch", C["blue"], 12, "all 12 rows,\none update"),
         ("Mini-batch", C["green"], 4, "4 rows at a time,\nthree updates"),
         ("Online", C["purple"], 1, "one row at a time,\ntwelve updates")]
for ax, (name, col, k, note) in zip(axes, specs):
    ax.set_xlim(-0.6, 4.2); ax.set_ylim(0.05, 4.3); ax.axis("off")
    ax.text(1.8, 4.1, name, ha="center", fontsize=12.5, fontweight="bold", color=col)
    for i in range(12):
        r, c = divmod(i, 4)
        grp = i // k
        ax.add_patch(Rectangle((c * 0.9, 2.6 - r * 0.62), 0.78, 0.5,
                               fc=C["fill"] if grp % 2 == 0 else "white",
                               ec=col, lw=1.5, zorder=2))
    ax.text(1.8, 1.08, note, ha="center", va="top", fontsize=9.6, color=C["muted"])
    ax.text(1.8, 0.45, f"group size {k}", ha="center", fontsize=9.6, color=col, fontweight="bold")
fig.tight_layout(); save(fig, "batch_online.png")
