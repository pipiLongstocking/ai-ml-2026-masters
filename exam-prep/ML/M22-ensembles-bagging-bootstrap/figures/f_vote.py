exec(open(__file__.rsplit("/",1)[0] + "/_hdr.py").read())
exec(open(__file__.rsplit("/",1)[0] + "/_d.py").read())
C = PALETTE

fig, (a1, a2) = plt.subplots(2, 1, figsize=(9.4, 6.4),
                             gridspec_kw={"height_ratios": [2.5, 1]})

# ---- panel 1: every member's vote, as a grid ----
for i, row in enumerate(ROWS):
    for j, v in enumerate(row):
        col = C["green"] if v == 1 else C["red"]
        ok = (v == Y[j])
        a1.add_patch(plt.Rectangle((j - 0.42, 9 - i - 0.42), 0.84, 0.84,
                     facecolor=col, alpha=0.85 if ok else 0.32,
                     edgecolor=C["ink"] if ok else C["muted"],
                     lw=1.1 if ok else 0.8))
        a1.text(j, 9 - i, "+" if v == 1 else "\u2212", ha="center", va="center",
                fontsize=10, color="white", fontweight="bold")
for i in DEGENERATE:
    a1.text(-1.25, 9 - i, "round %d" % (i + 1), ha="right", va="center",
            fontsize=9.5, color=C["amber"], fontweight="bold")
    a1.add_patch(plt.Rectangle((-0.5, 9 - i - 0.5), 10, 1.0, fill=False,
                 edgecolor=C["amber"], lw=2.0, ls="--"))
for i in range(10):
    if i not in DEGENERATE:
        a1.text(-1.25, 9 - i, "round %d" % (i + 1), ha="right", va="center",
                fontsize=9.5, color=C["muted"])
a1.set_xlim(-3.4, 10.0)
a1.set_ylim(-1.9, 9.8)
a1.set_xticks([])
a1.set_yticks([])
a1.set_xlabel("")
a1.set_title("ten bagged stumps, one row each \u2014 solid where the member is right",
             fontsize=12, fontweight="bold", color=C["ink"])
for s in ("top", "right", "left"):
    a1.spines[s].set_visible(False)
a1.text(4.5, -1.45, "the two dashed rounds predict ONE class everywhere "
                    "and score only 6/10 on their own",
        ha="center", fontsize=9.3, color=C["amber"])

# ---- panel 2: the vote totals, with and without the degenerate pair ----
useful = [i for i in range(10) if i not in DEGENERATE]
s_all, p_all = vote()
s_8, p_8 = vote(useful)
w = 0.38
idx = np.arange(10)
a2.bar(idx - w / 2, s_all, w, color=[C["green"] if v > 0 else C["red"] for v in s_all],
       label="all 10 members  \u2192 10/10 correct")
a2.bar(idx + w / 2, s_8, w, color=C["muted"], alpha=0.75,
       label="the 8 \u201cuseful\u201d ones \u2192 six 4\u20134 ties")
a2.axhline(0, color=C["ink"], lw=1.4)
for j, v in enumerate(s_8):
    if v == 0:
        a2.plot([j + w / 2 - w / 2, j + w / 2 + w / 2], [0, 0],
                "-", color=C["amber"], lw=3.0, solid_capstyle="butt")
        a2.text(j + w / 2, 1.5, "tie", ha="center", fontsize=8.6,
                color=C["amber"], fontweight="bold")
a2.set_xticks(idx)
a2.set_xticklabels(["%.1f" % x for x in X], fontsize=9)
a2.set_ylim(-9.6, 5.4)
a2.set_ylabel("vote total", fontsize=10)
a2.legend(fontsize=9, loc="lower left", frameon=False)
a2.set_title("drop the two weakest members and four correct answers become ties",
             fontsize=11.5, fontweight="bold", color=C["ink"])
a2.grid(axis="y", alpha=0.25)

fig.text(0.5, -0.055,
         "Each stump is at best 7/10 and no single stump can ever beat that \u2014 "
         "the labels are + + + \u2212 \u2212 \u2212 \u2212 + + +, and one threshold\n"
         "cannot carve out a middle block. The ten together get all ten right. "
         "The two members that look worthless are exactly\nwhat breaks the "
         "4\u20134 deadlock at both ends.",
         ha="center", fontsize=9.6, color=C["muted"], linespacing=1.55)

save(fig, "vote")
