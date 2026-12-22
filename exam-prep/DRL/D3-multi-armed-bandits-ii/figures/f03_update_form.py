exec(open("_hdr.py").read())
fig,ax=plt.subplots(figsize=(9.2,3.4)); ax.set_xlim(0,10); ax.set_ylim(0,6.2); ax.axis("off")
P=PALETTE
ax.text(5,5.85,"The update form you will see for the rest of the course",
        ha="center",fontsize=12,color=P['ink'],weight='bold')
ax.text(5,4.5,r"$\mathrm{NewEstimate} \leftarrow \mathrm{OldEstimate} + \mathrm{StepSize}\left[\mathrm{Target} - \mathrm{OldEstimate}\right]$",
        ha="center",fontsize=14.5,color=P['ink'])
boxes=[(1.55,"OldEstimate",r"$Q_n$",P['blue']),
       (4.05,"StepSize",r"$1/n$  or  $\alpha$",P['amber']),
       (6.35,"Target",r"$R_n$",P['green']),
       (8.45,"the error",r"$R_n - Q_n$",P['red'])]
for x,lbl,sym,c in boxes:
    ax.add_patch(FancyBboxPatch((x-0.92,2.25),1.84,1.1,boxstyle="round,pad=0.05",
        fc='white',ec=c,lw=1.6))
    ax.text(x,2.98,lbl,ha="center",fontsize=9.5,color=c,weight='bold')
    ax.text(x,2.55,sym,ha="center",fontsize=11,color=P['ink'])
    arrow(ax,(x,3.45),(x,4.15),c,1.2,'-|>')
ax.text(5,1.55,"A small step-size is stable but slow. A large one is fast but noisy.",
        ha="center",fontsize=10.5,color=P['muted'])
ax.text(5,0.85,"You will meet this exact shape again in TD learning, in DQN, and in every\n"
        "policy-gradient method. Learn it here, where the target is just a reward.",
        ha="center",fontsize=10,color=P['purple'],style='italic')
save(fig,"f03_update_form.png")
