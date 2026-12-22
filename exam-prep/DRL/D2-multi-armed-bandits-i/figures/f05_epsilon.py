exec(open("_hdr.py").read())
fig,(a1,a2)=plt.subplots(1,2,figsize=(9.6,3.9),
    gridspec_kw={'width_ratios':[1.05,1]}); P=PALETTE
Q=[1.5,2.1,1.2,0.9]; eps=0.20; k=4
cols=[P['muted'],P['green'],P['muted'],P['muted']]
a1.bar(range(4),Q,color=cols,width=0.62,zorder=3)
a1.set_xticks(range(4)); a1.set_xticklabels(["$a_1$","$a_2$","$a_3$","$a_4$"],fontsize=11)
a1.set_ylabel("$Q_t(a)$",fontsize=11); a1.set_ylim(0,2.6)
a1.set_title("current estimates — greedy arm is $a_2$",fontsize=10.5,color=P['ink'])
for i,q in enumerate(Q): a1.text(i,q+0.09,f"{q}",ha='center',fontsize=10,color=cols[i])
a1.grid(axis='y',color=P['grid'],lw=0.7,zorder=0); a1.set_axisbelow(True)
for s in ('top','right'): a1.spines[s].set_visible(False)
P2=[eps/k]*4; P2[1]=(1-eps)+eps/k
a2.bar(range(4),P2,color=cols,width=0.62,zorder=3)
a2.bar([1],[eps/k],bottom=[1-eps],color=P['purple'],width=0.62,zorder=4)
a2.set_xticks(range(4)); a2.set_xticklabels(["$a_1$","$a_2$","$a_3$","$a_4$"],fontsize=11)
a2.set_ylabel("P(selected)",fontsize=11); a2.set_ylim(0,1.0)
a2.set_title("$\\epsilon=0.20$: where the probability goes",fontsize=10.5,color=P['ink'])
a2.text(1,0.88,"0.85",ha='center',fontsize=10.5,color=P['green'],weight='bold')
for i in (0,2,3): a2.text(i,0.09,"0.05",ha='center',fontsize=9.5,color=P['muted'])
a2.annotate("the greedy arm also wins\nsome of the random draws:\n$0.80 + 0.20/4$",
    xy=(1.32,0.82),xytext=(2.1,0.58),fontsize=9,color=P['purple'],
    arrowprops=dict(arrowstyle='-|>',color=P['purple'],lw=1.3))
a2.grid(axis='y',color=P['grid'],lw=0.7,zorder=0); a2.set_axisbelow(True)
for s in ('top','right'): a2.spines[s].set_visible(False)
fig.tight_layout()
save(fig,"f05_epsilon.png")
