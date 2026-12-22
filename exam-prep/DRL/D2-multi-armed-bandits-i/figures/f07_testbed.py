exec(open("_hdr.py").read())
import numpy as np
rng=np.random.default_rng(7); P=PALETTE
fig,ax=plt.subplots(figsize=(9.0,4.2))
qs=rng.normal(0,1,10)
for i in range(10):
    s=rng.normal(qs[i],1,220)
    ax.scatter(np.full(220,i+1)+rng.normal(0,0.055,220),s,s=4,alpha=0.25,
               color=P['blue'],zorder=2)
    ax.hlines(qs[i],i+0.70,i+1.30,color=P['red'],lw=2.4,zorder=4)
best=int(np.argmax(qs))
ax.scatter([best+1],[qs[best]],s=90,marker='*',color=P['green'],zorder=5)
ax.text(best+1,qs[best]+0.55,"optimal arm",ha='center',fontsize=9.5,
        color=P['green'],weight='bold')
ax.axhline(0,color=P['muted'],lw=0.9,ls='--',zorder=1)
ax.set_xticks(range(1,11)); ax.set_xlabel("arm",fontsize=11)
ax.set_ylabel("reward",fontsize=11); ax.set_xlim(0.4,10.6)
ax.set_title("The 10-armed testbed: one problem, drawn fresh",
             fontsize=12,color=P['ink'])
ax.grid(axis='y',color=P['grid'],lw=0.7,zorder=0); ax.set_axisbelow(True)
for s in ('top','right'): ax.spines[s].set_visible(False)
ax.text(0.6,ax.get_ylim()[1]-0.35,
    "red bar = $q_*(a) \\sim \\mathcal{N}(0,1)$,  drawn once per problem\n"
    "dots = rewards $\\sim \\mathcal{N}(q_*(a),1)$,  drawn fresh every pull",
    fontsize=9.5,color=P['ink'],va='top')
fig.tight_layout(); save(fig,"f07_testbed.png")
