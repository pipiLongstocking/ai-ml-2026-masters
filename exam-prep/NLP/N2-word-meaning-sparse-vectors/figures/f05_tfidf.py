import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_hdr.py")).read())
fig, axes = plt.subplots(1, 3, figsize=(7.9, 3.5))
B, G, R, A, P = PALETTE["blue"], PALETTE["green"], PALETTE["red"], PALETTE["amber"], PALETTE["purple"]
ax = axes[0]
c = np.linspace(0, 120, 400)
ax.plot(c, c/120*2.1, color=PALETTE["grid"], lw=1.6, ls="--", label="raw count (scaled)")
ax.plot(c, np.log10(c+1), color=B, lw=2.6, label=r"$\log_{10}(\mathrm{count}+1)$")
for v in (1, 10, 100):
    ax.plot([v],[np.log10(v+1)], "o", ms=6, color=B)
    ax.annotate(str(v), (v, np.log10(v+1)), textcoords="offset points", xytext=(4,-11),
                fontsize=8, color=PALETTE["muted"])
ax.set_xlabel("raw count"); ax.set_ylabel("tf")
ax.set_title("1. tf: squash the count", fontsize=10)
ax.legend(fontsize=7.4, frameon=False, loc="lower right")
ax.text(60, 0.25, "10x the count is not\n10x the evidence", fontsize=7.6, color=PALETTE["muted"],
        ha="center", style="italic")
ax = axes[1]
N = 37
df = np.arange(1, 38)
ax.plot(df, np.log10(N/df), color=P, lw=2.6)
for d, lab, col, off in [(1, "\"Romeo\"\nonly 1 play", G, (8, -2)),
                         (34, "\"wit\"\n34 plays", A, (-4, 26)),
                         (37, "\"good\"\nall 37 - idf = 0", R, (-4, 7))]:
    ax.plot([d],[np.log10(N/d)], "o", ms=7, color=col, zorder=5)
    ax.annotate(lab, (d, np.log10(N/d)), textcoords="offset points",
                xytext=off, ha="left" if d < 20 else "right",
                fontsize=7.6, color=col, fontweight="bold", linespacing=1.3)
ax.set_xlabel(r"document frequency $df_t$"); ax.set_ylabel("idf")
ax.set_title(r"2. idf: reward rarity", fontsize=10)
ax.text(20, 1.25, r"$\mathrm{idf}_t=\log_{10}\frac{N}{df_t}$", fontsize=11, color=P, ha="center")
ax = axes[2]
names = ["Romeo\n(1 play)", "wit\n(34 plays)", "good\n(37 plays)"]
tfv = [np.log10(113+1), np.log10(20+1), np.log10(114+1)]
idfv = [np.log10(37/1), np.log10(37/34), 0.0]
prod = [a*b for a, b in zip(tfv, idfv)]
x = np.arange(3); w = 0.26
ax.bar(x-w, tfv, w, color=B, label="tf")
ax.bar(x, idfv, w, color=P, label="idf")
ax.bar(x+w, prod, w, color=G, label="tf-idf")
for i, v in enumerate(prod):
    ax.text(x[i]+w, v+0.06, "%.3f" % v, ha="center", fontsize=8, color=G, fontweight="bold")
ax.set_xticks(x); ax.set_xticklabels(names, fontsize=7.6)
ax.set_title("3. multiply them", fontsize=10)
ax.legend(fontsize=7.4, frameon=False, loc="upper center")
ax.set_ylim(0, 4.3)
ax.text(2, 2.45, "idf = 0:\nappears everywhere,\ndistinguishes nothing", fontsize=7.2, color=R,
        ha="center", linespacing=1.4)
fig.suptitle("tf-idf in three moves: squash the count, reward the rare word, multiply",
             fontsize=11.5, fontweight="bold", color=PALETTE["ink"], y=1.02)
save(fig, "f05_tfidf.png")
