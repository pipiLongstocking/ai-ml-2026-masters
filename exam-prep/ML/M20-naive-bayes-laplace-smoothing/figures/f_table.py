exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE
import numpy as np
fig, ax = plt.subplots(figsize=(10.6, 4.3))
ax.axis("off")
cols = ATTR + ["EnjoySport?"]
nC, nR = len(cols), len(ROWS) + 1
cw, rh = 1.0 / nC, 0.085
y0 = 0.90
# header
for j, c in enumerate(cols):
    ax.add_patch(plt.Rectangle((j * cw, y0), cw, rh,
                 facecolor=C["ink"], edgecolor="white", lw=1.4))
    ax.text(j * cw + cw / 2, y0 + rh / 2, c, ha="center", va="center",
            fontsize=9.6, fontweight="bold", color="white")
# data rows
for i, r in enumerate(ROWS):
    y = y0 - (i + 1) * rh
    tint = C["green"] if r[5] == "Yes" else C["red"]
    for j in range(nC):
        ax.add_patch(plt.Rectangle((j * cw, y), cw, rh,
                     facecolor=tint, alpha=0.13, edgecolor="white", lw=1.2))
        bold = (j == nC - 1)
        ax.text(j * cw + cw / 2, y + rh / 2, r[j], ha="center", va="center",
                fontsize=9.3, color=tint if bold else C["ink"],
                fontweight="bold" if bold else "normal")
    ax.text(-0.022, y + rh / 2, "%d" % (i + 1), ha="right", va="center",
            fontsize=8.6, color=C["muted"])
# query row
y = y0 - (nR) * rh - 0.028
for j in range(nC):
    val = QUERY[j] if j < len(QUERY) else "?"
    ax.add_patch(plt.Rectangle((j * cw, y), cw, rh,
                 facecolor=C["amber"], alpha=0.22,
                 edgecolor=C["amber"], lw=1.8))
    ax.text(j * cw + cw / 2, y + rh / 2, val, ha="center", va="center",
            fontsize=9.6, fontweight="bold",
            color=C["amber"] if j == nC - 1 else C["ink"])
ax.text(-0.022, y + rh / 2, "query", ha="right", va="center",
        fontsize=8.6, fontweight="bold", color=C["amber"])
ax.set_xlim(-0.09, 1.01); ax.set_ylim(y - 0.10, y0 + rh + 0.015)
ax.text(0.5, y - 0.055,
  "Seven labelled days and one new day to classify. Three rows say Yes and four say No, so the prior is\n"
  "$P($Yes$)=3/7$ and $P($No$)=4/7$. Look at the Sky column of the three Yes rows: every one of them is\n"
  "Sunny. Not one Yes day was Rainy -- and the query day is Rainy. That single gap drives everything below.",
  ha="center", va="top", fontsize=9.3, color=C["muted"], linespacing=1.6)
save(fig, "table")
