import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_hdr.py")).read())
fig, axes = plt.subplots(1, 2, figsize=(7.9, 3.6))
B, G, R, A, P = PALETTE["blue"], PALETTE["green"], PALETTE["red"], PALETTE["amber"], PALETTE["purple"]
ax = axes[0]
words = ["Man\n(5391)", "Woman\n(9853)", "King\n(4914)", "Queen\n(7157)"]
n = 12
M = np.zeros((n, 4)); M[2,0]=1; M[7,1]=1; M[4,2]=1; M[9,3]=1
ax.imshow(M, cmap="Blues", aspect="auto", vmin=0, vmax=1.6)
ax.set_xticks(range(4)); ax.set_xticklabels(words, fontsize=8)
ax.set_yticks([]); ax.set_ylabel("one row per vocabulary word", fontsize=8.5)
for j in range(4):
    i = [2,7,4,9][j]
    ax.text(j, i, "1", ha="center", va="center", fontsize=10, fontweight="bold", color="white")
ax.set_title("ONE-HOT: every pair is orthogonal", fontsize=10, color=R)
for s in ax.spines.values(): s.set_visible(False)
ax.tick_params(length=0)
ax.text(1.5, n+0.9, "dot product between ANY two = 0\nthe model cannot tell king/queen\nfrom king/apple",
        ha="center", fontsize=8, color=R, linespacing=1.4)
ax = axes[1]
feats = ["Gender", "Royal", "Age", "Food"]
D = np.array([[-1.0, 1.0, -0.95, 0.97],
              [0.01, 0.02, 0.93, 0.95],
              [0.03, 0.02, 0.70, 0.69],
              [0.09, 0.01, 0.02, 0.01]])
im = ax.imshow(D, cmap="RdYlBu", aspect="auto", vmin=-1.1, vmax=1.1)
ax.set_xticks(range(4)); ax.set_xticklabels(["Man", "Woman", "King", "Queen"], fontsize=9)
ax.set_yticks(range(4)); ax.set_yticklabels(feats, fontsize=9.5, fontweight="bold")
for i in range(4):
    for j in range(4):
        ax.text(j, i, "%.2f" % D[i,j], ha="center", va="center", fontsize=9,
                fontweight="bold", color=PALETTE["ink"])
ax.set_title("DENSE: shared, graded features", fontsize=10, color=G)
for s in ax.spines.values(): s.set_visible(False)
ax.tick_params(length=0)
ax.add_patch(Rectangle((1.5, -0.5), 2, 2, fill=False, ec=G, lw=2.4))
ax.text(1.5, 4.3, "King and Queen agree on Royal and Age\nand differ only on Gender",
        ha="center", fontsize=8, color=G, linespacing=1.4)
fig.suptitle("Why dense: one-hot vectors know nothing about each other",
             fontsize=12, fontweight="bold", color=PALETTE["ink"], y=1.0)
save(fig, "f01_onehot_dense.png")
