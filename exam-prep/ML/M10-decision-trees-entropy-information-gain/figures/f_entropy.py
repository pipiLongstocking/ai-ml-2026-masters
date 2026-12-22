exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE
import numpy as np
fig, (ax, bx) = plt.subplots(1, 2, figsize=(11.4, 4.4),
                             gridspec_kw={"width_ratios": [1.25, 1]})
p = np.linspace(1e-6, 1-1e-6, 800)
Hc = -(p*np.log2(p) + (1-p)*np.log2(1-p))
ax.plot(p, Hc, color=C["blue"], lw=2.6)
ax.fill_between(p, Hc, color=C["blue"], alpha=0.10)
MARKS = [(0.5, "E(1,1) = 1.0000\nmaximum: a coin flip", C["red"], (-66, 26)),
         (9/14, "E(9,5) = 0.9403\nthe whole PlayTennis set", C["green"], (44, 34)),
         (0.75, "E(3,1) = 0.8113\nthe deck prints 0.94", C["amber"], (62, 6)),
         (1.0, "E(4,0) = 0\npure: nothing left to learn", C["purple"], (-56, 62))]
for pv, lab, col, off in MARKS:
    hv = 0.0 if pv in (0.0, 1.0) else -(pv*np.log2(pv) + (1-pv)*np.log2(1-pv))
    ax.plot(pv, hv, "o", ms=9, color=col, zorder=5)
    ax.annotate(lab, (pv, hv), textcoords="offset points", xytext=off,
                fontsize=7.8, color=col, ha="center",
                arrowprops=dict(arrowstyle="->", color=col, lw=1.1))
ax.set_xlabel("$p$ \u2014 the fraction of one class", fontsize=9.6)
ax.set_ylabel("entropy (bits)", fontsize=9.6)
ax.set_title("entropy of a two-class set", fontsize=10.6, color=C["blue"], pad=10)
ax.set_ylim(-0.06, 1.52); ax.set_xlim(-0.02, 1.02); ax.grid(alpha=0.15)
ax.text(0.30, 1.42, r"$H(S) = -\sum_c p(c)\log_2 p(c)$",
        ha="center", fontsize=11, color=C["ink"])
K = np.arange(2, 11)
bx.bar(K, np.log2(K), color=C["purple"], alpha=0.75, edgecolor=C["purple"])
for k in K:
    bx.text(k, np.log2(k)+0.06, f"{np.log2(k):.2f}", ha="center",
            fontsize=7.4, color=C["purple"])
bx.set_xlabel("number of classes $k$", fontsize=9.4)
bx.set_ylabel(r"maximum entropy, $\log_2 k$", fontsize=9.4)
bx.set_title("the deck's range: 0 to $\\log_2 k$", fontsize=10.2,
             color=C["purple"], pad=10)
bx.set_xticks(K); bx.grid(alpha=0.14, axis="y"); bx.set_ylim(0, 5.1)
bx.text(6, 4.22, "entropy is 0 when the set is PURE\nand maximal when every class\n"
                 "is equally likely", ha="center", fontsize=8.0, color=C["ink"],
        bbox=dict(boxstyle="round,pad=0.35", fc=C["fill"], ec=C["grid"], lw=1.0))
fig.suptitle("entropy measures how MIXED a set is \u2014 and the whole of ID3 is "
             "\u201cpick the split that reduces it most\u201d",
             fontsize=10.0, color=C["ink"], y=0.985)
fig.tight_layout(rect=(0, 0, 1, 0.90))
save(fig, "entropy")
print(f"  E(3,1)={H(3,1):.4f}  E(9,5)={H(9,5):.4f}  E(1,1)={H(1,1):.4f}  E(4,0)={H(4,0):.4f}")
