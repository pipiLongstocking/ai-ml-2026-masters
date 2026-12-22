from _hdr import *
import math
P = PALETTE
t = np.linspace(0, 18, 400)
q = 1 - np.exp(-t/3.0)
d = np.exp(-t/8.0)
v = q*d
tb = t[int(np.argmax(v))]; vb = v.max()

fig, ax = plt.subplots(figsize=(9.4, 4.4))
ax.plot(t, q, "--", color=P['blue'],  lw=2.0, label="quality of the answer")
ax.plot(t, d, "--", color=P['muted'], lw=2.0, label="how much it is still worth")
ax.plot(t, v, "-",  color=P['red'],   lw=2.8, label="VALUE = quality $\\times$ worth")
ax.plot([tb],[vb], "o", color=P['amber'], ms=10, zorder=5)
ax.axvline(tb, color=P['amber'], ls=":", lw=1.6)
ax.annotate(f"stop here:  t = {tb:.1f},  value {vb:.3f}",
            xy=(tb, vb), xytext=(tb+1.2, vb+0.21), fontsize=9.5,
            color=P['amber'], fontweight="bold",
            arrowprops=dict(arrowstyle="->", color=P['amber'], lw=1.6))
ax.annotate("perfect rationality aims here --\nthe answer is almost perfect,\n"
            "and almost worthless",
            xy=(16.0, v[int(16/18*399)]), xytext=(10.4, 0.70), fontsize=8.6,
            color=P['ink'],
            arrowprops=dict(arrowstyle="->", color=P['ink'], lw=1.3))
ax.set_xlabel("time spent deliberating")
ax.set_ylabel("")
ax.set_ylim(0, 1.12); ax.set_xlim(0, 18)
ax.legend(fontsize=9, ncol=3, loc="lower center",
          bbox_to_anchor=(0.5, -0.30), frameon=False)
ax.set_title("Bounded rationality: the best decision you can afford, not the best decision",
             fontsize=10.5, color=P['ink'])
fig.tight_layout(rect=[0,0.09,1,1])
save(fig, "f04_bounded.png")
