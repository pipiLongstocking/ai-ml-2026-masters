exec(open("/Users/raviteja/Documents/MTech/sem-1-2/_exam-prep/NLP/N6-neural-language-models/figures/_hdr.py").read())
fig, axes = plt.subplots(1, 3, figsize=(7.6, 3.0))
B,G,A,P,M,I = (PALETTE['blue'],PALETTE['green'],PALETTE['amber'],
               PALETTE['purple'],PALETTE['muted'],PALETTE['ink'])
panels = [
  ("ZERO-shot", B, ["Classify the sentiment:", "", "“I loved it.” →"]),
  ("ONE-shot",  A, ["Classify the sentiment:", "", "“Awful film.” → negative",
                    "", "“I loved it.” →"]),
  ("FEW-shot",  G, ["Classify the sentiment:", "", "“Awful film.” → negative",
                    "“Fine, I guess.” → neutral", "“Superb!” → positive",
                    "", "“I loved it.” →"]),
]
for ax,(title,c,lines) in zip(axes, panels):
    ax.set_xlim(0,10); ax.set_ylim(0,10); ax.axis("off")
    ax.set_title(title, fontsize=11, color=c, fontweight="bold", pad=6)
    ax.add_patch(FancyBboxPatch((0.4, 1.4), 9.2, 7.3,
                 boxstyle="round,pad=0.08,rounding_size=0.2",
                 fc=PALETTE['fill'], ec=c, lw=1.7))
    y = 8.0
    for ln in lines:
        ex = ln.startswith("“") and "→" in ln and not ln.endswith("→")
        ax.text(0.85, y, ln, fontsize=7.6, color=c if ex else I,
                family="monospace", va="center")
        y -= 0.88
    n = sum(1 for l in lines if "→" in l and not l.endswith("→"))
    ax.text(5.0, 0.55, f"{n} example{'s' if n!=1 else ''} in the prompt",
            ha="center", fontsize=8.5, color=M, style="italic")
fig.suptitle("in-context learning — NO weights are updated in any of these",
             fontsize=10, color=PALETTE['red'], fontweight="bold", y=0.035)
fig.tight_layout(rect=[0,0.07,1,1]); save(fig, "f07_shots.png")
