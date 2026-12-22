from _hdr import *
fig,(a1,a2)=plt.subplots(1,2,figsize=(10.2,4.0))
# left: mutation rate sweep
pm=[0.0,0.05,0.1,0.15,0.2,0.3,0.4,0.6,0.8]
sol=[0.2,2.2,1.5,3.5,4.7,3.0,2.8,2.5,2.8]
a1.plot(range(len(pm)),sol,'-o',color=PALETTE['amber'],lw=2.2,ms=6.5)
for i,(p,v) in enumerate(zip(pm,sol)):
    a1.text(i,v+0.26,f"{v:.1f}",ha='center',fontsize=7.6,
            color=(PALETTE['red'] if v<0.5 else PALETTE['amber']),weight='bold')
a1.set_xticks(range(len(pm)))
a1.set_xticklabels([str(p) for p in pm],fontsize=7.4)
a1.set_xlabel("mutation probability per child",fontsize=8.9)
a1.set_ylabel("8-queens solved  (%)",fontsize=9)
a1.set_ylim(-0.9,6.4)
a1.annotate("no mutation: 1 board in 600\n(a lucky starting population,\nnot searching)",
            xy=(0.07,0.18),xytext=(1.9,0.18),ha='left',va='center',
            fontsize=8.0,color=PALETTE['red'],weight='bold',
            arrowprops=dict(arrowstyle='->',color=PALETTE['red'],lw=1.3))
a1.set_title("Mutation is not a finishing touch",
             fontsize=10.2,color=PALETTE['ink'],weight='bold')
a1.text(0.5,-0.25,"k = 20, 600 trials, 120-generation cap  \u00b7  "
        "the FLOOR is robust, the peak\u2019s position is not",
        transform=a1.transAxes,ha='center',fontsize=8.0,
        color=PALETTE['muted'],style='italic')
# right: diversity over generations
gens=list(range(0,61,5))
# MEASURED: mean over 10 seeds, k = 20, 8-queens
d0=[20.0,17.7,15.7,13.7,11.2,9.8,7.6,4.9,4.4,2.9,2.4,2.0,1.7]
d2=[20.0,19.0,18.3,18.1,18.5,16.8,17.3,16.6,16.7,17.2,17.0,17.1,16.5]
a2.plot(gens,d0,'-o',color=PALETTE['red'],lw=2.2,ms=5,
        label='no mutation')
a2.plot(gens,d2,'-o',color=PALETTE['green'],lw=2.2,ms=5,
        label='mutation p = 0.2')
a2.axhline(3,ls='--',lw=1.3,color=PALETTE['muted'])
a2.text(60,3.9,"3 distinct",ha='right',fontsize=7.8,color=PALETTE['muted'])
a2.annotate("crossover between two copies of\na genome returns that same genome",
            xy=(52,2.3),xytext=(23,12.4),ha='left',
            fontsize=8.2,color=PALETTE['red'],weight='bold',
            arrowprops=dict(arrowstyle='->',color=PALETTE['red'],lw=1.2))
a2.set_xlabel("generation",fontsize=8.9)
a2.set_ylabel("distinct individuals  (of 20)",fontsize=9)
a2.set_ylim(0,22.5)
a2.legend(fontsize=8.0,loc='upper right',frameon=True)
a2.set_title("How a population dies  (mean of 10 runs)",fontsize=10.2,
             color=PALETTE['ink'],weight='bold')
a2.text(0.5,-0.25,"the collapse is gradual — which is what makes it "
        "easy to miss",
        transform=a2.transAxes,ha='center',fontsize=8.0,
        color=PALETTE['muted'],style='italic')
fig.tight_layout(); save(fig,"f03_mutation_matters.png")
