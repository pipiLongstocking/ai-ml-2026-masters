from _hdr import *
import math
P = PALETTE
Pp, A = 4, 4
Ts = list(range(1, 11))
rows, digits = [], []
tot = 0
for T in Ts:
    tot += Pp**T
    rows.append(tot)
    digits.append(tot*math.log10(A))

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 4.3))

ax1.semilogy(Ts, rows, "o-", color=PALETTE['blue'], lw=2.2, ms=6)
ax1.set_xlabel("length of the percept history, T")
ax1.set_ylabel("rows the table needs")
ax1.set_title("The lookup table", fontsize=11, color=PALETTE['ink'])
ax1.grid(True, which="both", alpha=0.3)
ax1.annotate(f"T=10:\n{rows[-1]:,} rows", xy=(10, rows[-1]),
             xytext=(4.2, 4e5), fontsize=8.5, color=PALETTE['blue'],
             arrowprops=dict(arrowstyle="->", color=PALETTE['blue'], lw=1.2))

ax2.semilogy(Ts, digits, "o-", color=PALETTE['red'], lw=2.2, ms=6)
ax2.axhline(80, color=PALETTE['amber'], ls="--", lw=1.8)
ax2.text(1.15, 105, "atoms in the observable universe:  80 digits",
         fontsize=8.5, color=PALETTE['amber'])
ax2.set_xlabel("length of the percept history, T")
ax2.set_ylabel("digits in the number of agent functions")
ax2.set_title("How many such tables exist", fontsize=11, color=PALETTE['ink'])
ax2.grid(True, which="both", alpha=0.3)
ax2.annotate("T=4: $10^{205}$ tables.\nAlready past the universe.",
             xy=(4, digits[3]), xytext=(5.1, 2.6),
             fontsize=8.5, color=PALETTE['red'],
             arrowprops=dict(arrowstyle="->", color=PALETTE['red'], lw=1.2))
ax2.annotate(f"T=10:\n{digits[-1]:,.0f} digits",
             xy=(10, digits[-1]), xytext=(1.25, 1.2e5),
             fontsize=8.5, color=PALETTE['red'],
             arrowprops=dict(arrowstyle="->", color=PALETTE['red'], lw=1.2))

fig.suptitle("A vacuum agent: 4 percepts, 4 actions. The agent FUNCTION is a table "
             "-- and the table is not a design.",
             fontsize=10.5, color=PALETTE['ink'], y=1.0)
fig.tight_layout()
save(fig, "f02_table_explosion.png")
