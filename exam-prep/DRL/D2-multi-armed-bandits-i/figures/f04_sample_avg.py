exec(open("_hdr.py").read())
fig,ax=plt.subplots(figsize=(9.2,4.0)); ax.set_xlim(0,10); ax.set_ylim(0,8.4); ax.axis("off")
P=PALETTE
ax.text(5,8.0,"Sample averages, and the tie they can hide",ha="center",
        fontsize=12,color=P['ink'],weight='bold')
D=[("$a_1$",[2,4,3],3.00,P['green']),("$a_2$",[5,1],3.00,P['green']),
   ("$a_3$",[0,2,1,1],1.00,P['muted'])]
for k,(nm,rs,q,c) in enumerate(D):
    y=6.2-k*1.75
    ax.text(0.5,y,nm,fontsize=13,color=P['ink'],va='center',weight='bold')
    for j,r in enumerate(rs):
        x=1.4+j*0.82
        ax.add_patch(FancyBboxPatch((x,y-0.3),0.66,0.62,boxstyle="round,pad=0.04",
            fc='white',ec=P['blue'],lw=1.3))
        ax.text(x+0.33,y,str(r),ha='center',va='center',fontsize=10.5,color=P['blue'])
    ax.text(5.2,y,"$\\rightarrow\\ Q = \\dfrac{%s}{%d} = %.2f$"%(
        "+".join(map(str,rs)),len(rs),q),fontsize=11.5,color=c,va='center')
    ax.text(9.0,y,"n=%d"%len(rs),fontsize=9.5,color=P['muted'],va='center')
ax.add_patch(FancyBboxPatch((0.3,0.35),9.4,1.5,boxstyle="round,pad=0.08",
        fc=P['fill'],ec=P['amber'],lw=1.6))
ax.text(5,1.42,"$a_1$ and $a_2$ are TIED at 3.00 — but on 3 rewards and 2.",
        ha="center",fontsize=11,color=P['amber'],weight='bold')
ax.text(5,0.75,"The number alone does not say how much to trust it. Chapter D3 turns\n"
        "that missing count into an exploration bonus.",
        ha="center",fontsize=10,color=P['ink'])
save(fig,"f04_sample_avg.png")
