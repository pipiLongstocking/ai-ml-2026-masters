from _hdr import *
import numpy as np
fig,(a1,a2)=plt.subplots(1,2,figsize=(10.4,4.0))
# MEASURED: 20-city random TSP, instance 0, 20 ants, 60 iterations
it=[0,2,5,10,20,30,45,59]
on=[476.1,425.0,395.3,393.9,373.3,378.3,395.3,375.6]
off=[476.1,484.5,457.3,466.4,454.6,472.6,452.8,479.8]
a1.plot(it,off,'-o',color=PALETTE['muted'],lw=1.8,ms=4.5,
        label="pheromone update OFF")
a1.plot(it,on,'-o',color=PALETTE['green'],lw=2.4,ms=5,
        label="pheromone update ON")
a1.set_xlabel("iteration",fontsize=8.9)
a1.set_ylabel("mean tour length of the 20 ants",fontsize=9)
a1.legend(fontsize=8.0,frameon=False,loc='upper right')
a1.set_ylim(350,500)
a1.annotate("the colony is LEARNING:\nlater ants start from\n"
            "better trails",xy=(20,374),xytext=(26,392),ha='left',
            fontsize=8.2,color=PALETTE['green'],weight='bold',
            arrowprops=dict(arrowstyle='->',color=PALETTE['green'],lw=1.2))
a1.annotate("without updates, every ant\nis an independent sample",
            xy=(45,453),xytext=(21,432),ha='left',
            fontsize=8.2,color=PALETTE['muted'],
            arrowprops=dict(arrowstyle='->',color=PALETTE['muted'],lw=1.1))
a1.set_title("20 cities: pheromone actually does something",
             fontsize=10.0,color=PALETTE['ink'],weight='bold')
# right: best tour over 10 instances
inst=list(range(10))
nn_=[331.8,453.9,498.8,474.0,381.2,438.4,406.8,395.6,357.8,368.7]
off_=[298.1,455.7,375.0,398.9,386.7,391.5,384.3,384.5,393.7,371.8]
on_=[297.3,417.3,363.1,398.9,363.0,391.5,337.6,355.0,352.2,359.9]
w=0.27
a2.bar([i-w for i in inst],nn_,width=w,color=PALETTE['amber'],
       label="nearest neighbour")
a2.bar(inst,off_,width=w,color=PALETTE['muted'],label="ACO, no learning")
a2.bar([i+w for i in inst],on_,width=w,color=PALETTE['green'],
       label="ACO, with learning")
a2.set_xticks(inst); a2.set_xticklabels([str(i) for i in inst],fontsize=8)
a2.set_xlabel("random 20-city instance",fontsize=8.9)
a2.set_ylabel("best tour found",fontsize=9)
a2.set_ylim(250,580)
a2.legend(fontsize=7.6,frameon=False,ncol=3,loc='upper center',
          bbox_to_anchor=(0.5,1.02))
a2.set_title("Best tour found, 20 ants × 60 iterations",
             fontsize=10.0,color=PALETTE['ink'],weight='bold')
a2.text(0.5,-0.21,"learning improves the best tour by 5.2% on average,\n"
        "and beats nearest neighbour on 8 of the 10",
        transform=a2.transAxes,ha='center',va='top',fontsize=7.8,
        color=PALETTE['muted'],style='italic')
a1.text(0.5,-0.21,"on the slides\u2019 FIVE-city instance\n"
        "the same updates change nothing at all",
        transform=a1.transAxes,ha='center',va='top',fontsize=7.8,
        color=PALETTE['muted'],style='italic')
save(fig,"f04_learning")
