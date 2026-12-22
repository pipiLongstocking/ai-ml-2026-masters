exec(open("_hdr.py").read())
fig,(a1,a2)=plt.subplots(1,2,figsize=(9.4,3.7)); P=PALETTE
for ax,t,c in [(a1,"INSTRUCTIVE  (supervised learning)",P['blue']),
               (a2,"EVALUATIVE  (bandits, and all of RL)",P['red'])]:
    ax.set_xlim(0,10); ax.set_ylim(0,10); ax.axis("off")
    ax.text(5,9.4,t,ha="center",fontsize=11,color=c,weight='bold')
rbox(a1,1.2,6.8,7.6,1.1,"you chose arm 3",P['muted'],fs=10.5)
arrow(a1,(5,6.7),(5,5.5),P['blue'],2.0,'-|>')
rbox(a1,0.6,4.1,8.8,1.3,"\"the right answer was arm 1\"",P['blue'],fs=11)
a1.text(5,3.2,"the feedback names the correct action.",ha="center",fontsize=10,color=P['ink'])
a1.text(5,2.4,"You can learn from it even if you\nnever try arm 1 yourself.",
        ha="center",fontsize=10,color=P['muted'])
a1.text(5,0.9,"no exploration needed",ha="center",fontsize=10.5,
        color=P['blue'],weight='bold')
rbox(a2,1.2,6.8,7.6,1.1,"you chose arm 3",P['muted'],fs=10.5)
arrow(a2,(5,6.7),(5,5.5),P['red'],2.0,'-|>')
rbox(a2,0.6,4.1,8.8,1.3,"\"you got 1.4\"",P['red'],fs=11)
a2.text(5,3.2,"the feedback scores what you DID.",ha="center",fontsize=10,color=P['ink'])
a2.text(5,2.4,"Was 1.4 good? Against what? You cannot\nknow without trying the others.",
        ha="center",fontsize=10,color=P['muted'])
a2.text(5,0.9,"exploration is forced on you",ha="center",fontsize=10.5,
        color=P['red'],weight='bold')
save(fig,"f02_evaluative.png")
