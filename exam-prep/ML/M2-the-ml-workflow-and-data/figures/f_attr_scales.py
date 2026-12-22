exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
C = PALETTE
fig, ax = plt.subplots(figsize=(11.4, 4.8))
ax.set_xlim(0, 12.6); ax.set_ylim(0, 7.0); ax.axis("off")
S = [("NOMINAL", C["blue"], "names only", "ID numbers,\nzip codes", ["= ≠"], "no"),
     ("ORDINAL", C["green"], "names + order", "rankings 1–10,\ngrades,\n{tall, med, short}", ["= ≠", "< >"], "no"),
     ("INTERVAL", C["amber"], "+ meaningful gaps", "calendar dates,\n°C, °F", ["= ≠", "< >", "+ −"], "no"),
     ("RATIO", C["purple"], "+ a true zero", "Kelvin, length,\ncounts, elapsed\ntime", ["= ≠", "< >", "+ −", "× ÷"], "YES")]
for i, (name, col, what, ex, ops, zero) in enumerate(S):
    x = 0.3 + i*3.08
    ax.add_patch(FancyBboxPatch((x, 1.5), 2.78, 4.5,
                                boxstyle="round,pad=0.05,rounding_size=0.14",
                                fc="white", ec=col, lw=2, zorder=2))
    ax.add_patch(Rectangle((x, 5.35), 2.78, 0.65, fc=col, ec=col, zorder=3))
    ax.text(x + 1.39, 5.66, name, ha="center", va="center", fontsize=11,
            color="white", fontweight="bold", zorder=4)
    ax.text(x + 1.39, 5.02, what, ha="center", va="center", fontsize=9.4,
            color=col, style="italic", zorder=4)
    ax.text(x + 1.39, 4.1, ex, ha="center", va="center", fontsize=8.8,
            color=C["ink"], zorder=4)
    ax.text(x + 1.39, 2.78, "  ".join(ops), ha="center", va="center",
            fontsize=10.5, color=C["ink"], family="monospace", zorder=4)
    ax.text(x + 1.39, 2.32, "operations that mean something", ha="center",
            fontsize=7.6, color=C["muted"], zorder=4)
    ax.text(x + 1.39, 1.82, "true zero: " + zero, ha="center", fontsize=8.6,
            color=C["purple"] if zero == "YES" else C["muted"],
            fontweight="bold" if zero == "YES" else "normal", zorder=4)
    if i < 3:
        arrow(ax, (x + 2.82, 3.7), (x + 3.04, 3.7), C["muted"], lw=1.6)
ax.text(6.3, 6.68, "each scale adds one thing to the one before it, and unlocks one more operation",
        ha="center", fontsize=10.5, color=C["ink"], fontweight="bold")
ax.text(6.3, 0.75, "30°C is not twice as hot as 15°C — Celsius is interval, its zero is a convention.\n"
        "300 K really is twice 150 K, because Kelvin's zero is real. That is the whole difference.",
        ha="center", fontsize=9.4, color=C["red"], style="italic")
fig.tight_layout(); save(fig, "attr_scales.png")
