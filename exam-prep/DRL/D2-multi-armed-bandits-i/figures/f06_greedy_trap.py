exec(open("_hdr.py").read())
fig,ax=plt.subplots(figsize=(9.0,4.1)); P=PALETTE
ax.set_xlim(0,10); ax.set_ylim(0,9); ax.axis("off")
ax.text(5,8.6,"How one unlucky first pull locks greedy out for ever",
        ha="center",fontsize=12,color=P['ink'],weight='bold')
rows=[("$a_1$","$q_*=0.2$","first reward $+0.3$","$Q=0.30$",P['green'],"kept for ever"),
      ("$a_2$","$q_*=1.8$","first reward $-0.9$","$Q=-0.90$",P['red'],"never pulled again")]
for k,(nm,q,ev,Qv,c,note) in enumerate(rows):
    y=6.5-k*1.9
    ax.text(0.6,y,nm,fontsize=13,color=P['ink'],va='center',weight='bold')
    ax.text(1.5,y,q,fontsize=11,color=P['muted'],va='center')
    arrow(ax,(3.0,y),(3.9,y),P['muted'],1.4,'-|>')
    ax.text(4.0,y,ev,fontsize=10.5,color=c,va='center')
    arrow(ax,(6.3,y),(7.1,y),P['muted'],1.4,'-|>')
    ax.text(7.2,y,Qv,fontsize=11,color=c,va='center',weight='bold')
    ax.text(8.6,y,note,fontsize=9.5,color=c,va='center',style='italic')
ax.add_patch(FancyBboxPatch((0.35,1.6),9.3,1.9,boxstyle="round,pad=0.08",
        fc=P['fill'],ec=P['red'],lw=1.7))
ax.text(5,3.0,"$a_2$ is NINE TIMES the better arm. Greedy will never find out.",
        ha="center",fontsize=11.5,color=P['red'],weight='bold')
ax.text(5,2.15,"To revisit $a_2$ it would need $Q(a_2)$ to rise above $0.30$ — but $Q(a_2)$\n"
        "only ever updates when $a_2$ is pulled, and it is never pulled.",
        ha="center",fontsize=10,color=P['ink'])
ax.text(5,0.75,"The estimate cannot be corrected by the experience that would correct it.",
        ha="center",fontsize=10.5,color=P['purple'],style='italic')
save(fig,"f06_greedy_trap.png")
