exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE

r = np.random.default_rng(0); n = 4000; d = 4
mu1 = np.array([1.2,-0.8,0.5,1.0]); sd = np.array([1.,1.5,0.8,1.2])
y = r.integers(0,2,n)
X = np.where(y[:,None]==1, mu1, 0.0) + r.normal(0,1,(n,d))*sd
g = SharedVarGNB().fit(X,y); th0, th = g.theta()
form = 1.0/(1.0+np.exp(th0 + X@th))
direct = g.proba1(X)

fig, ax = plt.subplots(1, 2, figsize=(10.2, 3.9))

ax[0].scatter(direct, form, s=5, alpha=0.25, color=C["blue"], edgecolors="none")
ax[0].plot([0,1],[0,1], color=C["red"], lw=1.4, ls="--")
ax[0].set_xlabel("the Gaussian naive Bayes posterior\n\n"
                 "Every one of the %d points lies on the line.\n"
                 "Largest gap anywhere: %.1e." % (n, FORM_GAP),
                 fontsize=8.5, color=C["muted"], linespacing=1.5)
ax[0].set_ylabel(r"the logistic form  $1/(1+e^{\theta_0+\theta^\top x})$", fontsize=9.5)
ax[0].set_title("the derivation is exact", fontsize=11)
ax[0].set_xlim(-0.02,1.02); ax[0].set_ylim(-0.02,1.02)

idx = np.arange(d)
ax[1].bar(idx-0.19, -th, 0.36, color=C["blue"], label="implied by Gaussian NB")
ax[1].bar(idx+0.19, LR_B, 0.36, color=C["amber"], label="fitted by logistic regression")
ax[1].axhline(0, color=C["muted"], lw=0.9)
ax[1].set_xticks(idx); ax[1].set_xticklabels([r"$x_%d$"%(i+1) for i in idx], fontsize=10)
ax[1].set_ylabel("weight", fontsize=9.5)
ax[1].legend(fontsize=8, frameon=False)
ax[1].set_title("same form, different weights", fontsize=11)
ax[1].set_xlabel("Mean difference %.4f. Same family of\n"
                 "boundaries; each picks a different member."
                 % WEIGHT_GAP, fontsize=8.5, color=C["muted"], linespacing=1.5)

for a in ax:
    a.grid(alpha=0.22, color=C["grid"])
    for sp in a.spines.values(): sp.set_color(C["grid"])
fig.subplots_adjust(bottom=0.34, wspace=0.30)
save(fig, "form")
