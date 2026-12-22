from _hdr import *
use_house_style()
fig,ax=plt.subplots(figsize=(8.8,4.4)); ax.set_xlim(0,10); ax.set_ylim(0,10); ax.axis("off")
P=PALETTE
rows=[("full sweeps are expensive","asynchronous DP: update selected states",P['blue']),
      (r"$V$ does not store an action","one-step lookahead, or learn $q(s,a)$",P['green']),
      ("policy settles before the values do","watch the POLICY, not only $\\Delta$",P['amber']),
      ("you need the model $p(s',r|s,a)$","Monte Carlo (D7) or TD (D9)",P['purple']),
      ("actions must be enumerable","discretize, or policy gradient / actor-critic",P['red']),
      ("one value per state does not scale","function approximation, deep RL",P['ink'])]
for i,(issue,fix,col) in enumerate(rows):
    y=8.6-i*1.45
    ax.text(0.2,y,issue,ha="left",va="center",fontsize=10,color=col,fontweight="bold")
    arrow(ax,(4.55,y),(5.05,y),P['muted'],1.3)
    ax.text(5.2,y,fix,ha="left",va="center",fontsize=9.5,color=P['muted'])
ax.text(5.0,0.25,"Every item on the right is a LATER UNIT OF THIS COURSE. "
                 "The DP limitations are the syllabus.",
        ha="center",fontsize=9.5,color=P['ink'],fontweight="bold")
save(fig,"f09_issues.png")
