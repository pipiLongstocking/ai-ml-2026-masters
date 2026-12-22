exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
C = PALETTE
fig, ax = plt.subplots(figsize=(11.4, 4.6))
ax.set_xlim(0, 12.4); ax.set_ylim(0, 6.2); ax.axis("off")
steps = [("1. Is there a\npattern?", C["red"]), ("2. Can I solve it\nanalytically?", C["red"]),
         ("3. Do I have\ndata?", C["red"]), ("4. Gather,\nclean, look", C["blue"]),
         ("5. Choose model,\nloss, regulariser", C["blue"]), ("6. Optimise +\ntune", C["green"])]
for i, (t, col) in enumerate(steps):
    x = 0.25 + i * 2.02
    rbox(ax, x, 3.3, 1.78, 1.35, t, col, fs=9.2)
    if i:
        arrow(ax, (x - 0.21, 3.98), (x - 0.02, 3.98), C["muted"], lw=1.6)
rbox(ax, 4.3, 1.0, 3.6, 0.92, "7. Analyse the mistakes", C["purple"], fs=10.5)
arrow(ax, (11.2, 3.3), (11.2, 1.46), C["muted"])
arrow(ax, (11.2, 1.46), (7.9, 1.46), C["muted"])
arrow(ax, (4.3, 1.46), (1.14, 1.46), C["purple"])
arrow(ax, (1.14, 1.46), (1.14, 3.3), C["purple"])
ax.text(2.6, 1.05, "back to step 5, or all the way to step 3", ha="center",
        fontsize=9.3, color=C["purple"], style="italic")
ax.text(3.3, 5.5, "the three gates — answer these before writing any code", ha="center",
        fontsize=10, color=C["red"], style="italic")
fig.tight_layout(); save(fig, "workflow.png")
