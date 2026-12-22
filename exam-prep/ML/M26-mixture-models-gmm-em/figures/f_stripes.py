exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE
from matplotlib.colors import ListedColormap
from sklearn.mixture import GaussianMixture
from sklearn.cluster import KMeans

E, t = stripes()
km = KMeans(2, n_init=10, random_state=0).fit(E)
g3 = GaussianMixture(2, n_init=10, random_state=0, max_iter=1000, tol=1e-3).fit(E)
g8 = GaussianMixture(2, n_init=10, random_state=0, max_iter=1000, tol=1e-8).fit(E)
cm = ListedColormap([C["blue"], C["amber"]])

fig, ax = plt.subplots(1, 3, figsize=(11.4, 3.5))
for a, lab, ttl, sub in [
        (ax[0], km.labels_, "k-means",
         "accuracy %.3f" % KM_ACC),
        (ax[1], g3.predict(E), "GMM, sklearn's default tol",
         "accuracy %.3f  --  and it reports\nconverged_ = True after %d steps" % (GMM_TOL3[0], GMM_TOL3[3])),
        (ax[2], g8.predict(E), "GMM, tol = 1e-8",
         "accuracy %.3f after %d steps" % (GMM_TOL8[0], GMM_TOL8[3]))]:
    a.scatter(E[:,0], E[:,1], c=lab, cmap=cm, s=9, edgecolors="none")
    a.set_title(ttl, fontsize=10.5)
    a.set_xlabel(sub, fontsize=8.5, color=C["muted"], linespacing=1.5)
    a.set_xticks([]); a.set_yticks([])
    a.set_ylim(-2.2, 5.2)
    for sp in a.spines.values(): sp.set_color(C["grid"])

fig.text(0.5, -0.13,
         "Two flat stripes that never overlap in y. Only the third panel has found them.\n"
         "The middle one stopped on a plateau %.2f nats/point short -- and said it had converged."
         % LL_GAP,
         ha="center", fontsize=9.5, color=C["muted"], linespacing=1.5)
fig.subplots_adjust(bottom=0.30)
save(fig, "stripes")
