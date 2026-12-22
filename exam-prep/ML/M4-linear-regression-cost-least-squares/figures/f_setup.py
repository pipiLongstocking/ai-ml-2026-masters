exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
C = PALETTE
fig, (ax, bx) = plt.subplots(2, 1, figsize=(10.6, 5.3),
                             gridspec_kw={"height_ratios": [1.15, 1.0], "hspace": 0.38})

ax.set_xlim(0, 12.4); ax.set_ylim(0, 3.4); ax.axis("off")
rbox(ax, 0.1, 1.95, 2.9, 1.2, "Training set\n$(x_1,y_1) \\dots (x_n,y_n)$", C["blue"], 10, "none", True)
ax.text(1.55, 1.78, "size (ft$^2$) → price ($\\$$1000s)", ha="center", va="top",
        fontsize=7.6, color=C["muted"])
rbox(ax, 3.9, 2.15, 2.9, 0.82, "Learning algorithm", C["amber"], 10.2, "none", True)
rbox(ax, 7.7, 2.15, 1.9, 0.82, "$h$", C["green"], 14, "none", True)
ax.text(8.65, 1.98, "the hypothesis", ha="center", va="top", fontsize=7.6, color=C["muted"])
arrow(ax, (3.05, 2.56), (3.85, 2.56), C["muted"], 1.4)
arrow(ax, (6.85, 2.56), (7.65, 2.56), C["muted"], 1.4)
rbox(ax, 10.3, 2.68, 2.0, 0.55, "size of house", C["ink"], 8.6, "none", False)
rbox(ax, 10.3, 1.72, 2.0, 0.55, "estimated price", C["ink"], 8.6, "none", False)
arrow(ax, (11.3, 2.64), (9.75, 2.68), C["muted"], 1.1)
arrow(ax, (9.75, 2.46), (11.3, 2.30), C["muted"], 1.1)

ax.text(6.2, 1.28, "$h_\\theta(x) = \\theta_0 + \\theta_1 x$", ha="center",
        fontsize=14, color=C["ink"])
ax.text(6.2, 0.70, "$\\theta_0, \\theta_1$ are the PARAMETERS  ·  $h(\\cdot)$ is the MODEL",
        ha="center", fontsize=9.4, color=C["muted"])
ax.text(6.2, 0.22, "the whole of this unit is the deck's question: HOW TO CHOOSE THE $\\theta$'s?",
        ha="center", fontsize=9.6, color=C["red"], fontweight="bold")

bx.set_xlim(0, 12.4); bx.set_ylim(-0.25, 3.15); bx.axis("off")
rbox(bx, 0.3, 1.45, 2.3, 0.6, "Education  $x$", C["blue"], 9, "none", False)
rbox(bx, 3.6, 1.45, 2.0, 0.6, "Income  $y$", C["green"], 9, "none", False)
arrow(bx, (2.65, 1.75), (3.55, 1.75), C["muted"], 1.3)
bx.text(1.45, 2.90, "SIMPLE linear regression", ha="center", fontsize=9.6,
        color=C["blue"], fontweight="bold")
bx.text(3.1, 1.16, "$y = \\theta_0 + \\theta_1 x$", ha="center", fontsize=10.5, color=C["ink"])

L = ["Education  $x_1$", "Soft skills  $x_2$", "Experience  $x_3$", "Age  $x_4$"]
for i, t in enumerate(L):
    rbox(bx, 6.6, 2.30 - i*0.46, 2.5, 0.36, t, C["purple"], 8.2, "none", False)
    arrow(bx, (9.15, 2.48 - i*0.46), (10.35, 1.72), C["muted"], 0.9)
rbox(bx, 10.4, 1.42, 1.9, 0.6, "Income  $y$", C["green"], 9, "none", False)
bx.text(7.85, 2.92, "MULTIPLE linear regression", ha="center", fontsize=9.6,
        color=C["purple"], fontweight="bold")
bx.text(8.6, 0.20, "$y = \\theta_0 + \\theta_1 x_1 + \\theta_2 x_2 + \\theta_3 x_3 + \\theta_4 x_4$",
        ha="center", fontsize=10.5, color=C["ink"])
save(fig, "setup")
