exec(open("/Users/raviteja/Documents/MTech/sem-1-2/_exam-prep/NLP/N7-pos-tagging-hmm-viterbi/figures/_hdr.py").read())
fig, ax = plt.subplots(figsize=(7.2, 2.9))
ax.set_xlim(0, 10); ax.set_ylim(0, 4.3); ax.axis("off")
B,G,A,P,R,I,M = (PALETTE['blue'],PALETTE['green'],PALETTE['amber'],
                 PALETTE['purple'],PALETTE['red'],PALETTE['ink'],PALETTE['muted'])
rows = [("The  back  door",            "JJ", "adjective", B),
        ("On my  back",                "NN", "noun",      G),
        ("Win the voters  back",       "RB", "adverb",    A),
        ("Promised to  back  the bill","VB", "verb",      P)]
for i,(txt,tag,name,col) in enumerate(rows):
    y = 3.35 - i*0.80
    ax.text(0.15, y, txt, fontsize=10, color=I, va="center", family="monospace")
    rbox(ax, 5.45, y-0.235, 0.80, 0.47, tag, col, fs=9.5)
    ax.text(6.50, y, name, fontsize=9.5, color=M, va="center")
ax.text(5.0, 4.05, "one word, four parts of speech", fontsize=10.5,
        color=R, ha="center", fontweight="bold")
ax.text(5.0, 0.15, "tagging picks the tag for THIS instance, not for the word type",
        fontsize=9.5, color=M, ha="center", style="italic")
save(fig, "f01_ambiguity")
