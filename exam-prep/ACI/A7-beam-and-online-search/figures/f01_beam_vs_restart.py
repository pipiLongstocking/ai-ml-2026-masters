from _hdr import *
fig,(a1,a2)=plt.subplots(1,2,figsize=(10.2,4.0),
                         gridspec_kw={'width_ratios':[1.08,1]})
# left: k independent climbs vs a shared beam
ks=[1,2,4,8,16]
ind=[18.0,30.5,44.0,71.0,93.0]
bm =[27.5,46.0,71.0,83.5,97.0]
x=np.arange(len(ks)); w=0.37
a1.bar(x-w/2,ind,w,color=PALETTE['muted'],label='k independent hill climbs')
a1.bar(x+w/2,bm ,w,color=PALETTE['blue'],  label='local beam, k states')
for i,(u,v) in enumerate(zip(ind,bm)):
    a1.text(i-w/2,u+1.6,f"{u:.0f}",ha='center',fontsize=8.2,
            color=PALETTE['muted'],weight='bold')
    a1.text(i+w/2,v+1.6,f"{v:.0f}",ha='center',fontsize=8.2,
            color=PALETTE['blue'],weight='bold')
a1.set_xticks(x); a1.set_xticklabels([f"k = {k}" for k in ks],fontsize=8.6)
a1.set_ylim(0,112); a1.set_ylabel("8-queens solved  (%)",fontsize=9)
a1.legend(fontsize=7.8,loc='upper left',frameon=True)
a1.set_title("Sharing information across the beam",
             fontsize=10,color=PALETTE['ink'],weight='bold')
a1.text(0.5,-0.19,"same k states, same successors — "
        "the beam just ranks them TOGETHER",
        transform=a1.transAxes,ha='center',fontsize=8.1,
        color=PALETTE['muted'],style='italic')
# right: selection pressure
ps=[1,2,3,5,8,12]
sol=[2.0,17.5,59.0,99.0,100.0,100.0]
itr=[None,None,None,None,12.4,None]
a2.plot(ps,sol,'-o',color=PALETTE['purple'],lw=2.2,ms=6,
        label='stochastic beam, k = 8')
a2.axhline(83.5,ls='--',lw=1.6,color=PALETTE['blue'])
a2.text(11.8,80.0,"deterministic beam, 83.5%",ha='right',fontsize=8.2,
        color=PALETTE['blue'],weight='bold')
for p,s in zip(ps,sol):
    a2.text(p,s+3.4,f"{s:.0f}",ha='center',fontsize=8.0,
            color=PALETTE['purple'],weight='bold')
a2.annotate("flat weights:\nalmost a random walk",xy=(1,2.0),xytext=(3.4,30),
            fontsize=8.0,color=PALETTE['red'],weight='bold',
            arrowprops=dict(arrowstyle='->',color=PALETTE['red'],lw=1.2))
a2.annotate("sharp weights:\nbeats the deterministic beam",
            xy=(8,100),xytext=(5.4,56),
            fontsize=8.0,color=PALETTE['green'],weight='bold',
            arrowprops=dict(arrowstyle='->',color=PALETTE['green'],lw=1.2))
a2.set_xlabel("selection pressure — exponent in  $(h_{max}-h+1)^{p}$",
              fontsize=8.8)
a2.set_ylabel("solved  (%)",fontsize=9); a2.set_ylim(-6,116)
a2.set_xticks(ps); a2.set_xticklabels([f"^{p}" for p in ps],fontsize=8.4)
a2.set_title("Stochastic beam has a knob, and the knob decides",
             fontsize=10,color=PALETTE['ink'],weight='bold')
fig.tight_layout()
save(fig,"f01_beam_vs_restart.png")
