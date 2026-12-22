exec(open("_hdr.py").read())
import numpy as np
P=PALETTE; rng=np.random.default_rng(4)
T=400
q=np.concatenate([np.full(140,1.0),np.full(130,-0.5),np.full(T-270,1.8)])
r=q+rng.normal(0,0.55,T)
Qa=np.zeros(T); Qn=np.zeros(T)
qa=0.0; qn=0.0
for t in range(T):
    qa+=0.15*(r[t]-qa)
    qn+=(r[t]-qn)/(t+1)
    Qa[t]=qa; Qn[t]=qn
fig,ax=plt.subplots(figsize=(9.4,4.0))
ax.scatter(np.arange(T),r,s=3,alpha=0.17,color=P['muted'],zorder=1,label="rewards")
ax.plot(q,color=P['ink'],lw=2.4,zorder=4,label="true $q_*$ (it moves)")
ax.plot(Qn,color=P['blue'],lw=1.8,zorder=3,label="sample average, $1/n$")
ax.plot(Qa,color=P['green'],lw=1.8,zorder=3,label="constant $\\alpha = 0.15$")
for x in (140,270): ax.axvline(x,color=P['grid'],lw=1.1,ls='--',zorder=0)
ax.set_xlabel("step",fontsize=10.5); ax.set_ylabel("value",fontsize=10.5)
ax.set_title("Tracking a moving target",fontsize=12,color=P['ink'])
ax.legend(fontsize=9,frameon=False,loc='lower right',ncol=2)
ax.grid(color=P['grid'],lw=0.7,zorder=0); ax.set_axisbelow(True)
for s in ('top','right'): ax.spines[s].set_visible(False)
ax.annotate("by step 400 the sample average is still\nnowhere near the truth",
    xy=(395,Qn[-1]),xytext=(205,-1.5),fontsize=9,color=P['blue'],
    arrowprops=dict(arrowstyle='-|>',color=P['blue'],lw=1.2))
err_a=abs(Qa[-1]-q[-1]); err_n=abs(Qn[-1]-q[-1])
ax.text(8,2.45,f"final error:  $\\alpha$ = {err_a:.3f}    $1/n$ = {err_n:.3f}"
        f"   ({err_n/err_a:.1f}$\\times$ worse)",fontsize=10,color=P['ink'])
fig.tight_layout(); save(fig,"f05_tracking.png")
print(f"VERIFY final: q*={q[-1]:.2f} alpha={Qa[-1]:.4f} 1/n={Qn[-1]:.4f} "
      f"errors {err_a:.4f} vs {err_n:.4f} ratio {err_n/err_a:.2f}")
