from _hdr import *
use_house_style()
fig,axes=plt.subplots(1,2,figsize=(9.2,4.1))
P=PALETTE
ax=axes[0]
ax.set_xlim(0,10.4); ax.set_ylim(-0.6,10.4); ax.axis("off")
A=lambda x: 0.90*x+0.90      # v = v_pi
B=lambda x: 1.30*x-2.70      # pi = greedy(v)
ax.plot([2.2,9.0],[A(2.2),A(9.0)],color=P['blue'],lw=1.8)
ax.plot([3.0,9.0],[B(3.0),B(9.0)],color=P['green'],lw=1.8)
ax.text(5.8,7.9,r"$v = v_\pi$",fontsize=10.5,color=P['blue'],ha="center")
ax.text(8.35,6.1,r"$\pi = \mathrm{greedy}(v)$",fontsize=10.5,color=P['green'],
        va="center",ha="left")
x=3.0; y=B(3.0)
for i in range(4):
    ax.annotate("",xy=(x,A(x)),xytext=(x,y),
                arrowprops=dict(arrowstyle="-|>",color=P['blue'],lw=1.7,mutation_scale=13))
    y=A(x)
    nx=(y+2.70)/1.30
    ax.annotate("",xy=(nx,y),xytext=(x,y),
                arrowprops=dict(arrowstyle="-|>",color=P['green'],lw=1.7,mutation_scale=13))
    x=nx
ax.plot([9.0],[A(9.0)],'*',color=P['amber'],ms=20,zorder=6)
ax.text(9.0,9.95,r"$v_*,\ \pi_*$",fontsize=11,color=P['amber'],ha="center",fontweight="bold")
ax.annotate("",xy=(1.5,2.1),xytext=(1.5,1.1),
            arrowprops=dict(arrowstyle="-|>",color=P['blue'],lw=1.7,mutation_scale=13))
ax.text(1.75,1.6,"evaluation",fontsize=9.5,color=P['blue'],va="center")
ax.annotate("",xy=(2.3,0.3),xytext=(1.3,0.3),
            arrowprops=dict(arrowstyle="-|>",color=P['green'],lw=1.7,mutation_scale=13))
ax.text(2.5,0.3,"improvement",fontsize=9.5,color=P['green'],va="center")
ax.set_title("generalized policy iteration",fontsize=11.5,color=P['ink'])
ax.text(5.2,-0.45,"each pair of moves lands nearer the point where both conditions hold",
        ha="center",va="top",fontsize=9,color=P['muted'])
ax=axes[1]
ax.set_xlim(0,10); ax.set_ylim(0,10); ax.axis("off")
rows=[("policy iteration",P['blue'],"evaluate ALMOST COMPLETELY,\nthen improve once",8.3),
      ("value iteration",P['green'],"one backup = a short evaluation\n+ immediate improvement",5.9),
      ("asynchronous DP",P['amber'],"backups on SELECTED states,\nnot uniform sweeps",3.5),
      ("Monte Carlo / TD",P['purple'],"evaluation learned from\nexperience, improvement gradual",1.1)]
for name,col,desc,y in rows:
    rbox(ax,0.1,y,4.4,1.2,name,col,fs=10)
    ax.text(4.8,y+0.6,desc,ha="left",va="center",fontsize=9,color=P['muted'])
ax.set_title("four granularities of the same idea",fontsize=11.5,color=P['ink'])
fig.tight_layout()
save(fig,"f05_gpi.png")
