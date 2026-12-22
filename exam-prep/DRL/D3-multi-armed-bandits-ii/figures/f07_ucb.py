exec(open("_hdr.py").read())
import numpy as np, math
P=PALETTE
fig,(a1,a2)=plt.subplots(1,2,figsize=(9.8,3.9),gridspec_kw={'width_ratios':[1,1.08]})
N=np.arange(1,41)
for t,c in [(20,P['blue']),(100,P['green']),(1000,P['amber'])]:
    a1.plot(N,2*np.sqrt(np.log(t)/N),lw=1.8,color=c,label=f"$t = {t}$")
a1.set_xlabel("$N_t(a)$  — times this arm was pulled",fontsize=10)
a1.set_ylabel("bonus  $c\\sqrt{\\ln t / N_t(a)}$",fontsize=10)
a1.set_title("the bonus shrinks as an arm is pulled ($c=2$)",fontsize=10.5,color=P['ink'])
a1.legend(fontsize=9,frameon=False)
a1.grid(color=P['grid'],lw=0.7,zorder=0); a1.set_axisbelow(True)
for s in ('top','right'): a1.spines[s].set_visible(False)
Q=[1.10,1.20,0.70,0.90]; Nn=[25,20,4,1]; t=50
bon=[math.sqrt(math.log(t)/n) for n in Nn]
x=np.arange(4)
a2.bar(x,Q,color=P['blue'],width=0.62,label="$Q_t(a)$",zorder=3)
a2.bar(x,bon,bottom=Q,color=P['amber'],width=0.62,
       label="$\\sqrt{\\ln t / N_t(a)}$",zorder=3)
best=int(np.argmax([q+b for q,b in zip(Q,bon)]))
a2.bar([best],[Q[best]+bon[best]],color='none',edgecolor=P['green'],lw=2.4,
       width=0.62,zorder=5)
for i in range(4):
    a2.text(i,Q[i]+bon[i]+0.07,f"{Q[i]+bon[i]:.2f}",ha='center',fontsize=10,
            color=P['green'] if i==best else P['ink'],
            weight='bold' if i==best else 'normal')
    a2.text(i,-0.26,f"N={Nn[i]}",ha='center',fontsize=9,color=P['muted'])
a2.set_xticks(x); a2.set_xticklabels([f"$a_{i+1}$" for i in range(4)],fontsize=11)
a2.set_ylim(0,3.4); a2.set_ylabel("UCB score",fontsize=10)
a2.set_title("$t=50$, $c=1$: $a_4$ wins on uncertainty alone",fontsize=10.5,color=P['ink'])
a2.legend(fontsize=9,frameon=False,loc='upper left')
a2.grid(axis='y',color=P['grid'],lw=0.7,zorder=0); a2.set_axisbelow(True)
for s in ('top','right'): a2.spines[s].set_visible(False)
a2.annotate("$a_2$ has the best estimate\nand still loses",xy=(1.3,1.6),
    xytext=(1.75,2.75),fontsize=8.5,color=P['red'],
    arrowprops=dict(arrowstyle='-|>',color=P['red'],lw=1.1))
fig.tight_layout(); save(fig,"f07_ucb.png")
print("scores:",[round(q+b,2) for q,b in zip(Q,bon)],"argmax a",best+1)
