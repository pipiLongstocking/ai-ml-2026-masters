exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE

fig, (a1, a2) = plt.subplots(1, 2, figsize=(10.6, 4.1))

# ---- left: alpha as a function of epsilon ----
es = np.linspace(0.002, 0.998, 600)
a1.plot(es, [alpha_of(e) for e in es], "-", color=C["blue"], lw=2.6)
a1.axhline(0, color=C["ink"], lw=1.4)
a1.axvline(0.5, color=C["muted"], lw=1.4, ls=":")
a1.text(0.515, -2.6, "$\\varepsilon = 0.5$: $\\alpha = 0$,\na coin gets no vote",
        fontsize=9.3, color=C["muted"])
for e, a, lab, col in [(TRUE[0]["eps"], ALPHA_TRUE[0], "correct: $\\varepsilon=0.30$", C["green"]),
                       (DECK[0]["eps"], ALPHA_DECK[0], "deck: $\\varepsilon=0.03$", C["red"])]:
    a1.plot([e], [a], "o", ms=9, color=col, zorder=5)
    a1.annotate(lab + "\n$\\alpha = %.4f$" % a, xy=(e, a),
                xytext=(e + 0.17, a + (1.15 if col == C["red"] else -1.5)),
                fontsize=9.4, color=col, fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=col, lw=1.5))
a1.set_xlim(0, 1)
a1.set_ylim(-3.4, 3.4)
a1.set_xlabel("weighted error $\\varepsilon$ of the round's classifier", fontsize=10)
a1.set_ylabel("the classifier's vote $\\alpha$", fontsize=10)
a1.set_title("$\\alpha = \\frac{1}{2}\\ln\\frac{1-\\varepsilon}{\\varepsilon}$",
             fontsize=13, fontweight="bold", color=C["ink"])
a1.grid(alpha=0.25)

# ---- right: the three rounds, both conventions ----
w = 0.36
r = np.arange(3)
a2.bar(r - w / 2, ALPHA_TRUE, w, color=C["green"], label="correct AdaBoost")
a2.bar(r + w / 2, ALPHA_DECK, w, color=C["red"], alpha=0.9,
       label="the deck's arithmetic")
for i in range(3):
    a2.text(i - w / 2, ALPHA_TRUE[i] + 0.10, "%.3f" % ALPHA_TRUE[i],
            ha="center", fontsize=9, color=C["green"], fontweight="bold")
    a2.text(i + w / 2, ALPHA_DECK[i] + 0.10, "%.3f" % ALPHA_DECK[i],
            ha="center", fontsize=9, color=C["red"], fontweight="bold")
a2.set_xticks(r)
a2.set_xticklabels(["round 1\n3 missed", "round 2\n4 missed", "round 3\n3 missed"],
                   fontsize=9.4)
a2.set_ylim(0, 5.0)
a2.set_ylabel("$\\alpha$", fontsize=11)
a2.legend(fontsize=9, loc="upper left", frameon=False)
a2.set_title("the same three classifiers, four times the vote",
             fontsize=12, fontweight="bold", color=C["ink"])
a2.grid(axis="y", alpha=0.25)

fig.text(0.5, -0.135,
         "$\\alpha$ is how loudly a classifier gets to speak in the final vote. "
         "It is large when $\\varepsilon$ is small, zero at $\\varepsilon=0.5$, "
         "and negative\nabove it \u2014 a classifier that is worse than a coin "
         "is simply listened to backwards. The deck divides $\\varepsilon$ by "
         "$N$ a second\ntime, which shrinks it tenfold and inflates every "
         "$\\alpha$. The verdict happens not to change, which is why nobody "
         "notices.",
         ha="center", fontsize=9.5, color=C["muted"], linespacing=1.55)

save(fig, "alpha")
