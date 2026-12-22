exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE
from matplotlib.colors import ListedColormap
from sklearn.mixture import GaussianMixture
from sklearn.cluster import KMeans

D = overlap_data()
g = GaussianMixture(2, n_init=10, random_state=0).fit(D)
P = g.predict_proba(D)[:, 0]
km = KMeans(2, n_init=10, random_state=0).fit(D)

fig, ax = plt.subplots(1, 2, figsize=(10.2, 4.0))

ax[0].scatter(D[:,0], D[:,1], c=km.labels_, cmap=ListedColormap([C["blue"],C["amber"]]),
              s=16, edgecolors="none")
mid = km.cluster_centers_.mean(0)
ax[0].axvline(mid[0], color=C["red"], lw=2, ls="--")
ax[0].scatter(km.cluster_centers_[:,0], km.cluster_centers_[:,1], marker="x",
              c=C["ink"], s=90, linewidths=2.5, zorder=5)
ax[0].set_title("k-means: every point fully assigned", fontsize=11)
ax[0].set_xlabel("one straight boundary, no doubt anywhere", fontsize=9, color=C["muted"])

sc = ax[1].scatter(D[:,0], D[:,1], c=P, cmap="coolwarm_r", s=16,
                   edgecolors="none", vmin=0, vmax=1)
unsure = np.maximum(P, 1-P) < 0.9
ax[1].scatter(D[unsure,0], D[unsure,1], facecolors="none", edgecolors=C["ink"],
              s=52, linewidths=0.9)
ax[1].set_title("GMM: a responsibility for each point", fontsize=11)
ax[1].set_xlabel("ringed: top responsibility below 0.9\n%d of %d points (%.1f%%)"
                 % (SOFT_LT90, N_OVER, SOFT_PCT90), fontsize=9, color=C["muted"])
cb = fig.colorbar(sc, ax=ax[1], fraction=0.046, pad=0.03)
cb.set_label(r"$\gamma(z_{n1})$", fontsize=10)

for a in ax:
    a.set_yticks([]); a.set_xticks([])
    for sp in a.spines.values(): sp.set_color(C["grid"])

fig.text(0.5, -0.07,
         "Two overlapping clusters. Hard assignment throws away the one thing you most want\n"
         "to know about a borderline point: that it IS borderline.",
         ha="center", fontsize=9.5, color=C["muted"], linespacing=1.5)
fig.subplots_adjust(bottom=0.24)
save(fig, "soft")
