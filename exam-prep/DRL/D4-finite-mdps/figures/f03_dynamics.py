from _hdr import *
use_house_style()
fig,ax=plt.subplots(figsize=(8.6,4.0)); ax.set_xlim(0,10); ax.set_ylim(0,4.6); ax.axis("off")
P=PALETTE
rbox(ax,0.5,2.0,1.5,0.72,r"$s$",P['green'],fs=13)
rbox(ax,2.6,2.0,1.5,0.72,r"$a$",P['blue'],fs=13)
arrow(ax,(2.05,2.36),(2.55,2.36),P['muted'],1.5)
rows=[(("$s_1$",2,0.30),3.85),(("$s_1$",0,0.20),3.05),(("$s_2$",4,0.10),2.25),(("$s_2$",1,0.40),1.45)]
for (sp,r,p),y in rows:
    col=P['green'] if sp=="$s_1$" else P['purple']
    arrow(ax,(4.15,2.36),(6.0,y+0.3),col,1.1+2.6*p)
    rbox(ax,6.05,y,1.25,0.6,sp,col,fs=11.5)
    ax.text(7.5,y+0.3,r"$r=%g$" % r,ha="left",va="center",fontsize=10.5,color=P['ink'])
    ax.text(8.6,y+0.3,r"$p=%.2f$" % p,ha="left",va="center",fontsize=10.5,color=P['muted'])
ax.text(5.1,0.78,r"$\sum_{s'}\sum_{r} p(s',r\mid s,a) = 1$",ha="center",fontsize=12.5,
        color=P['ink'],fontweight="bold")
ax.text(5.1,0.30,r"$p(s_1\mid s,a)=0.50$    $p(s_2\mid s,a)=0.50$    $r(s,a)=1.4$",
        ha="center",fontsize=10.5,color=P['muted'])
ax.text(5.1,4.35,"one state-action pair, four possible outcomes — arrow thickness is probability",
        ha="center",fontsize=10,color=P['muted'])
save(fig,"f03_dynamics.png")
