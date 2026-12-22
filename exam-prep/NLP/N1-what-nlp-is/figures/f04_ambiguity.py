import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_hdr.py")).read())
fig, axes = plt.subplots(1, 2, figsize=(7.8, 3.5))
for ax in axes: ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 8)
B, R, G, A = PALETTE["blue"], PALETTE["red"], PALETTE["green"], PALETTE["amber"]
ax = axes[0]
ax.text(5, 7.4, "Reading 1: the act is dangerous", ha="center", fontsize=9.5, color=B, fontweight="bold")
rbox(ax, 0.6, 5.4, 8.8, 0.9, "[ Flying planes ]  can be dangerous", B, 10.5)
ax.text(5, 4.7, "\"flying\" modifies \"planes\"", ha="center", fontsize=8.6, color=PALETTE["muted"], style="italic")
rbox(ax, 1.2, 2.6, 7.6, 1.5, "Piloting aircraft is a\nrisky thing to do.\n-> the PILOT is at risk", G, 9.5)
ax.text(5, 1.5, "\"flying\" = gerund, heads a noun phrase", ha="center", fontsize=8.4, color=PALETTE["muted"])
ax = axes[1]
ax.text(5, 7.4, "Reading 2: the objects are dangerous", ha="center", fontsize=9.5, color=R, fontweight="bold")
rbox(ax, 0.6, 5.4, 8.8, 0.9, "Flying [ planes ]  can be dangerous", R, 10.5)
ax.text(5, 4.7, "\"flying\" describes planes in flight", ha="center", fontsize=8.6, color=PALETTE["muted"], style="italic")
rbox(ax, 1.2, 2.6, 7.6, 1.5, "Aircraft in the air are a\nhazard to those below.\n-> PEOPLE ON THE GROUND", A, 9.5)
ax.text(5, 1.5, "\"flying\" = participle, modifies the noun", ha="center", fontsize=8.4, color=PALETTE["muted"])
fig.suptitle("One sentence, two grammars: \"Flying planes can be dangerous\"",
             fontsize=12, fontweight="bold", color=PALETTE["ink"], y=0.99)
save(fig, "f04_ambiguity.png")
