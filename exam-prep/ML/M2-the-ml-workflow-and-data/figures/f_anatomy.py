exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
C = PALETTE
fig, ax = plt.subplots(figsize=(11.4, 4.4))
ax.set_xlim(0, 12); ax.set_ylim(0, 6.6); ax.axis("off")
cols = ["Name", "Gender", "Service\nrating", "Card\ntype", "Credit\nscore", "Income\nlevel"]
rows = [["Jack", "Male", "5", "Platinum", "7.5", "Upper"],
        ["Jill", "Female", "2", "Gold", "8.2", "Middle"],
        ["John", "Male", "9", "Gold", "7.0", "Lower"],
        ["Mary", "Male", "6", "Gold", "6.0", "Lower"]]
x0, y0, cw, rh = 2.1, 4.3, 1.52, 0.66
for j, cname in enumerate(cols):
    ax.add_patch(Rectangle((x0 + j*cw, y0), cw, 0.78, fc=C["ink"], ec="white", lw=1.2, zorder=2))
    ax.text(x0 + j*cw + cw/2, y0 + 0.39, cname, ha="center", va="center",
            fontsize=8.6, color="white", fontweight="bold", zorder=3)
for i, r in enumerate(rows):
    for j, v in enumerate(r):
        ax.add_patch(Rectangle((x0 + j*cw, y0 - (i+1)*rh), cw, rh,
                               fc=C["fill"] if i % 2 == 0 else "white",
                               ec=C["grid"], lw=1, zorder=2))
        ax.text(x0 + j*cw + cw/2, y0 - (i+1)*rh + rh/2, v, ha="center", va="center",
                fontsize=9, color=C["ink"], zorder=3)
W = len(cols)*cw
arrow(ax, (x0, y0 + 1.42), (x0 + W, y0 + 1.42), C["blue"], lw=2, style="<|-|>")
ax.text(x0 + W/2, y0 + 1.72, "ATTRIBUTES  —  one property of an object",
        ha="center", fontsize=10.5, color=C["blue"], fontweight="bold")
ax.text(x0 + W/2, y0 + 2.18, "also called: variable · field · characteristic · dimension · feature",
        ha="center", fontsize=9, color=C["muted"], style="italic")
arrow(ax, (x0 - 0.42, y0), (x0 - 0.42, y0 - 4*rh), C["green"], lw=2, style="<|-|>")
ax.text(x0 - 0.75, y0 - 2*rh, "OBJECTS", ha="center", va="center", rotation=90,
        fontsize=10.5, color=C["green"], fontweight="bold")
ax.text(x0 + W + 0.25, y0 - 2*rh,
        "also called:\nrecord · point\ncase · sample\nentity · instance",
        ha="left", va="center", fontsize=8.8, color=C["muted"], style="italic")
ax.text(x0 + W/2, 0.42, "Data is a collection of objects and their attributes. Everything else this semester is a way of reading this grid.",
        ha="center", fontsize=9.6, color=C["ink"], style="italic")
fig.tight_layout(); save(fig, "anatomy.png")
