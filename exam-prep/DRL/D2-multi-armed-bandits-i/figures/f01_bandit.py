exec(open("_hdr.py").read())
fig,ax=plt.subplots(figsize=(9.2,4.3)); ax.set_xlim(0,10); ax.set_ylim(0,4.6); ax.axis("off")
P=PALETTE
ax.text(5,4.35,"A $k$-armed bandit: $k$ levers, one situation, one reward at a time",
        ha="center",fontsize=12,color=P['ink'],weight='bold')
qs=[0.9,-0.4,1.6,0.2,-1.1]
for i,q in enumerate(qs):
    x=1.0+i*1.8
    rbox(ax,x,2.5,1.3,0.75,f"arm {i+1}",P['blue'],fs=10)
    ax.plot([x+0.65,x+0.65],[3.25,3.75],color=P['muted'],lw=2,zorder=1)
    ax.plot([x+0.65],[3.8],marker='o',ms=9,color=P['amber'],zorder=2)
    col = P['green'] if q==max(qs) else P['muted']
    ax.text(x+0.65,2.15,f"$q_*=${q:+.1f}",ha="center",fontsize=9.5,color=col,
            weight='bold' if q==max(qs) else 'normal')
ax.add_patch(FancyBboxPatch((0.7,1.72),9.0,0.9,boxstyle="round,pad=0.06",
        fc=P['fill'],ec=P['red'],lw=1.6,ls='--',zorder=0))
ax.text(5.2,1.45,"the true values live behind this line — the learner NEVER sees them",
        ha="center",fontsize=10,color=P['red'],style='italic')
ax.text(5,0.92,"it sees only: the arm it pulled, and the one number that came back",
        ha="center",fontsize=10.5,color=P['ink'])
arrow(ax,(8.1,2.5),(9.3,2.5),P['green'],2.0,'-|>')
ax.text(9.4,2.5,"$R_t$",fontsize=11,color=P['green'],weight='bold',va='center')
ax.text(5,0.35,"$q_*(a) \\doteq \\mathbb{E}[R_t \\mid A_t = a]$",
        ha="center",fontsize=12,color=P['purple'])
save(fig,"f01_bandit.png")
