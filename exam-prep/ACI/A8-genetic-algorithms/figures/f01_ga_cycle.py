from _hdr import *
fig,ax=plt.subplots(figsize=(10.2,4.6))
ax.axis('off'); ax.set_xlim(0,100); ax.set_ylim(0,100)
steps=[("01","REPRESENT",'individuals as strings'),
       ("02","POPULATE",'k random individuals'),
       ("03","EVALUATE",'score every one'),
       ("04","SELECT",'parents, by fitness'),
       ("05","CROSSOVER",'parents make children'),
       ("06","MUTATE",'to bring diversity')]
cols=[PALETTE['muted'],PALETTE['muted'],PALETTE['blue'],
      PALETTE['purple'],PALETTE['green'],PALETTE['amber']]
for i,((n,t,sub),c) in enumerate(zip(steps,cols)):
    x=2+i*16.3
    rbox(ax,x,56,14.6,26,f"{t}\n\n{sub}",c,fs=7.6)
    ax.text(x+7.3,86,n,fontsize=8.6,ha='center',color=c,weight='bold')
    if i<5: arrow(ax,(x+14.8,69),(x+16.1,69),PALETTE['muted'])
# the loop back
ax.plot([93.5,93.5,9.3],[56,46,46],color=PALETTE['ink'],lw=1.8)
ax.annotate("",xy=(9.3,56),xytext=(9.3,46),
            arrowprops=dict(arrowstyle='-|>',color=PALETTE['ink'],lw=1.8))
ax.text(51,40,"07  REPEAT until a solution is reached",
        fontsize=9.6,ha='center',color=PALETTE['ink'],weight='bold')
ax.text(51,28,"Steps 3 to 6 are one GENERATION. Selection PUSHES the population "
        "toward fitness;\ncrossover MIXES what is already there; mutation is "
        "the only source of anything NEW.",
        fontsize=9.2,ha='center',color=PALETTE['muted'])
ax.text(51,12,"Termination: a satisfactory fitness is reached, or a maximum "
        "number of generations.\nThere is NO CONVERGENCE RULE OR GUARANTEE.",
        fontsize=9.3,ha='center',color=PALETTE['red'],weight='bold')
ax.set_title("The genetic algorithm, in the slides' seven steps",
             fontsize=11.5,color=PALETTE['ink'],weight='bold',pad=4)
fig.tight_layout(); save(fig,"f01_ga_cycle.png")
