from _hdr import *
fig, ax = plt.subplots(figsize=(9.6, 5.4))
ax.set_xlim(0, 10); ax.set_ylim(0, 6); ax.axis("off")
P = PALETTE
cells = [
  (0.9, 3.2, P['blue'],  "(1) THINKING HUMANLY",
   "Cognitive modelling.\nGet the machine to think\nthe way people think.\n\nTools: introspection,\npsychology experiments,\nbrain imaging.\nGPS (Newell & Simon, 1961)"),
  (5.3, 3.2, P['purple'],"(3) THINKING RATIONALLY",
   "Laws of thought.\nAristotle's syllogisms,\nthen formal logic.\n\nAll humans are mortal.\nI am human.\nTherefore I am mortal."),
  (0.9, 0.35, P['green'],"(2) ACTING HUMANLY",
   "The Turing test.\nIf an interrogator cannot\ntell machine from human,\ncall the machine intelligent.\n\nNeeds NLP, knowledge,\nreasoning, learning."),
  (5.3, 0.35, P['amber'],"(4) ACTING RATIONALLY",
   "The rational agent.\nDo whatever is expected\nto give the best outcome.\n\nTHIS COURSE.\nIncludes reflexes, which\ninvolve no thinking at all."),
]
for x, y, c, title, body in cells:
    ax.add_patch(FancyBboxPatch((x, y), 3.8, 2.5,
        boxstyle="round,pad=0.05,rounding_size=0.14",
        fc=P['fill'], ec=c, lw=2.0, zorder=2))
    ax.text(x+1.9, y+2.22, title, ha="center", va="center",
            fontsize=10.5, fontweight="bold", color=c, zorder=3)
    ax.text(x+1.9, y+1.0, body, ha="center", va="center",
            fontsize=8.0, color=P['ink'], zorder=3, linespacing=1.45)

ax.text(2.8, 5.92, "measured against HUMAN performance",
        ha="center", va="center", fontsize=9, color=P['muted'], style="italic")
ax.text(7.2, 5.92, "measured against an IDEAL: rationality",
        ha="center", va="center", fontsize=9, color=P['muted'], style="italic")
ax.annotate("", xy=(0.55, 5.72), xytext=(0.55, 0.35),
            arrowprops=dict(arrowstyle="-", color=P['grid'], lw=1.2))
ax.text(0.30, 4.45, "THOUGHT", rotation=90, ha="center", va="center",
        fontsize=9, color=P['muted'], fontweight="bold")
ax.text(0.30, 1.60, "BEHAVIOUR", rotation=90, ha="center", va="center",
        fontsize=9, color=P['muted'], fontweight="bold")
ax.plot([0.9, 9.1], [3.05, 3.05], color=P['grid'], lw=1.2)
ax.plot([5.1, 5.1], [0.35, 5.72], color=P['grid'], lw=1.2)
save(fig, "f01_four_approaches.png")
