exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
C = PALETTE
import numpy as np
fig, (ax, bx) = plt.subplots(1, 2, figsize=(11.2, 4.3))
w = np.linspace(-2.2, 2.2, 900)
alam = 0.55
ax.plot(w, w, color=C["muted"], lw=1.4, ls=":", label="no regularization")
ax.plot(w, w*(1-0.30), color=C["blue"], lw=2.3, label=r"L2:  $w(1-\alpha\lambda)$")
ax.plot(w, np.sign(w)*np.maximum(np.abs(w)-alam, 0), color=C["red"], lw=2.3,
        label=r"L1:  soft threshold")
ax.axhline(0, color=C["ink"], lw=0.9); ax.axvline(0, color=C["ink"], lw=0.9)
ax.fill_between([-alam, alam], -2.3, 2.3, color=C["red"], alpha=0.10)
ax.annotate("inside this band L1 sends\nthe weight to EXACTLY zero\nand leaves it there",
            xy=(0.0, 0.0), xytext=(0.30, -1.75), fontsize=8.0, color=C["red"],
            arrowprops=dict(arrowstyle="->", color=C["red"], lw=1.1))
ax.set_xlabel("weight before the shrink step", fontsize=9.4)
ax.set_ylabel("weight after it", fontsize=9.4)
ax.set_title("what the penalty does to one weight", fontsize=10.4, color=C["ink"], pad=8)
ax.legend(fontsize=8.2, loc="upper left"); ax.set_xlim(-2.2,2.2); ax.set_ylim(-2.3,2.3)
ax.set_aspect("equal"); ax.grid(alpha=0.14)
# right: the overshoot the deck's own update suffers
steps = np.arange(0, 7)
alam2 = 0.10
w0 = -0.03
naive, prox = [w0], [w0]
for _ in range(6):
    v = naive[-1] - alam2*np.sign(naive[-1]); naive.append(v)
    p = prox[-1];  p = np.sign(p)*max(abs(p)-alam2, 0); prox.append(p)
bx.plot(steps, naive, marker="o", color=C["red"], lw=2.0, ms=7,
        label=r"$w - \alpha\lambda\,\mathrm{sign}(w)$   (the deck's form)")
bx.plot(steps, prox, marker="s", color=C["green"], lw=2.0, ms=7,
        label="soft threshold (what libraries do)")
bx.axhline(0, color=C["ink"], lw=1.1)
bx.set_ylim(-0.062, 0.125); bx.set_xlim(-0.35, 8.6)
bx.annotate("it jumps STRAIGHT PAST zero and\noscillates: $-0.03 \\to +0.07 \\to -0.03$,\nfor ever",
            xy=(1, naive[1]), xytext=(1.5, 0.099), fontsize=8.0, color=C["red"],
            arrowprops=dict(arrowstyle="->", color=C["red"], lw=1.1))
bx.annotate("this one stops AT zero and stays", xy=(2, 0.0), xytext=(2.3, -0.050),
            fontsize=8.0, color=C["green"],
            arrowprops=dict(arrowstyle="->", color=C["green"], lw=1.1))
bx.text(6.1, naive[6], "  the deck's form", color=C["red"], fontsize=7.8, va="center")
bx.text(6.1, 0.004, "  soft threshold", color=C["green"], fontsize=7.8, va="center")
bx.set_xlabel("shrink step", fontsize=9.4); bx.set_ylabel("the weight", fontsize=9.4)
bx.set_title(r"why plain gradient descent struggles with L1    ($\alpha\lambda = 0.10$, $w_0 = -0.03$)",
             fontsize=9.6, color=C["ink"], pad=8)
bx.grid(alpha=0.14)
fig.suptitle("L2 scales the weight down; L1 subtracts a fixed amount — and that difference "
             "is the whole story", fontsize=9.8, color=C["ink"], y=0.985)
fig.tight_layout(rect=(0,0,1,0.93))
save(fig, "shrink")
print("  naive:", np.round(naive,4)); print("  prox :", np.round(prox,4))
