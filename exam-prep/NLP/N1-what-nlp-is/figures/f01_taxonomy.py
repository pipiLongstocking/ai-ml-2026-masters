import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_hdr.py")).read())
fig, ax = plt.subplots(figsize=(7.8, 4.6)); ax.axis("off")
ax.set_xlim(0, 12); ax.set_ylim(0, 7.4)
B, G, A, P, R = PALETTE["blue"], PALETTE["green"], PALETTE["amber"], PALETTE["purple"], PALETTE["red"]
rbox(ax, 4.9, 6.4, 2.2, 0.8, "Computers", PALETTE["ink"], 11)
lvl2 = [("Algorithms", 0.1), ("Databases", 2.3), ("Networking", 4.5), ("Artificial\nIntelligence", 6.7), ("Robotics", 9.0)]
for t, x in lvl2:
    c = B if "Intelligence" in t else PALETTE["muted"]
    rbox(ax, x, 4.7, 2.0, 0.95, t, c, 9.5)
    arrow(ax, (6.0, 6.35), (x + 1.0, 5.68), PALETTE["grid"], 1.2)
rbox(ax, 6.7, 3.0, 2.0, 0.85, "Natural Language\nProcessing", G, 9)
rbox(ax, 9.3, 3.0, 1.7, 0.85, "Search", PALETTE["muted"], 9.5)
arrow(ax, (7.7, 4.65), (7.7, 3.9), B, 1.5); arrow(ax, (8.3, 4.65), (10.1, 3.9), PALETTE["grid"], 1.2)
leaves = [("Information\nRetrieval", 0.2), ("Machine\nTranslation", 2.6), ("Language\nAnalysis", 5.0), ("Parsing", 7.4), ("Semantics", 9.6)]
for t, x in leaves:
    rbox(ax, x, 1.1, 2.1, 0.9, t, A, 9)
    arrow(ax, (7.7, 2.95), (x + 1.05, 2.05), G, 1.1)
ax.text(6.0, 0.25, "NLP is a branch of AI that borrows from linguistics, psycholinguistics,\ncognitive science and statistics",
        ha="center", fontsize=9, color=PALETTE["muted"], style="italic")
ax.set_title("Where NLP sits in the computer-science family tree")
save(fig, "f01_taxonomy.png")
