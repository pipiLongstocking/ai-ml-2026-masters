exec(open("_hdr.py").read())
import numpy as np
P=PALETTE
fig,(a1,a2)=plt.subplots(1,2,figsize=(9.8,3.8))
n=20; idx=np.arange(1,n+1)
a1.bar(idx,1/n,color=P['blue'],width=0.7,zorder=3)
a1.set_title("sample-average, $1/n$: every reward weighs $1/n$",fontsize=10.5,color=P['ink'])
a1.set_xlabel("which reward (1 = oldest)",fontsize=10); a1.set_ylabel("weight",fontsize=10)
a1.set_ylim(0,0.26)
a1.text(10.5,0.09,"flat.\nThe 20th reward\ncounts no more than\nthe 1st.",ha="center",
        fontsize=9.5,color=P['blue'])
for al,c in [(0.1,P['amber']),(0.2,P['green']),(0.4,P['red'])]:
    w=al*(1-al)**(n-idx)
    a2.plot(idx,w,'o-',ms=3.4,lw=1.5,color=c,label=f"$\\alpha = {al}$")
    a2.plot([0.3],[(1-al)**n],marker='s',ms=5,color=c,zorder=5)
a2.set_title("constant $\\alpha$: exponential recency weighting",fontsize=10.5,color=P['ink'])
a2.set_xlabel("which reward (1 = oldest)",fontsize=10)
a2.legend(fontsize=9,frameon=False,loc='upper left')
a2.set_ylim(0,0.44)
a2.annotate("squares = the weight still\nleft on the INITIAL $Q_1$",
    xy=(0.5,0.12),xytext=(4.4,0.33),fontsize=9,color=P['muted'],
    arrowprops=dict(arrowstyle='-|>',color=P['muted'],lw=1.1))
for ax in (a1,a2):
    ax.grid(axis='y',color=P['grid'],lw=0.7,zorder=0); ax.set_axisbelow(True)
    ax.set_xticks([1,5,10,15,20])
    for s in ('top','right'): ax.spines[s].set_visible(False)
fig.tight_layout(); save(fig,"f04_stepsize.png")
