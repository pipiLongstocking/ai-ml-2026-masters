exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE

fig, (a1, a2) = plt.subplots(1, 2, figsize=(10.8, 4.0))

# ---- left: SSE falls with K, always ----
Ks = np.arange(1, len(ELBOW) + 1)
a1.plot(Ks, ELBOW, "-o", color=C["blue"], lw=2.4, ms=8)
for k, v in zip(Ks, ELBOW):
    # K=2 carries the elbow ring, so put its label below the point instead
    off = (26, -4) if k == 2 else (0, 13)
    ha = "left" if k == 2 else "center"
    a1.annotate("%.1f" % v, (k, v), textcoords="offset points",
                xytext=off, ha=ha, fontsize=8.6, color=C["ink"])
a1.axhline(0, color=C["muted"], lw=1.0, ls=":")
a1.annotate("at $K = N$ the SSE is 0:\nevery point its own centroid",
            xy=(6, 7.0), xytext=(3.4, 330), fontsize=8.8, color=C["red"],
            arrowprops=dict(arrowstyle="->", color=C["red"], lw=1.4))
a1.plot([2], [ELBOW[1]], "o", ms=14, mfc="none", mec=C["green"], mew=2.4)
a1.annotate("the elbow", xy=(2, ELBOW[1]), xytext=(2.75, 640),
            fontsize=9.4, color=C["green"], fontweight="bold",
            arrowprops=dict(arrowstyle="->", color=C["green"], lw=1.5))
a1.set_xlabel("K  (number of clusters)", fontsize=10)
a1.set_ylabel("best achievable SSE", fontsize=10)
a1.set_xticks(Ks)
a1.set_ylim(-45, 1000)
a1.set_title("SSE can only fall as $K$ rises",
             fontsize=11.2, fontweight="bold", color=C["ink"])
a1.grid(alpha=0.25)

# ---- right: good small K vs poor large K ----
bars = [("best\n$K=2$", ELBOW[1], C["green"]),
        ("best\n$K=3$", ELBOW[2], C["blue"]),
        ("worst\n$K=3$", WORST_K3, C["red"])]
xs = np.arange(3)
a2.bar(xs, [b[1] for b in bars], 0.56, color=[b[2] for b in bars])
for x, (_, v, _c) in zip(xs, bars):
    a2.text(x, v + 22, "%.1f" % v, ha="center", fontsize=10,
            fontweight="bold", color=C["ink"])
a2.axhline(ELBOW[1], color=C["green"], ls="--", lw=1.4)
a2.set_xticks(xs)
a2.set_xticklabels([b[0] for b in bars], fontsize=9.6)
a2.set_ylim(0, 1040)
a2.set_ylabel("SSE", fontsize=10)
a2.set_title("%.0f%% of all $K=3$ clusterings score worse\nthan the best $K=2$"
             % K3_PCT, fontsize=10.6, fontweight="bold", color=C["ink"])
a2.grid(axis="y", alpha=0.25)

fig.subplots_adjust(wspace=0.30, bottom=0.20)
fig.text(0.5, -0.115,
         "Left: on the lecture's eight candidates, the best achievable SSE at "
         "each $K$, found by checking every partition. It never rises, so SSE\n"
         "alone can never choose $K$ \u2014 it would always answer \"more\". "
         "Right: the slide's warning, made exact. The best $K=2$ clustering "
         "(233.67)\nbeats $5586$ of the $5796$ valid $K=3$ clusterings. "
         "More clusters only helps if you find a GOOD clustering with them.",
         ha="center", fontsize=9.3, color=C["muted"], linespacing=1.55)

save(fig, "elbow")
