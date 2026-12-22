import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_hdr.py")).read())
fig, ax = plt.subplots(figsize=(7.6, 4.0)); ax.axis("off")
ax.set_xlim(0, 12); ax.set_ylim(0, 8)
B, G, A, P = PALETTE["blue"], PALETTE["green"], PALETTE["amber"], PALETTE["purple"]
ax.text(3.0, 7.5, "Sentences with \"ongchoi\"", ha="center", fontsize=10, color=B, fontweight="bold")
left = ["Ongchoi is delicious sauteed with garlic.",
        "Ongchoi is superb over rice.",
        "Ongchoi leaves with salty sauces."]
for i, s in enumerate(left):
    ax.text(0.2, 6.75 - i*0.62, s, fontsize=8.8, color=PALETTE["ink"])
ax.text(9.0, 7.5, "Sentences you have seen before", ha="center", fontsize=10, color=G, fontweight="bold")
right = ["...spinach sauteed with garlic over rice...",
         "Chard stems and leaves are delicious.",
         "Collard greens and other salty leafy greens."]
for i, s in enumerate(right):
    ax.text(6.1, 6.75 - i*0.62, s, fontsize=8.8, color=PALETTE["ink"])
shared = ["delicious", "sauteed", "garlic", "over rice", "leaves", "salty"]
ax.add_patch(FancyBboxPatch((1.4, 2.5), 9.2, 1.5, boxstyle="round,pad=0.1,rounding_size=0.25",
                            fc=PALETTE["fill"], ec=A, lw=1.8))
ax.text(6.0, 3.65, "shared context words", ha="center", fontsize=9, color=A, fontweight="bold")
for i, w in enumerate(shared):
    ax.text(1.9 + i*1.55, 2.95, w, fontsize=9.2, color=A, fontweight="bold", ha="left")
arrow(ax, (3.0, 4.75), (4.6, 4.15), B, 1.8)
arrow(ax, (9.0, 4.75), (7.4, 4.15), G, 1.8)
ax.add_patch(FancyBboxPatch((2.9, 0.5), 6.2, 1.3, boxstyle="round,pad=0.1,rounding_size=0.25",
                            fc="white", ec=P, lw=2.0))
ax.text(6.0, 1.15, "ongchoi is a leafy green, like spinach or chard",
        ha="center", fontsize=11, color=P, fontweight="bold")
arrow(ax, (6.0, 2.4), (6.0, 1.9), P, 1.8)
ax.set_title("The distributional hypothesis at work: meaning inferred from company alone")
save(fig, "f08_ongchoi.png")
