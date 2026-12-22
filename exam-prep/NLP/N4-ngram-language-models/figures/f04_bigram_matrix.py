import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_hdr.py")).read())
import matplotlib.pyplot as plt
import numpy as np
fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.6, 2.9))
W = ["i", "want", "to", "eat", "chinese", "food", "lunch", "spend"]
C = np.array([
    [5,  827, 0,   9,   0,  0,   0,  2],
    [2,  0,   608, 1,   6,  6,   5,  1],
    [2,  0,   4,   686, 2,  0,   6,  211],
    [0,  0,   2,   0,   16, 2,   42, 0],
    [1,  0,   0,   0,   0,  82,  1,  0],
    [15, 0,   15,  0,   1,  4,   0,  0],
    [2,  0,   0,   0,   0,  1,   0,  0],
    [1,  0,   1,   0,   0,  0,   0,  0]], float)
uni = np.array([2533, 927, 2417, 746, 158, 1093, 341, 278], float)
for ax, M, ttl, cmap in [(a1, C, "Raw bigram counts  C(w,v)", "Blues"),
                         (a2, C / uni[:, None], r"MLE  $P(v\,|\,w)=C(w,v)/C(w)$", "Greens")]:
    S = np.sqrt(M)
    im = ax.imshow(S, cmap=cmap, aspect="auto")
    hi = S.max()
    ax.set_xticks(range(8)); ax.set_yticks(range(8))
    ax.set_xticklabels(W, rotation=55, fontsize=6.2, ha="right")
    ax.set_yticklabels(W, fontsize=6.2)
    ax.set_title(ttl, fontsize=8.2, color=PALETTE['ink'], pad=5)
    for i in range(8):
        for j in range(8):
            v = M[i, j]
            txt = ("0" if v == 0 else
                   (f"{v:.0f}" if M is C else f"{v:.2f}".lstrip("0")))
            dark = S[i, j] > 0.55 * hi
            col = PALETTE['red'] if v == 0 else ("white" if dark else "#17202E")
            ax.text(j, i, txt, ha="center", va="center", fontsize=4.9,
                    color=col, fontweight="bold" if (v == 0 or dark) else "normal")
a1.set_ylabel("first word  w", fontsize=6.8, color=PALETTE['muted'])
a1.text(0.5, -0.46, "Berkeley Restaurant Project, 9222 sentences",
        transform=a1.transAxes, ha="center", fontsize=7, color=PALETTE['muted'])
a2.text(0.5, -0.46, "every red 0 makes a whole sentence impossible",
        transform=a2.transAxes, ha="center", fontsize=7, color=PALETTE['red'],
        style="italic")
save(fig, "f04_bigram_matrix.png")
