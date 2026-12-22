from _hdr import *
use_house_style()
import matplotlib.pyplot as plt
fig,ax=plt.subplots(figsize=(9.0,3.6)); ax.set_xlim(0,10); ax.set_ylim(0,3.6); ax.axis('off')
P=PALETTE
rbox(ax,0.3,2.95,4.3,0.52,"WITH A MODEL  (DP)",P['blue'],fs=10)
rbox(ax,5.4,2.95,4.3,0.52,"WITHOUT A MODEL  (MC)",P['green'],fs=10)
ax.text(2.45,2.62,r"$\pi(s) \in \arg\max_a \sum_{s',r} p(s',r|s,a)\,[\,r + \gamma V(s')\,]$",
        ha='center',va='center',fontsize=8.6,color=P['ink'])
ax.text(7.55,2.62,r"$\pi(s) \in \arg\max_a\ Q(s,a)$",
        ha='center',va='center',fontsize=10,color=P['ink'])
ax.text(2.45,2.10,"V(s) is enough -- the model\nsupplies the missing action",
        ha='center',va='center',fontsize=8.6,color=P['blue'])
ax.text(7.55,2.10,"V(s) is NOT enough -- so\nestimate Q(s,a) directly",
        ha='center',va='center',fontsize=8.6,color=P['green'])
ax.plot([5.0,5.0],[1.60,3.52],lw=0.8,color=P['grid'],ls=':')
rbox(ax,2.3,0.52,5.4,0.88,
     "V(s) says HOW GOOD a state is.\nIt never says WHAT TO DO there.",P['red'],fs=9.5)
ax.text(5.0,0.20,"that one sentence is why Q-learning learns q and not v",
        ha='center',fontsize=8.4,color=P['muted'],style='italic')
save(fig,"f06_v_vs_q")
