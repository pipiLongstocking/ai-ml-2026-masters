from _hdr import *
P = PALETTE
fig, ax = plt.subplots(figsize=(10.0, 5.0))
ax.set_xlim(0, 10); ax.set_ylim(0, 5.2); ax.axis("off")

# the agent / environment loop
ax.add_patch(FancyBboxPatch((0.5, 1.5), 2.6, 2.0,
    boxstyle="round,pad=0.05,rounding_size=0.14",
    fc=P['fill'], ec=P['blue'], lw=2.2, zorder=2))
ax.text(1.8, 3.12, "AGENT", ha="center", fontsize=11,
        fontweight="bold", color=P['blue'], zorder=3)
ax.text(1.8, 2.42, "architecture\n+\nprogram", ha="center", va="center",
        fontsize=9, color=P['ink'], zorder=3, linespacing=1.5)

ax.add_patch(FancyBboxPatch((6.9, 1.5), 2.6, 2.0,
    boxstyle="round,pad=0.05,rounding_size=0.14",
    fc=P['fill'], ec=P['green'], lw=2.2, zorder=2))
ax.text(8.2, 3.12, "ENVIRONMENT", ha="center", fontsize=11,
        fontweight="bold", color=P['green'], zorder=3)
ax.text(8.2, 2.42, "roads, traffic,\nsignals, pedestrians,\ncustomers",
        ha="center", va="center", fontsize=8.6, color=P['ink'],
        zorder=3, linespacing=1.5)

arrow(ax, (6.85, 2.95), (3.15, 2.95), P['amber'], 2.2)
ax.text(5.0, 3.18, "SENSORS   $\\rightarrow$   percepts", ha="center",
        fontsize=9.2, color=P['amber'], fontweight="bold")
ax.text(5.0, 2.86, "cameras, GPS, speedometer,\nsonar, odometer, engine sensors",
        ha="center", va="top", fontsize=7.8, color=P['muted'], linespacing=1.4)

arrow(ax, (3.15, 1.95), (6.85, 1.95), P['purple'], 2.2)
ax.text(5.0, 2.12, "ACTUATORS   $\\rightarrow$   actions", ha="center",
        fontsize=9.2, color=P['purple'], fontweight="bold")
ax.text(5.0, 1.76, "steering, accelerator, brake,\nindicator, horn, display",
        ha="center", va="top", fontsize=7.8, color=P['muted'], linespacing=1.4)

ax.add_patch(FancyBboxPatch((2.1, 4.05), 5.8, 0.85,
    boxstyle="round,pad=0.05,rounding_size=0.12",
    fc="white", ec=P['red'], lw=2.0, zorder=2))
ax.text(5.0, 4.68, "PERFORMANCE MEASURE", ha="center", fontsize=10,
        fontweight="bold", color=P['red'], zorder=3)
ax.text(5.0, 4.30, "safe, fast, legal, comfortable, profitable",
        ha="center", fontsize=8.6, color=P['ink'], zorder=3)
ax.text(5.0, 3.86, "set by the DESIGNER, from outside. The agent does not choose it.",
        ha="center", fontsize=8.0, color=P['red'], style="italic")

ax.text(5.0, 0.95, "PEAS  =  Performance measure  ·  Environment  ·  Actuators  ·  Sensors",
        ha="center", fontsize=10.5, fontweight="bold", color=P['ink'])
ax.text(5.0, 0.50, "Write these four down BEFORE designing anything. "
                   "Change any one of them and the rational agent changes.",
        ha="center", fontsize=8.6, color=P['muted'], style="italic")
save(fig, "f05_peas.png")
