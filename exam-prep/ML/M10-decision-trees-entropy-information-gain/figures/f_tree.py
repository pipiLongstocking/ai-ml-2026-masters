exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE
fig, ax = plt.subplots(figsize=(11.4, 5.4))
ax.set_xlim(0, 100); ax.set_ylim(0, 56); ax.axis("off")
def node(x, y, text, col, w=15, h=7.0, sub=None):
    ax.add_patch(FancyBboxPatch((x-w/2, y-h/2), w, h, boxstyle="round,pad=0.35",
                                fc="white", ec=col, lw=2.0, zorder=4))
    ax.text(x, y + (0.9 if sub else 0), text, ha="center", va="center",
            fontsize=10.2, color=col, fontweight="bold", zorder=5)
    if sub:
        ax.text(x, y - 1.9, sub, ha="center", va="center", fontsize=7.2,
                color=C["muted"], zorder=5)
def leaf(x, y, text, col, sub):
    ax.add_patch(FancyBboxPatch((x-7.5, y-3.3), 15, 6.6, boxstyle="round,pad=0.3",
                                fc=col, ec=col, lw=1.8, alpha=0.20, zorder=4))
    ax.add_patch(FancyBboxPatch((x-7.5, y-3.3), 15, 6.6, boxstyle="round,pad=0.3",
                                fc="none", ec=col, lw=1.8, zorder=5))
    ax.text(x, y+0.9, text, ha="center", va="center", fontsize=11,
            color=col, fontweight="bold", zorder=6)
    ax.text(x, y-1.9, sub, ha="center", va="center", fontsize=7.0,
            color=C["muted"], zorder=6)
def edge(x0, y0, x1, y1):
    ax.plot([x0, x1], [y0, y1], color=C["grid"], lw=1.6, zorder=2)
node(50, 49, "Outlook?", C["blue"], 17, 8.0,
     f"9 Yes / 5 No   H = {ent(T):.4f}")
Sun = [r for r in T if r[0] == "Sunny"]
Ove = [r for r in T if r[0] == "Overcast"]
Rai = [r for r in T if r[0] == "Rain"]
edge(44, 45.5, 20, 33); edge(50, 45, 50, 33); edge(56, 45.5, 80, 33)
ax.text(30, 40.5, "Sunny", fontsize=8.2, color=C["ink"])
ax.text(51.4, 40.5, "Overcast", fontsize=8.2, color=C["ink"])
ax.text(66, 40.5, "Rain", fontsize=8.2, color=C["ink"])
node(20, 29, "Humidity?", C["amber"], 17, 8.0,
     f"2 Yes / 3 No   H = {ent(Sun):.4f}")
leaf(50, 29, "YES", C["green"], f"4 Yes / 0 No   H = 0")
node(80, 29, "Wind?", C["amber"], 17, 8.0,
     f"3 Yes / 2 No   H = {ent(Rai):.4f}")
edge(15, 25, 8, 13); edge(25, 25, 32, 13)
ax.text(8.5, 19.5, "High", fontsize=8.0, color=C["ink"])
ax.text(29.5, 19.5, "Normal", fontsize=8.0, color=C["ink"])
leaf(8, 9, "NO", C["red"], "0 Yes / 3 No")
leaf(32, 9, "YES", C["green"], "2 Yes / 0 No")
edge(75, 25, 68, 13); edge(85, 25, 92, 13)
ax.text(68.5, 19.5, "Strong", fontsize=8.0, color=C["ink"])
ax.text(90, 19.5, "Weak", fontsize=8.0, color=C["ink"])
leaf(68, 9, "NO", C["red"], "0 Yes / 2 No")
leaf(92, 9, "YES", C["green"], "3 Yes / 0 No")
ax.text(50, 12.0, "every leaf is PURE\n(entropy 0)\nso ID3 stops here",
        ha="center", va="center", fontsize=8.6, color=C["green"],
        bbox=dict(boxstyle="round,pad=0.45", fc=C["fill"], ec=C["green"], lw=1.4))
ax.text(50, 2.2,
        "Temperature never appears. Its gain at the root was the smallest (0.029), and by the "
        "time ID3 reached\nthe branches where it might have helped, Humidity and Wind had "
        "already made those branches pure.",
        ha="center", fontsize=8.4, color=C["ink"], style="italic")
ax.text(50, 54.5, "the tree ID3 actually builds on the 14-row PlayTennis set",
        ha="center", fontsize=10.4, color=C["ink"])
fig.tight_layout()
save(fig, "tree")
print(f"  H(S)={ent(T):.4f} H(Sunny)={ent(Sun):.4f} H(Rain)={ent(Rai):.4f} H(Overcast)={ent(Ove):.4f}")
