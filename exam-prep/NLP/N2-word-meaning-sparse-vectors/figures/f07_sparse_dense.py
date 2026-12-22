import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_hdr.py")).read())
fig, axes = plt.subplots(1, 2, figsize=(7.8, 3.3))
rng = np.random.default_rng(3)
B, G = PALETTE["blue"], PALETTE["green"]
ax = axes[0]
v = np.zeros(50); idx = rng.choice(50, 4, replace=False); v[idx] = rng.integers(1, 9, 4)
ax.bar(range(50), v, color=[B if x > 0 else PALETTE["grid"] for x in v], width=0.82)
ax.set_ylim(0, 10); ax.set_xlabel("dimension (one per vocabulary word)")
ax.set_title("SPARSE: long, mostly zero", fontsize=10.5, color=B)
ax.text(25, 8.6, "length |V| = 20,000 to 50,000\n%d of these 50 cells are non-zero" % (v > 0).sum(),
        ha="center", fontsize=8.6, color=PALETTE["muted"], linespacing=1.4)
ax = axes[1]
d = rng.normal(0, 1, 50) * 0.9
ax.bar(range(50), d, color=[G if x >= 0 else PALETTE["amber"] for x in d], width=0.82)
ax.axhline(0, color=PALETTE["muted"], lw=0.9)
ax.set_ylim(-3, 3); ax.set_xlabel("dimension (a learned feature, not a word)")
ax.set_title("DENSE: short, nearly all non-zero", fontsize=10.5, color=G)
ax.text(25, 2.4, "length 50 to 1000\nevery cell carries information",
        ha="center", fontsize=8.6, color=PALETTE["muted"], linespacing=1.4)
fig.suptitle("The two families of word vector", fontsize=12, fontweight="bold",
             color=PALETTE["ink"], y=1.0)
save(fig, "f07_sparse_dense.png")
