exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE
import numpy as np
fig, axes = plt.subplots(1, 2, figsize=(11.2, 4.3),
                         gridspec_kw={"width_ratios":[1.15, 1]})
# -- left: the eigenvalue test ------------------------------------------
ax = axes[0]
names = [n for n, _ in CANDIDATES]
eigs = [min_eig(f) for _, f in CANDIDATES]
cols = [C["green"] if e > -1e-9 else C["red"] for e in eigs]
yp = np.arange(len(names))[::-1]
ax.barh(yp, eigs, color=cols, height=0.56)
ax.axvline(0, color=C["ink"], lw=1.6)
ax.set_yticks(yp); ax.set_yticklabels(names, fontsize=9.5)
ax.set_xlabel("smallest eigenvalue of the Gram matrix", fontsize=10)
for y, e in zip(yp, eigs):
    ax.text(e + (0.12 if e >= 0 else -0.12), y, "%.3f" % e,
            va="center", ha="left" if e >= 0 else "right",
            fontsize=9.3, fontweight="bold",
            color=C["green"] if e > -1e-9 else C["red"])
ax.set_xlim(-3.3, 1.5)
ax.set_title("a valid kernel never goes left of zero",
             fontsize=11.5, fontweight="bold")
# -- right: why -----------------------------------------------------------
ax = axes[1]; ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 10)
rbox(ax, 0.4, 7.6, 9.2, 1.5,
     "$K$ is continuous, symmetric,\nand positive semi-definite",
     C["green"], fs=10.5)
arrow(ax, (5.0, 7.5), (5.0, 6.5), C["green"])
rbox(ax, 0.4, 4.9, 9.2, 1.5,
     "some feature map $\\varphi$ exists with\n$K(x,z)=\\varphi(x)^{\\!\\top}\\!\\varphi(z)$",
     C["blue"], fs=10.5)
arrow(ax, (5.0, 4.8), (5.0, 4.7), C["blue"])
rbox(ax, 0.4, 3.1, 9.2, 1.5,
     "the dual is concave \u2014 one global\noptimum, as in the last unit",
     C["amber"], fs=10.5)
ax.text(0.4, 1.55, "Fail the test and all three lines fall. No $\\varphi$ can exist,\n"
                  "because an inner-product matrix never has a negative\n"
                  "eigenvalue, and the convexity guarantee is gone.",
        color=C["red"], fontsize=9.4, linespacing=1.5)
ax.set_title("what the test actually buys", fontsize=11.5, fontweight="bold")
fig.text(0.5, -0.15,
  "Mercer's conditions are not bureaucracy. They are exactly the conditions under which your\n"
  "similarity function is secretly an inner product in some space \u2014 and that is the only reason\n"
  "the SVM machinery applies to it at all. Two plausible-looking functions fail here.",
  ha="center", fontsize=9.6, color=C["muted"], linespacing=1.6)
save(fig, "mercer")
