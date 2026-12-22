import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_hdr.py")).read())
fig, ax = plt.subplots(figsize=(7.4, 4.4))
B, G, R = PALETTE["blue"], PALETTE["green"], PALETTE["red"]
V = {"cherry": np.array([442.0, 8.0, 2.0]), "digital": np.array([5.0, 1683.0, 1670.0]),
     "information": np.array([5.0, 3982.0, 3325.0])}
def cos(u, v): return float(u @ v / (np.linalg.norm(u) * np.linalg.norm(v)))
pts = {"cherry": (2, 442, R), "digital": (1670, 5, B), "information": (3325, 5, G)}
for n, (x, y, c) in pts.items():
    ax.annotate("", xy=(x, y), xytext=(0,0), arrowprops=dict(arrowstyle="-|>", color=c, lw=2.6, mutation_scale=16))
    ax.annotate(n, (x, y), textcoords="offset points", xytext=(10, 8), fontsize=10, color=c, fontweight="bold")
import matplotlib.patches as mp
ang = lambda x, y: np.degrees(np.arctan2(y, x))
ax.add_patch(mp.Arc((0,0), 1500, 1500, theta1=ang(3325,5), theta2=ang(2,442),
                    color=PALETTE["muted"], lw=1.4, ls="--"))
ax.add_patch(mp.Arc((0,0), 2600, 2600, theta1=ang(3325,5), theta2=ang(1670,5),
                    color=PALETTE["blue"], lw=2.0))
ax.text(1500, 330, "tiny angle\ncos = %.3f" % cos(V["digital"], V["information"]),
        fontsize=9, color=B, fontweight="bold", ha="center", linespacing=1.4)
ax.text(820, 470, "wide angle\ncos = %.3f" % cos(V["cherry"], V["information"]),
        fontsize=9, color=R, fontweight="bold", ha="center", linespacing=1.4)
ax.set_xlim(-120, 3700); ax.set_ylim(-20, 560)
ax.set_xlabel("count of \"computer\" nearby"); ax.set_ylabel("count of \"pie\" nearby")
ax.set_title("Cosine measures the angle: information sits far closer to digital than to cherry")
save(fig, "f04_cosine.png")
