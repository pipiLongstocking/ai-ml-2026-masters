exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE

fig, ax = plt.subplots(figsize=(7.6, 3.6))
ax.set_xlim(0, 100); ax.set_ylim(0, 46); ax.axis("off")

ax.annotate("", xy=(72, 41.5), xytext=(1, 41.5),
            arrowprops=dict(arrowstyle="-|>", color=C["muted"], lw=1.2))
ax.text(36, 42.6, "time", ha="center", fontsize=7.4, color=C["muted"])

rows = [("EAGER  \u2014  trees, linear and logistic regression",
         "all the work happens once, up front", C["blue"], 28,
         [("TRAINING\nfit the model", 1, 44, C["blue"], 7.0),
          ("keep the\nmodel", 47, 10, C["muted"], 6.6),
          ("per query\nevaluate it", 59, 11, C["green"], 6.6)]),
        ("LAZY  \u2014  k-nearest neighbours",
         "no work up front; all the work happens per query", C["amber"], 9,
         [("TRAINING\nkeep the rows", 1, 12, C["muted"], 6.6),
          ("per query:  scan every row, sort by distance, vote",
           15, 55, C["amber"], 7.0)])]

for name, sub, col, y, bars in rows:
    ax.text(1, y + 10.6, name, fontsize=8.6, fontweight="bold", color=col)
    ax.text(1, y + 7.4, sub, fontsize=7.2, color=C["muted"], style="italic")
    for label, x0, w, col2, fs in bars:
        rbox(ax, x0, y, w, 5.6, label, col2, fs=fs, fc="#111a2e", bold=False)

ax.text(50, 1.6,
        "The same total work, moved to a different moment.  Lazy learning is "
        "not less work \u2014 it is deferred work.",
        ha="center", fontsize=7.8, color=C["ink"], style="italic")
save(fig, "lazy")
