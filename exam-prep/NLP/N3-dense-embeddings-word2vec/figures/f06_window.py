import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_hdr.py")).read())
fig, ax = plt.subplots(figsize=(7.6, 3.5)); ax.axis("off")
ax.set_xlim(0, 100); ax.set_ylim(0, 46)
B, G, A, P = PALETTE["blue"], PALETTE["green"], PALETTE["amber"], PALETTE["purple"]
def panel(x0, col, title, sub, words, note):
    ax.add_patch(FancyBboxPatch((x0, 4), 42, 34, boxstyle="round,pad=0.3,rounding_size=0.8",
                                fc=PALETTE["fill"], ec=col, lw=2.0))
    ax.text(x0+21, 34.0, title, ha="center", fontsize=11, color=col, fontweight="bold")
    ax.text(x0+21, 30.4, sub, ha="center", fontsize=8.6, color=PALETTE["muted"], style="italic")
    ax.text(x0+21, 25.6, "nearest to \"Hogwarts\":", ha="center", fontsize=9, color=PALETTE["ink"])
    for i, w in enumerate(words):
        ax.text(x0+21, 21.4-i*3.5, w, ha="center", fontsize=10, color=col, fontweight="bold")
    ax.text(x0+21, 7.2, note, ha="center", fontsize=8.4, color=PALETTE["muted"],
            style="italic", linespacing=1.4)
panel(5, B, "Small window  (C = $\pm$2)", "syntactically similar, same taxonomy",
      ["Sunnydale", "Evernight", "Blandings"], "other fictional SCHOOLS\n(the same kind of thing)")
panel(53, P, "Large window  (C = $\pm$5)", "related words, same semantic field",
      ["Dumbledore", "half-blood", "Malfoy"], "the Harry Potter WORLD\n(topically related)")
ax.text(50, 42.4, "The window size decides what \"similar\" means",
        ha="center", fontsize=11.5, color=PALETTE["ink"], fontweight="bold")
ax.text(50, 1.2, "Levy and Goldberg (2014a) · windows run 1 to 10 words each side",
        ha="center", fontsize=8.4, color=PALETTE["muted"])
save(fig, "f06_window.png")
