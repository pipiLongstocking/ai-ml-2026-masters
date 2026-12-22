exec(open("/Users/raviteja/Documents/MTech/sem-1-2/_exam-prep/NLP/N5-neural-networks-units-xor/figures/_hdr.py").read())
fig, ax = plt.subplots(figsize=(7.0, 2.9))
z = np.linspace(0, 10, 400)
s = 1/(1+np.exp(-z))
ax.plot(z, s*(1-s), color=PALETTE['blue'], lw=2.3, label="sigmoid")
ax.plot(z, 1-np.tanh(z)**2, color=PALETTE['green'], lw=2.3, label="tanh")
ax.plot(z, np.ones_like(z), color=PALETTE['amber'], lw=2.6, label="ReLU")
ax.set_xlabel("z"); ax.set_ylabel("derivative of the activation")
ax.set_ylim(-0.05, 1.12); ax.set_xlim(0, 10)
ax.legend(frameon=False, fontsize=9.5, loc="center right")
ax.grid(alpha=.3)
ax.annotate("at z = 10 the sigmoid gradient\nis 0.000045 — learning stops",
            xy=(10, 0.0), xytext=(6.1, 0.42), fontsize=9, color=PALETTE['red'],
            ha="center", arrowprops=dict(arrowstyle="-|>", color=PALETTE['red'], lw=1.5,
            connectionstyle="arc3,rad=-0.25"))
ax.annotate("ReLU stays at 1", xy=(8.4, 1.0), xytext=(6.4, 0.82), fontsize=9,
            color=PALETTE['amber'], ha="center", fontweight="bold",
            arrowprops=dict(arrowstyle="-|>", color=PALETTE['amber'], lw=1.4))
fig.tight_layout(); save(fig, "f03_vanishing.png")
