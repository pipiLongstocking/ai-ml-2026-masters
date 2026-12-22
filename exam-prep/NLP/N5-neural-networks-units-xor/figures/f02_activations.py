exec(open("/Users/raviteja/Documents/MTech/sem-1-2/_exam-prep/NLP/N5-neural-networks-units-xor/figures/_hdr.py").read())
fig, axes = plt.subplots(1, 3, figsize=(7.6, 2.5))
z = np.linspace(-6, 6, 400)
for ax, (nm, fn, col, rng) in zip(axes, [
        (r"sigmoid  $\sigma(z)$", 1/(1+np.exp(-z)), PALETTE['blue'],  "(0, 1)"),
        ("tanh(z)",                 np.tanh(z),        PALETTE['green'], "(-1, 1)"),
        ("ReLU  max(0, z)",         np.maximum(0, z),  PALETTE['amber'], "[0, inf)")]):
    ax.plot(z, fn, color=col, lw=2.4)
    ax.axhline(0, color=PALETTE['grid'], lw=0.9); ax.axvline(0, color=PALETTE['grid'], lw=0.9)
    ax.set_title(nm, fontsize=10.5, color=col, fontweight="bold", pad=7)
    ax.text(0.5, -0.30, "range " + rng, transform=ax.transAxes, ha="center",
            fontsize=9, color=PALETTE['muted'])
    ax.set_xlim(-6, 6); ax.set_ylim(-1.5, 6.3 if "ReLU" in nm else 1.5)
    ax.grid(alpha=.25)
# saturation shading on sigmoid/tanh
for ax in axes[:2]:
    ax.axvspan(3.2, 6, color=PALETTE['red'], alpha=.10)
    ax.axvspan(-6, -3.2, color=PALETTE['red'], alpha=.10)
    ax.text(4.6, 1.16, "flat", ha="center", fontsize=8, color=PALETTE['red'], fontweight="bold")
fig.tight_layout()
save(fig, "f02_activations.png")
